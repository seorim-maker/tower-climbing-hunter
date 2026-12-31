"""본 게임 데이터 검사. 끊긴 장면, 없는 NPC·보스·물건·그림, 켜지지 않는 플래그·지식, 막다른 장면,
그리고 이야기 규칙(선택지에 대사 금지, 강태하에게 보이면 안 되는 낱말, 신한령 대명사)을 본다.
python3 tools/main/check.py"""
import json
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'main'))
DATA = os.path.join(ROOT, 'data')


def load(name):
    return json.load(open(os.path.join(DATA, name + '.json')))


camp = load('campaign')
chars = [c['id'] for c in load('characters')['list']]
common = load(camp['common'])
news = load(camp['news'])
assets = open(os.path.join(ROOT, 'js', 'assets.js')).read()
errors, warns, arts = [], [], {}
nodes, npcs, bosses, items = dict(common.get('nodes', {})), dict(common['npcs']), dict(common['bosses']), dict(common['items'])
order = []
for cid in camp['chapters']:
    c = load(cid)
    order.append(c)
    for k, n in c['nodes'].items():
        if k in nodes:
            errors.append(f'장면 이름 겹침 {k}')
        nodes[k] = n
    for key, store in (('npcs', npcs), ('bosses', bosses), ('items', items)):
        for k, v in c.get(key, {}).items():
            if k in store and store[k] != v:
                errors.append(f'{key}.{k} 이름이 겹치는데 내용이 다름 ({cid})')
            store[k] = v

KEEPS = {n['keep'] for n in nodes.values() if n.get('keep')}
lst = lambda v: [] if v is None else v if isinstance(v, list) else [v]
set_flags, set_know, used_flags, used_know = set(), set(), {}, {}
set_vars, used_vars = set(), {}
ENGINE_FLAG = re.compile(r'^(shared_|equip_|title_|joint_(one|near|late)$)')


def cond(c, where):
    if not isinstance(c, dict):
        return
    for k, v in c.items():
        if k in ('any', 'all'):
            for s in v:
                cond(s, where)
        elif k == 'not':
            cond(v, where)
        elif k in ('flag', 'noFlag', 'flags'):
            for f in lst(v):
                used_flags.setdefault(f, where)
        elif k == 'flagMin':
            for f in v['of']:
                used_flags.setdefault(f, where)
        elif k in ('know', 'noKnow'):
            for f in lst(v):
                used_know.setdefault(f, where)
        elif k in ('varMin', 'varMax'):
            for vv in v:
                used_vars.setdefault(vv, where)
        elif k in ('item', 'noItem'):
            for it in lst(v):
                if it not in items:
                    errors.append(f'{where}: 조건 물건 없음 {it}')


COND_KEYS = ('if', 'autoIf', 'unless', 'see')
SKIP = ('specialIf',)
STATS = {'str', 'agi', 'mind', 'sense', 'int', 'cook', 'luck', 'insight', 'trace', 'doc'}   # rules.js STAT_NAMES


def walk(x, where):
    """어디에 있든 조건은 조건으로, 효과는 효과로 모은다"""
    if isinstance(x, list):
        for y in x:
            walk(y, where)
        return
    if not isinstance(x, dict):
        return
    for f in lst(x.get('flag')):
        if isinstance(f, str):
            for g in ([f.replace('{char}', c) for c in chars] if '{char}' in f else [f]):
                set_flags.add(g)
    for f in lst(x.get('know')):
        if isinstance(f, str):
            set_know.add(f)
    for key in ('item', 'take', 'give'):
        for it in lst(x.get(key)):
            if isinstance(it, str) and it not in items and 'price' not in x:
                errors.append(f'{where}: 물건 없음 {it}')
    for st in lst(x.get('stat')):
        if isinstance(st, str) and st not in STATS:
            errors.append(f'{where}: 없는 능력치 {st}')
    for key in ('add', 'set', 'addBoth'):
        if isinstance(x.get(key), dict):
            set_vars.update(x[key])
    for k, v in x.items():
        if k in COND_KEYS:
            cond(v, where)
        else:
            walk(v, where if k in ('results', 'opts', 'choices', 'lines', 'text', 'effects', 'fx') else f'{where}/{k}' if where.count('/') < 2 else where)


def targets(v):
    if v is None:
        return []
    if isinstance(v, str):
        return [v]
    if isinstance(v, list):
        return [t for x in v for t in targets(x.get('to') if isinstance(x, dict) else x)]
    if isinstance(v, dict):
        return [t for x in v.values() for t in targets(x)]
    return []


def outs(k, n):
    out = []
    for key in ('next', 'win', 'lose', 'ok', 'fail'):
        out += targets(n.get(key))
    for c in n.get('choices') or []:
        for r in (c.get('results') or {}).values():
            out += targets(r.get('to'))
    for sl in n.get('slots') or []:
        out += targets(sl.get('to'))
    if n.get('type') == 'talk':
        npc = npcs.get(n['npc']) if isinstance(n.get('npc'), str) else n.get('npc')
        if not npc:
            errors.append(f'{k}: NPC 없음 {n.get("npc")}')
        else:
            if not npc.get('exits'):
                errors.append(f'{k}: 대화에서 나가는 길이 없음')
            for e in npc.get('exits', []):
                out += targets(e.get('to'))
            for g in npc.get('gifts') or {}:
                if g not in items:
                    errors.append(f'{k}: 선물 물건 없음 {g}')
    if n.get('rewind'):
        out += targets(n['rewind'].get('to'))
    return [t for t in out if not t.startswith('@')]


for k, n in nodes.items():
    walk(n, k)
    for t in outs(k, n):
        if t not in nodes:
            errors.append(f'{k}: 없는 장면으로 이어짐 {t}')
    if n.get('type') == 'battle' and n.get('boss') not in bosses:
        errors.append(f'{k}: 보스 없음 {n.get("boss")}')
    if not (outs(k, n) or n.get('type') in ('end', 'talk') or n.get('end')):
        errors.append(f'{k}: 막다른 장면')
    for c in n.get('choices') or []:
        if not n.get('next') and not n.get('end') and any(not r.get('to') for r in c['results'].values()):
            errors.append(f'{k}: 선택 {c["id"]} 뒤가 없음')
    if n.get('choices'):  # 어떤 플래그든 고를 것이 하나는 있어야 한다
        for ch in chars:
            if n.get('split') and not any(isinstance(c.get('if'), dict) and c['if'].get('char') for c in n['choices']):
                continue
            free = [c for c in n['choices'] if not c.get('if') or c['if'] == {"char": ch}]
            if not free and not n.get('split'):
                warns.append(f'{k}: {ch}가 조건 없이 고를 수 있는 것이 없음')
    if n.get('type') == 'board':  # 질문마다 맞는 짝이 있고, 그 짝은 두 사람이 한 장씩 나눠 가져야 한다
        cards = {c['id']: c for c in n['board']['cards']}
        set_flags.update('laid_' + c for c in cards)
        for q in n['board']['asks']:
            for pr in q['pairs']:
                if any(c not in cards for c in pr):
                    errors.append(f'{k}/{q["id"]}: 없는 단서 {pr}')
                elif len({cards[c]['by'] for c in pr}) != 2:
                    errors.append(f'{k}/{q["id"]}: 짝 {pr}을(를) 한 사람이 다 쥐고 있음')
            if not any(all(not cards[c].get('if') for c in pr) for pr in q['pairs'] if all(c in cards for c in pr)):
                warns.append(f'{k}/{q["id"]}: 조건 없이 풀 수 있는 짝이 없음')
        if n['board'].get('clean'):
            set_flags.add(n['board']['clean']['flag'])
    if n.get('type') == 'mics':  # 두 개의 마이크: 불이 켜진 도시·고른 전략·출처의 플래그
        M = n['mics']
        set_flags.update((M.get('prefix') or 'ans_') + c['id'] for c in M['cities'])
        for who, opts in M['open'].items():
            set_flags.update((M.get('ways') or {}).get(who, '') + o['way'] for o in opts)
        set_flags.update(['truth_full', 'truth_part', 'truth_hid', 'src_named', 'src_kept'])
        ids, tags = {c['id'] for c in M['cities']}, set(M['tags'])
        for q in [q for r in M['asks'] for q in r]:
            if q['city'] not in ids or q['tag'] not in tags:
                errors.append(f'{k}: 물음 {q}')
        for l in M['lines']:
            if l['tag'] not in tags or (l.get('src') and l['src'] not in ids) or any(c not in ids for c in l.get('fx') or {}):
                errors.append(f'{k}: 말 {l["id"]}')
        for who in M['open']:
            if sum(1 for l in M['lines'] if l['by'] == who and not l.get('if')) < 3:
                warns.append(f'{k}: {who}가 조건 없이 할 말이 셋보다 적음')
    if n.get('type') == 'ledger':  # 겹쳐 읽는 장부: 줄 번호가 있는지, 짝이 겹치지 않는지, 끝 깃발
        L = n['ledger']
        ids = {w: {x['id'] for x in ls} for w, ls in L['lists'].items()}
        oth_ = next(w for w in ids if w != L['first'])
        for q in L['pairs']:
            if q['a'] not in ids[L['first']] or q['b'] not in ids[oth_] or not q.get('hint'):
                errors.append(f'{k}: 짝 {q["a"]}/{q["b"]}')
        if len({q['a'] for q in L['pairs']}) != len(L['pairs']) or len({q['b'] for q in L['pairs']}) != len(L['pairs']):
            errors.append(f'{k}: 짝이 겹침')
        if not L.get('skip') or (L['end'][-1].get('max') is not None):
            errors.append(f'{k}: 막혔을 때 넘어갈 길이 없음')
        for e in L['end']:
            set_flags.update([e['flag']] if isinstance(e.get('flag'), str) else e.get('flag') or [])
            f_ = (e.get('fx') or {}).get('flag')
            if f_:
                set_flags.update([f_] if isinstance(f_, str) else f_)
    if n.get('type') == 'vouch':  # 서로 맞히기: 답이 겹치지 않는지, 끝 깃발
        V = n['vouch']
        for q in V['qs']:
            if len({o['id'] for o in q['opts']}) != len(q['opts']) or not q.get('hit') or not q.get('miss') or q['about'] not in chars:
                errors.append(f'{k}: 물음 {q["id"]}')
            set_flags.update(f'vq_{q["id"]}_{o["id"]}' for o in q['opts'])
        if V['end'][-1].get('min'):
            errors.append(f'{k}: 하나도 못 맞혔을 때 갈 데가 없음')
        for e in V['end']:
            set_flags.update([e['flag']] if isinstance(e.get('flag'), str) else e.get('flag') or [])
    if n.get('type') == 'oath':  # 협약서: 조항마다 고를 것이 있는지
        O = n['oath']
        if not O.get('coin'):
            errors.append(f'{k}: 끝내 안 맞을 때 넘어갈 길이 없음')
        for c in O['clauses']:
            if len(c['opts']) < 2:
                errors.append(f'{k}: 조항 {c["id"]}')
            for o in c['opts']:
                set_flags.add(f'oath_{c["id"]}_{o["id"]}')
                set_flags.update([o['flag']] if isinstance(o.get('flag'), str) else o.get('flag') or [])
        set_flags.update([O['end']['flag']] if isinstance(O['end'].get('flag'), str) else O['end'].get('flag') or [])
    if n.get('type') == 'tea':  # 세 잔의 차: 약한 줄·짚을 곳이 있는지, 맞는 증언이 늘 셋 넘게 남는지
        V = n['tea']
        ids = {x['id'] for x in V['says']}
        free = [x['id'] for x in V['says'] if not x.get('if')]
        places = {x['id'] for x in V['places']}
        for c in V['cups']:
            if c['weak'] not in {x['id'] for x in c['lines']} or c['place'] not in places or not set(c['fit']) <= ids or not c['tell'].get('talk') or not c['tell'].get('seek'):
                errors.append(f'{k}: 잔 {c["id"]}')
            if len(set(c['fit']) & set(free)) < 2:
                errors.append(f'{k}: 잔 {c["id"]}에 늘 쓸 수 있는 증언이 모자람')
            set_flags.update([f'tea_{c["id"]}_talk', f'tea_{c["id"]}_seek'])
        set_flags.update(f'tea_say_{x}' for x in ids)
        if V['end'][-1].get('min'):
            errors.append(f'{k}: 하나도 못 했을 때 갈 데가 없음')
        for e in V['end']:
            set_flags.update([e['flag']] if isinstance(e.get('flag'), str) else e.get('flag') or [])
    if n.get('type') == 'sham':  # 보이려고 하는 싸움
        S = n['sham']
        if len(S['watch']) < S['rounds'] or not all(S['text'].get(x) for x in ('block', 'hit', 'late', 'streak', 'same', 'heard')):
            errors.append(f'{k}: 보이려고 하는 싸움의 글이 모자람')
        if S['end'][-1].get('sus') is not None or S['end'][-1].get('block'):
            errors.append(f'{k}: 들켰을 때 갈 데가 없음')
        for e in S['end']:
            set_flags.update([e['flag']] if isinstance(e.get('flag'), str) else e.get('flag') or [])
    if n.get('type') == 'sign':  # 손짓으로 맞추는 말: 답과 손짓, 못 맞췄을 때 갈 데
        S = n['sign']
        for i, q in enumerate(S['turns']):
            if q['right'] not in {m['id'] for m in q['means']} or len(q['means']) < 3 or len([g for g in q['gests'] if not g.get('if')]) < 2 or not all(q.get(x) for x in ('ask', 'ok', 'bad', 'lost')) or q['from'] not in ('taeha', 'hanryeong'):
                errors.append(f'{k}: 손짓 {i}')
            for g in q['gests']:
                cond(g.get('if'), f'{k}/sign/{g["id"]}')
                if not g.get('see'):
                    errors.append(f'{k}: 손짓 {i}/{g["id"]} 보이는 글이 없음')
            set_flags.update([q['flag']] if isinstance(q.get('flag'), str) else q.get('flag') or [])
        if S['end'][-1].get('got') or S['end'][-1].get('caught') is not None or not all(S['text'].get(x) for x in ('heard', 'loud')):
            errors.append(f'{k}: 손짓을 다 놓쳤을 때 갈 데가 없음')
        for e in S['end']:
            set_flags.update([e['flag']] if isinstance(e.get('flag'), str) else e.get('flag') or [])
        set_flags.add('sign_caught')
    if n.get('type') == 'toss':  # 보정 없는 주사위: 20까지 다 갈 데가 있는가
        S = n['toss']
        mx = [t['max'] for t in S['tiers']]
        if mx != sorted(set(mx)) or mx[-1] != 20 or not all(t.get('text') for t in S['tiers']) or not S['hit'].get('text') or not all(S['ask'].get(x) for x in ('call', 'throw')) or set(S['how']) != {'taeha', 'hanryeong'}:
            errors.append(f'{k}: 보정 없는 주사위')
        for e in [*S['tiers'], S['hit']]:
            set_flags.update([e['flag']] if isinstance(e.get('flag'), str) else e.get('flag') or [])
    if n.get('type') == 'pages':  # 두 사람이 적은 책: 실제로 적게 하는 장면이 있는 열쇠인가
        S = n['pages']
        for x in S['src']:
            at = x.get('at')
            if not at or not x.get('ch') or (KEEPS and x['key'] not in KEEPS):
                errors.append(f'{k}: 책의 쪽 {x["key"]}')
        if S['end'][-1].get('min') or not all(S.get(q) for q in ('how', 'ok', 'no', 'none')) or set(S['how']) != {'read', 'wrote'}:
            errors.append(f'{k}: 책 읽기 글')
        for e in S['end']:
            set_flags.update([e['flag']] if isinstance(e.get('flag'), str) else e.get('flag') or [])
    if n.get('type') == 'dials':  # 일곱 시계의 전화: 단서·답·보탬
        D = n['dials']
        faces = {f['id'] for f in D['faces']}
        for c in D['calls']:
            set_flags.update([f'flag_{c["id"]}', f'late_{c["id"]}'])
            if c['id'] not in faces:
                errors.append(f'{k}: 시계에 없는 도시 {c["id"]}')
            for q in ('deed', 'plea'):
                if c[q]['right'] not in {o['id'] for o in c[q]['opts']} or not c[q].get('clue') or len(c[q]['opts']) < 3:
                    errors.append(f'{k}: 전화 {c["id"]}/{q}')
            if not all(c['out'].get(x) for x in ('both', 'deed', 'plea', 'none')) or not c.get('up') or not c.get('late'):
                errors.append(f'{k}: 전화 {c["id"]} 뒷말')
        if D['end'][-1].get('min'):
            errors.append(f'{k}: 하나도 안 올랐을 때 갈 데가 없음')
        for e in D['end']:
            set_flags.update([e['flag']] if isinstance(e.get('flag'), str) else e.get('flag') or [])
    if n.get('type') == 'cross':  # 두 집의 신문: 글자가 겹치는 칸이 맞는지, 열쇠와 갈 데가 있는지
        D = n['cross']
        cells = {}
        for w in D['words']:
            if not w.get('clue') or w['dir'] not in ('a', 'd') or w['dir'] not in D['who']:
                errors.append(f'{k}: 낱말 {w["id"]}')
            for i, c in enumerate(w['a']):
                q = (w['x'] + (i if w['dir'] == 'a' else 0), w['y'] + (i if w['dir'] == 'd' else 0))
                if cells.setdefault(q, c) != c or not (0 <= q[0] < D['w'] and 0 <= q[1] < D['h']):
                    errors.append(f'{k}: 칸 {q} {c}')
        if D['end'][-1].get('max') is not None:
            errors.append(f'{k}: 많이 틀렸을 때 갈 데가 없음')
        for e in D['end']:
            set_flags.update([e['flag']] if isinstance(e.get('flag'), str) else e.get('flag') or [])
    if n.get('type') == 'dispatch':  # 괜찮다는 다섯 도시
        D = n['dispatch']
        hands = {h['id'] for h in D['hands']}
        for c in D['cities']:
            set_flags.update([f'send_{c["id"]}', f'fit_{c["id"]}', f'own_{c["id"]}'] + [f'hand_{c["id"]}_{h}' for h in hands])
            if not set(c['fit']) <= hands or not c['fit'] or set(c['sent']) != hands or not all(c.get(x) for x in ('say', 'ear', 'eye', 'own')):
                errors.append(f'{k}: 도시 {c["id"]}')
        if D['end'][-1].get('min'):
            errors.append(f'{k}: 하나도 안 맞았을 때 갈 데가 없음')
        for e in D['end']:
            set_flags.update([e['flag']] if isinstance(e.get('flag'), str) else e.get('flag') or [])
    if n.get('type') == 'sail':  # 뒤바뀐 바다: 끝난 모양의 깃발, 길이 있는지, 라디오와 바다 지도가 맞는지
        S = n['sail']
        set_flags.update(e['flag'] for e in S['end'] if e.get('flag'))
        for e in S['end']:
            scan_fx = (e.get('fx') or {}).get('flag')
            if scan_fx:
                set_flags.add(scan_fx)
        for g in S['gates']:
            if len(set(g['map'].values())) != len(S['cmds']) or {c['id'] for c in S['cmds']} != set(g['map']):
                errors.append(f'{k}/{g["id"]}: 명령과 방향의 짝이 어긋남')
            step = {'N': (0, -1), 'S': (0, 1), 'W': (-1, 0), 'E': (1, 0)}
            rocks = {(r[0], r[1]) for r in g['rocks']}
            seen_, q_ = {tuple(g['start']): 0}, [tuple(g['start'])]
            best = None
            while q_ and best is None:  # 가장 적은 차례 (한 번에 1~최대 칸)
                p_ = q_.pop(0)
                for d_ in step.values():
                    x_, y_ = p_
                    for i_ in range(max(s_['n'] for s_ in S['speeds'])):
                        x_, y_ = x_ + d_[0], y_ + d_[1]
                        if y_ < 0 and x_ in g['exits']:
                            best = seen_[p_] + 1
                        if not (0 <= x_ < g['w'] and 0 <= y_ < g['h']) or (x_, y_) in rocks:
                            break
                        if (x_, y_) not in seen_:
                            seen_[(x_, y_)] = seen_[p_] + 1
                            q_.append((x_, y_))
            if best is None or best > g['turns']:
                errors.append(f'{k}/{g["id"]}: 나갈 길이 없거나 너무 멂 ({best}/{g["turns"]})')
    if n.get('art'):
        arts.setdefault(n['art'], k)
    for side in (n.get('apart') or {}).values():  # 같은 시각, 다른 자리: 두 사람의 그림이 다르다
        if side.get('art'):
            arts.setdefault(side['art'], k)
    for a in (n.get('hubArt') or {}).values() if isinstance(n.get('hubArt'), dict) else []:
        arts.setdefault(a, k)
for name in ('npcs', 'bosses'):
    for k, v in (npcs if name == 'npcs' else bosses).items():
        walk(v, f'{name}/{k}')
for key in ('daily', 'gateEvents', 'smith', 'dept', 'auction', 'drops', 'luck', 'shop'):
    walk(common.get(key), key)
for c in order:
    walk(c.get('people'), c['id'])
for x in news['items'] + [r for w in news['world'] for r in w['rows']]:
    cond(x.get('if'), 'news/' + x.get('id', 'world'))
for sp in common['map']['spots'].values():
    if sp.get('bg'):
        arts.setdefault(os.path.basename(sp['bg']).replace('.png', ''), 'map')
for k, b in bosses.items():
    for f in ('intro', 'winText', 'breakText', 'lawWord'):
        for t in (b.get(f) if isinstance(b.get(f), list) else [b.get(f)]):
            if t is not None and not isinstance(t, str):
                errs.append(f'{k}.{f}: 글이 아닌 것이 들어감 {str(t)[:60]}')
    if not b.get('pvp') and f"'{b.get('img', k)}'" not in assets and f'"{b.get("img", k)}"' not in assets:
        warns.append(f'보스 그림 없음 {b.get("img", k)}')

# ---- 빼앗긴 이름(names): 이름마다 금칙어와 단서, 마지막 이름
for k, b in bosses.items():
    N = b.get('names')
    if not N:
        continue
    free = [q for q in N['pool'] if not q.get('if') and not q.get('key')]
    if len(free) < N['need'] + 4:
        errors.append(f'보스 {k}: names 조건 없는 이름이 모자람 {len(free)}')
    if len({q['id'] for q in N['pool']}) != len(N['pool']):
        errors.append(f'보스 {k}: names id가 겹침')
    for q in N['pool']:
        if not (q.get('name') or q.get('key')) or not q.get('kind') or len(q.get('ban') or []) < 2 or not q.get('cue'):
            errors.append(f'보스 {k}: names {q["id"]}')
        if any(w in q.get('cue', '') for w in [q.get('name') or '%%'] + (q.get('alt') or [])):
            errors.append(f'보스 {k}: names {q["id"]} 단서에 답이 보임')
        cond(q.get('if'), f'{k}/names/{q["id"]}')
    if set(N['last']['name']) != {'taeha', 'hanryeong'}:
        errors.append(f'보스 {k}: names 마지막 이름')
    set_flags.update(['names_all', 'called29_taeha', 'called29_hanryeong', 'why29_taeha', 'why29_hanryeong'])

# ---- 규칙 뒤집기(rule): 갈래마다 각주와 눈길, 규칙마다 물리는 것과 뒤집힌 것
for k, b in bosses.items():
    R = b.get('rule')
    if not R:
        continue
    if len({q['id'] for q in R['list']}) != len(R['list']) or len([q for q in R['list'] if not q.get('if')]) < R['need'] + 1:
        errors.append(f'보스 {k}: rule 규칙 수')
    for a in R['asks']:
        if len(a.get('notes') or []) < 2 or len(a.get('tells') or []) < 2 or not a.get('t'):
            errors.append(f'보스 {k}: rule 각주 {a["id"]}')
    for q in R['list']:
        if not 3 <= len(q['w']) <= 5 or not all(q.get(x) for x in ('no', 'flip', 'bite', 'biteWord', 'biteText', 'gain', 'gainWord', 'gainText')):
            errors.append(f'보스 {k}: rule {q["id"]}')
        cond(q.get('if'), f'{k}/rule/{q["id"]}')
    if len(R['seat']['words']) < 3 or not all(R['text'].get(x) for x in ('open', 'half', 'full')) or len(R['cut']) != R['need']:
        errors.append(f'보스 {k}: rule 의자나 글')
    set_flags.update(['rule_all', 'first_line_burnt'])

# ---- 제본(bind): 도시마다 풍경과 말, 실을 보내는 데가 한 바퀴를 도는가
for k, b in bosses.items():
    B = b.get('bind')
    if not B:
        continue
    ids = {c['id'] for c in B['city']}
    if {c['from'] for c in B['city']} != ids or any(c['from'] == c['id'] for c in B['city']):
        errors.append(f'보스 {k}: bind 실이 한 바퀴를 안 돈다')
    for c in B['city']:
        if len(c.get('page') or []) < 2 or len(c.get('say') or []) < 2 or not all(c.get(x) for x in ('name', 'col', 'colName', 'gain', 'gainWord', 'text')):
            errors.append(f'보스 {k}: bind {c["id"]}')
        cond(c.get('if'), f'{k}/bind/{c["id"]}')
        if any(c['name'] in t for t in c['page']):
            errors.append(f'보스 {k}: bind {c["id"]} 풍경에 도시 이름이 그대로 있음')
    if set(B['feel']) != {'tl', 'tr', 'bl', 'br'} or not all(len(v) >= 2 for v in B['feel'].values()) or len(B['cut']) != len(ids) or not all(B['text'].get(x) for x in ('open', 'half', 'none', 'full')) or not B.get('hold'):
        errors.append(f'보스 {k}: bind 자리나 글')
    set_flags.update(['bind_3', 'bind_all', 'bind_tight', 'bind_loose'])

# ---- 노란 선(evac): 거리 여섯과 도시 일곱, 비운 만큼의 피해 비율
for k, b in bosses.items():
    E = b.get('evac')
    if not E:
        continue
    names = [x['name'] for x in E['street']]
    for x in E['street']:
        if len(x.get('block') or []) < 2 or len(x.get('hit') or []) < 2 or not all(x.get(q) for q in ('id', 'name', 'n', 'who', 'out')):
            errors.append(f'보스 {k}: evac {x["id"]}')
    for c in E['city']:
        if not all(c.get(q) for q in ('id', 'name', 'col', 'gain', 'text')) or (c.get('if') and not (c.get('gain0') and c.get('late'))):
            errors.append(f'보스 {k}: evac 도시 {c["id"]}')
        cond(c.get('if'), f'{k}/evac/{c["id"]}')
    if len(set(names)) != len(names) or len(E['cut']) != len(names) or set(E['who'].values()) != {'taeha', 'hanryeong'} or not all(E['text'].get(q) for q in ('open', 'clean', 'hit', 'block', 'hurt', 'rush', 'full', 'seven')) or not E.get('hold') or not E.get('from'):
        errors.append(f'보스 {k}: evac 글이나 수')
    set_flags.update(['evac_all', 'evac_seven', 'evac_late', 'evac_clean'])

# ---- 온 손들(relay): 부탁과 사람의 짝
for k, b in bosses.items():
    R = b.get('relay')
    if not R:
        continue
    K = set(R['kinds'])
    if K != {'guard', 'thrust', 'light', 'tie', 'count'}:
        errors.append(f'보스 {k}: relay 종류')
    crews = R['crew'] + [c for l in R.get('late', []) for c in (l['crew'] if isinstance(l['crew'], list) else [l['crew']])]
    if len({c['id'] for c in crews}) != len(crews):
        errors.append(f'보스 {k}: relay 사람 id가 겹침')
    for c in crews:
        if not set(c['kinds']) <= K or c['side'] not in ('taeha', 'hanryeong'):
            errors.append(f'보스 {k}: relay 사람 {c["id"]}')
        cond(c.get('if'), f'{k}/relay/{c["id"]}')
        for m in c.get('more', []):
            cond(m['if'], f'{k}/relay/{c["id"]}')
    for q in R['pleas']:
        if q['kind'] not in K or not q.get('ask') or not q.get('end'):
            errors.append(f'보스 {k}: relay 부탁 {q.get("floor")}')
    for side in ('taeha', 'hanryeong'):  # 어느 쪽이든 늘 있는 사람만으로 다섯 가지가 다 되어야 한다
        have = {x for c in R['crew'] if c['side'] == side and not c.get('if') for x in c['kinds']}
        if have != K:
            errors.append(f'보스 {k}: relay {side} 쪽에 {K - have}이(가) 없음')
    ff = (R.get('full') or {}).get('flag') or []
    set_flags.update([ff] if isinstance(ff, str) else ff)

# ---- 일상 활동이 아는 곳에 붙어 있나
spots = {'seoul': set(common['map']['spots']) | {'home', 'partnerHome'}}
for m, v in (common.get('maps') or {}).items():
    spots[m] = set(v['spots']) | {'home', 'partnerHome'}
    for sp in v['spots'].values():
        if sp.get('bg'):
            arts.setdefault(os.path.basename(sp['bg']).replace('.png', ''), f'map {m}')
    for who, h in v.get('homes', {}).items():
        if h not in v['spots']:
            errors.append(f'지도 {m}: {who}의 숙소 {h}이(가) 없음')
for op in common['daily']['options']:
    for m in op.get('maps') or ['seoul']:
        if m not in spots:
            errors.append(f'일상 {op["id"]}: 없는 지도 {m}')
        elif op.get('spot') and op['spot'] not in spots[m]:
            errors.append(f'일상 {op["id"]}: 지도({m})에 없는 곳 {op["spot"]}')
for k, n in nodes.items():
    if n.get('type') == 'hub':
        if n.get('map') and n['map'] not in spots:
            errors.append(f'{k}: 없는 지도 {n["map"]}')
        for op in n.get('extra') or []:
            if op.get('spot') and op['spot'] not in spots.get(n.get('map') or 'seoul', set()):
                errors.append(f'{k} extra {op["id"]}: 지도에 없는 곳 {op["spot"]}')
        for kind in ('main', 'world', 'life', 'sns'):
            have = sum(1 for x in news['items'] if x['kind'] == kind and k in x['hubs'])
            if have < 2:
                warns.append(f'{k}: {kind} 기사가 {have}개뿐')
        if not any(k in s.get('hubs', []) for s in common['daily'].get('surprises', [])):
            warns.append(f'{k}: 돌발이 없음')
hubs = {k for k, n in nodes.items() if n.get('type') == 'hub'}
later = sorted({h for s in common['daily'].get('surprises', []) for h in s.get('hubs', []) if h not in hubs})
if later:
    warns.append(f'돌발·기사가 기다리는 허브: {later}')

# ---- 이야기 규칙
QUOTE = re.compile(r'[“”"]|‘[^’]*(요|다|까|네|자|지|!|\?|\.)’')
SECRET = re.compile(r'백지회|평의회|교정소|교정지|제4좌|제7좌|칼릭스|0번 원고|무결점 서고|사리아|델리드|백은의 서기')
KNOWN_FROM = {'무결점 서고': 'c2', '백지회': 'c5', '칼릭스': 'c21', '사리아': 'c23', '신재이': 'c24', '아서 델리드': 'c24'}  # 강태하도 이 챕터부터 아는 말
PRON = re.compile(r'그녀|그이|그 여자')


def texts(x):
    if isinstance(x, str):
        yield x
    elif isinstance(x, list):
        for y in x:
            yield from texts(y)
    elif isinstance(x, dict):
        for v in x.values():
            yield from texts(v)


def only_h(c):
    """이 조각이 신한령에게만 보이는가"""
    s = json.dumps(c or {}, ensure_ascii=False)
    return '"char": "hanryeong"' in s and '"any"' not in s


allow = set(camp.get('allowWords') or [])
chapter_of = {k: i for i, c in enumerate(order) for k in c['nodes']}
for k, n in nodes.items():
    owner = n.get('owner') or ('hanryeong' if re.match(r'^(h\d|e\d_h)', k) else None)
    for c in n.get('choices') or []:
        if QUOTE.search(c['label']):
            warns.append(f'{k}/{c["id"]}: 선택지에 따옴표 대사? {c["label"]}')
    if owner == 'hanryeong':
        continue
    seen = [n.get('text'), n.get('title'), n.get('place'), n.get('prompt'), n.get('silent'), n.get('win'), n.get('urgent'), (n.get('relic') or {}).get('all')]
    if n.get('mics'):
        seen += [[[o.get('text'), o.get('label')] for o in sum(n['mics']['open'].values(), []) + n['mics']['lines']], [q['q'] for r in n['mics']['asks'] for q in r], [e['text'] for e in n['mics']['end']]]
    if n.get('ledger'):
        L = n['ledger']
        seen += [L.get('heads'), L.get('how'), L['lists']['taeha'], [[q['text'], q['hint']] for q in L['pairs']], L['miss'], L['skip'], [e.get('text') for e in L['end']]]
    if n.get('vouch'):
        V = n['vouch']
        seen += [V['how'].get('taeha'), [[q['self'], q['other'], q['hit'], q['miss'], [o['t'] for o in q['opts']]] for q in V['qs']], [e.get('text') for e in V['end']]]
    if n.get('oath'):
        O = n['oath']
        seen += [O.get('how'), [[c.get('old'), [[o['t'], o.get('ok')] for o in c['opts']]] for c in O['clauses']], O['split'], O['end'].get('text')]
    if n.get('tea'):
        V = n['tea']
        seen += [V['how'].get('taeha'), [x['t'] for x in V['says']], [[c['title'], c['text'], [x['t'] for x in c['lines']], list(c['fit'].values()), c['tell']['talk'], c['found']] for c in V['cups']], V['off'], V['miss'], V['caught'], [e.get('text') for e in V['end']]]
    if n.get('sign'):
        S = n['sign']
        seen += [S['how'].get('taeha'), list(S['text'].values()), [[q['ask'] if q['from'] == 'taeha' else [[g['see'] for g in q['gests']], [m['t'] for m in q['means']]], [g['t'] for g in q['gests']] if q['from'] == 'taeha' else [], q['ok'], q['bad'], q['lost']] for q in S['turns']], [e.get('text') for e in S['end']]]
    if n.get('pages'):
        S = n['pages']
        seen += [S['how'], S['ok'], S['no'], S['none'], [e.get('text') for e in S['end']], [[x['at'], x.get('note')] for x in S['src']]]
    if n.get('toss'):
        S = n['toss']
        seen += [S['how'].get('taeha'), S.get('before'), [t['text'] for t in S['tiers']], S['hit']['text'], S.get('after')]
    if n.get('sham'):
        S = n['sham']
        seen += [S['how'].get('taeha'), S['watch'], [x['see'] for x in S['signs']], list(S['text'].values()), [e.get('text') for e in S['end']]]
    if n.get('sail'):
        S = n['sail']
        seen += [S.get('how'), [[g.get('name'), g.get('sub'), g.get('radio'), g.get('enter'), g.get('pass'), g.get('forced'), g.get('bump')] for g in S['gates']], [e['text'] for e in S['end']], S.get('tide'), S.get('luck'), S.get('dirs')]
    seen += [v for v in n.get('views') or [] if not only_h(v.get('if'))]
    mine = (n.get('apart') or {}).get('taeha') or {}  # 신한령 쪽(apart.hanryeong)은 강태하에게 보이지 않는다
    seen += [mine.get('text'), mine.get('title'), mine.get('place'), [v for v in mine.get('views') or [] if not only_h(v.get('if'))]]
    for c in n.get('choices') or []:
        seen.append(c.get('seen'))
        if not only_h(c.get('if')):
            seen.append([c.get('label'), c.get('results')])
    for t in texts(seen):
        m = SECRET.search(t)
        known = m and m.group(0) in KNOWN_FROM and chapter_of.get(k, 0) >= camp['chapters'].index(KNOWN_FROM[m.group(0)])
        if m and not known and m.group(0) not in allow and n.get('type') != 'talk':
            warns.append(f'{k}: 강태하에게 보이는 글에 「{m.group(0)}」')
        if PRON.search(t):
            warns.append(f'{k}: 대명사 {PRON.search(t).group(0)}')

# ---- 도달 가능성
seen, stack = set(), list(camp['start'].values())
while stack:
    k = stack.pop()
    if k in seen or k not in nodes:
        continue
    seen.add(k)
    stack += outs(k, nodes[k])
unreach = [k for k in nodes if k not in seen and k not in common.get('nodes', {})]

# 전투가 끝나면 눈금 값이 g_<id> 변수로 남는다
set_vars.update(f"g_{g['id']}" for b in bosses.values() for g in b.get('gauges', []))

# ---- 일상: 한 사람의 생활이 묻어나는 일은 그 사람에게만 (둘 다에게 뜨면 남의 하루가 내 화면에 나온다)
OWN = {'taeha': re.compile(r'태하|자취방|장검|감개|출장 (정산|보고서)|밀린 보고서|신입 오리엔테이션|\{me\}의 어머니'),
       'hanryeong': re.compile(r'한령|48층|독립 헌터|소득세|각설탕을')}


def daily_own(o, who, path, out):
    if isinstance(o, dict):
        c = json.dumps(o.get('if'), ensure_ascii=False) if o.get('if') else ''
        for w in OWN:
            if f'"{w}"' in c:
                who = w
        for kk, v in o.items():
            if kk not in ('if', 'id', 'flag', 'know', 'char'):
                daily_own(v, who, path, out)
    elif isinstance(o, list):
        for v in o:
            daily_own(v, who, path, out)
    elif isinstance(o, str):
        for w, r in OWN.items():
            if r.search(o) and who != w:
                out.append(f'{path}: {"강태하" if w == "taeha" else "신한령"}의 일상인데 조건이 없음? {r.search(o).group(0)}')


PUBLIC = {'home_sns', 'e10_ssireum', 'out_night', 'h7_stall'}  # 댓글·좌판·구경거리처럼 이름만 나오는 곳
for o in common['daily']['options'] + common['daily'].get('surprises', []):
    if o['id'] not in PUBLIC:
        hits = []
        daily_own({kk: v for kk, v in o.items()}, None, 'daily/' + o['id'], hits)
        warns.extend(dict.fromkeys(hits))

# ---- 브금: 파일이 있거나, 아직이면 대신할 곡이 bgm.js에 적혀 있어야 한다. 너무 자주 나오는 곡도 알린다
songs = {}


def find_songs(o, path):
    if isinstance(o, dict):
        for kk, v in o.items():
            if kk in ('bgm', 'bgmNight') and isinstance(v, str) and v.startswith('bgm_'):
                songs.setdefault(v, []).append(path)
            elif kk == 'bgmSwap':
                for v2 in v.values():
                    songs.setdefault(v2, []).append(path)
            else:
                find_songs(v, f'{path}/{kk}')
    elif isinstance(o, list):
        for v in o:
            find_songs(v, path)


find_songs({kk: n for kk, n in nodes.items()}, '')
find_songs(common, 'common')
bgm_js = open(os.path.join(ROOT, 'js', 'bgm.js')).read()
stand_in = dict(re.findall(r"^  (bgm_\w+): '(bgm_\w+)',$", bgm_js.split('BGM_FALLBACK = {')[1].split('};')[0], re.M))
files = {f.rsplit('.', 1)[0] for f in os.listdir(os.path.join(ROOT, '..', 'bgm'))}
for name, where in sorted(songs.items()):
    if name not in files and stand_in.get(name) not in files:
        errors.append(f'브금 {name}: 파일도 대신할 곡도 없음 ({where[0]})')
    if len(where) > 40:
        warns.append(f'브금 {name}: {len(where)}곳에서 나옴')
for name in stand_in:
    if name in files:
        errors.append(f'브금 {name}: 파일이 왔으니 bgm.js BGM_FALLBACK에서 지울 것')

# 시간·날짜는 숫자로 (유림 12-30). 고치려면 python3 tools/main/times.py tools/main/c12.py
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import times  # noqa: E402


def find_times(o, path):
    if isinstance(o, dict):
        for kk, v in o.items():
            if kk != 'keys':
                find_times(v, path if path.count('/') > 1 else f'{path}/{kk}')
    elif isinstance(o, list):
        for v in o:
            find_times(v, path)
    elif isinstance(o, str) and times.convert(o) != o:
        warns.append(f'{path}: 시간을 한글로 씀 “{times.spelled(o)}” {o[:40]}')


find_times(nodes, '')
find_times({'common': common, 'news': news, 'chars': chars}, '')

for f, w in sorted(used_flags.items()):
    if f not in set_flags and not ENGINE_FLAG.match(f):
        warns.append(f'플래그 {f}: 켜는 곳이 없음 ({w})')
for f, w in sorted(used_know.items()):
    if f not in set_know:
        warns.append(f'지식 {f}: 얻는 곳이 없음 ({w})')
for v, w in sorted(used_vars.items()):
    if v not in set_vars:
        warns.append(f'변수 {v}: 바꾸는 곳이 없음 ({w})')
no_art = sorted(a for a in arts if f"'{a}'" not in assets and f'"{a}"' not in assets)
icons = set(os.listdir(os.path.join(ROOT, 'img', 'items')))
no_icon = sorted({i.get('icon') or re.sub(r'_(g?\d)$', '', k) for k, i in items.items() if (i.get('icon') or re.sub(r'_(g?\d)$', '', k)) + '.png' not in icons})

print('chapters', camp['chapters'], '장면', len(nodes), '물건', len(items), '돌발', len(common['daily'].get('surprises', [])), '기사', len(news['items']))
for w in warns:
    print('WARN ', w)
if no_art:
    print('그림 없음', len(no_art), ' '.join(no_art))
if no_icon:
    print('아이콘 없음', len(no_icon), ' '.join(no_icon))
if unreach:
    print('UNREACHABLE', unreach)
for e in errors:
    print('ERROR', e)
print('OK' if not errors else f'{len(errors)} errors')

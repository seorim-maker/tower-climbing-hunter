"""캠페인 데이터 검사: 이어지는 장면, NPC, 보스, 아이템, 플래그/지식 사용."""
import json, sys
import os
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'data') + '/'
camp = json.load(open(ROOT + 'campaign.json'))
if len(sys.argv) > 1:
    camp['chapters'] = sys.argv[1].split(',')
nodes, npcs, bosses, items, chap_of = {}, {}, {}, {}, {}
for cid in camp['chapters']:
    c = json.load(open(ROOT + cid + '.json'))
    for k, n in c['nodes'].items():
        assert k not in nodes, f'dup node {k}'
        nodes[k] = n
        chap_of[k] = cid
    for key, store in (('npcs', npcs), ('bosses', bosses), ('items', items)):
        for k, v in c.get(key, {}).items():
            if k in store and store[k] != v:
                print('CONFLICT', key, k)
            store[k] = v

common = None
if camp.get('common'):
    common = json.load(open(ROOT + camp['common'] + '.json'))
    items.update(common.get('items', {}))
    bosses.update(common.get('bosses', {}))
chars = [c['id'] for c in json.load(open(ROOT + 'characters.json'))['list']]

errors, warns = [], []
set_flags, set_know, used_flags, used_know = set(), set(), set(), set()
set_vars, used_vars = set(), set()


def targets(v):
    if v is None:
        return []
    if isinstance(v, str):
        return [v]
    if isinstance(v, list):
        out = []
        for x in v:
            out += targets(x.get('to') if isinstance(x, dict) else x)
        return out
    if isinstance(v, dict):
        out = []
        for x in v.values():
            out += targets(x)
        return out
    return []


def cond(c, where):
    if not c:
        return
    if isinstance(c, dict):
        for k, v in c.items():
            if k in ('any', 'all'):
                for s in v:
                    cond(s, where)
            elif k in ('flag', 'noFlag'):
                used_flags.add((v, where))
            elif k in ('know', 'noKnow'):
                used_know.add((v, where))
            elif k in ('varMin', 'varMax'):
                for vv in v:
                    used_vars.add(vv)
            elif k in ('item', 'noItem'):
                if v not in items:
                    errors.append(f'{where}: 조건 아이템 없음 {v}')


def eff(e, where):
    if not e:
        return
    for f in ([e['flag']] if isinstance(e.get('flag'), str) else e.get('flag') or []):
        set_flags.add(f)
    for k in ([e['know']] if isinstance(e.get('know'), str) else e.get('know') or []):
        set_know.add(k)
    for it in ([e['item']] if isinstance(e.get('item'), str) else e.get('item') or []):
        if it not in items:
            errors.append(f'{where}: 아이템 없음 {it}')
    for key in ('add', 'set', 'addBoth'):
        for vv in (e.get(key) or {}):
            set_vars.add(vv)
    for s in ([e['secret']] if isinstance(e.get('secret'), dict) else e.get('secret') or []):
        cond(s.get('if'), where)
    for m in e.get('npcMsg') or []:
        if not m.get('who') or not m.get('text'):
            errors.append(f'{where}: npcMsg 형식')


def link(src, t, what):
    for x in targets(t):
        if x not in nodes:
            errors.append(f'{src}: {what} → 없는 장면 {x}')


def check_npc(npc, where):
    for tp in npc.get('topics', []):
        cond(tp.get('if'), where)
        if tp.get('know'):
            for k in ([tp['know']] if isinstance(tp['know'], str) else tp['know']):
                set_know.add(k)
        if tp.get('flag'):
            set_flags.add(tp['flag'])
        if tp.get('item'):
            if tp['item'] not in items:
                errors.append(f'{where}: topic item {tp["item"]}')
    for gid, g in (npc.get('gifts') or {}).items():
        if gid not in items:
            errors.append(f'{where}: gift item {gid}')
        eff(g, where)
    per = npc.get('persuade')
    if per:
        cond(per.get('if'), where)
        if per.get('flag'):
            set_flags.add(per['flag'])
        eff({'know': per.get('know'), 'item': per.get('item')}, where)
    for e in npc.get('exits', []):
        cond(e.get('if'), where)
        link(where, e.get('to'), 'exit')
        if e.get('flag'):
            for f in ([e['flag']] if isinstance(e['flag'], str) else e['flag']):
                set_flags.add(f)
        eff(e.get('effects'), where)
    if not npc.get('exits'):
        errors.append(f'{where}: 대화에 나가는 길이 없음')


if common:
    for o in common.get('daily', {}).get('options', []):
        for r in (o.get('results') or {}).values():
            eff(r, 'daily/' + o['id'])
for k, n in nodes.items():
    if n.get('duelFlag'):
        for c in chars:
            set_flags.add(f"{n['duelFlag']}_{c}")
    for key in ('onSaid', 'onSilent'):
        eff(n.get(key), k)
    for o in n.get('extra') or []:
        cond(o.get('if'), k)
        for r in (o.get('results') or {}).values():
            eff(r, k)
        def _ask(a):
            if not a: return
            cond(a.get('if'), k)
            for op in a.get('opts') or []:
                cond(op.get('if'), k)
                eff(op.get('fx'), k)
                for r in (op.get('results') or {}).values():
                    eff(r, k)
                for nk in ('next', 'nextOk', 'nextFail'):
                    _ask(op.get(nk))
        _ask(o.get('ask'))
        for a in o.get('asks') or []:
            _ask(a)
    for key in ('next', 'win', 'lose', 'ok', 'fail'):
        link(k, n.get(key), key)
    eff(n.get('effects'), k)
    for e in n.get('effectsIf') or []:
        cond(e.get('if'), k)
        eff(e.get('effects') or e, k)
    for v in n.get('views') or []:
        cond(v.get('if'), k)
    for s in ([n['secret']] if isinstance(n.get('secret'), dict) else n.get('secret') or []):
        cond(s.get('if'), k)
    h = n.get('hint')
    for x in (h if isinstance(h, list) else [h] if isinstance(h, dict) else []):
        if isinstance(x, dict):
            cond(x.get('if'), k + '/hint')
    for it in n.get('here') or []:
        if not isinstance(it, str):
            errors.append(f'{k}: here 형식')
    nx = n.get('next')
    if isinstance(nx, list):
        for x in nx:
            cond(x.get('if'), k)
    for c in n.get('choices') or []:
        cond(c.get('if'), k)
        for oc, r in (c.get('results') or {}).items():
            eff(r, k)
            link(k, r.get('to'), f'choice {c["id"]}')
    if n.get('type') == 'talk':
        npc = npcs.get(n['npc']) if isinstance(n.get('npc'), str) else n.get('npc')
        if not npc:
            errors.append(f'{k}: NPC 없음 {n.get("npc")}')
        else:
            check_npc(npc, k)
    if n.get('type') == 'battle':
        b = bosses.get(n.get('boss'))
        if not b:
            errors.append(f'{k}: 보스 없음 {n.get("boss")}')
        else:
            for m in b.get('mods', []):
                cond(m.get('if'), k + '/mod')
            for sp in b.get('specials', []):
                cond(sp.get('if'), k + '/special')
            for o in b.get('objects', []) + b.get('minions', []):
                cond(o.get('unless'), k + '/unit')
                cond(o.get('see'), k + '/unit')
            if b.get('disguise'):
                cond(b['disguise'].get('see'), k + '/disguise')
            for g in b.get('gaugeFlags', []) + [x for x in b.get('gaugeWin', []) if x.get('flag')]:
                set_flags.add(g['flag'])
            for sp in b.get('specials', []):
                cond(sp.get('if'), k + '/special')
            for g in b.get('gauges', []):
                set_vars.add('g_' + g['id'])
            for sf in b.get('startFx', []):
                cond(sf.get('if'), k + '/startFx')
    for sl in n.get('slots') or []:
        cond(sl.get('if'), k)
        eff(sl.get('effects'), k)
        link(k, sl.get('to'), f'slot {sl.get("id")}')
    if n.get('type') == 'assign' and not n.get('slots'):
        errors.append(f'{k}: 흩어질 자리 없음')
    if n.get('type') == 'code' and not n.get('answers'):
        errors.append(f'{k}: 암호 답 없음')
    if not (n.get('next') or n.get('end') or n.get('endless') or n.get('choices') or n.get('type') in ('talk', 'battle', 'code', 'assign')):
        errors.append(f'{k}: 다음 장면 없음')
    if n.get('choices') and not n.get('next'):
        for c in n['choices']:
            for oc, r in (c.get('results') or {}).items():
                if not r.get('to') and not n.get('next'):
                    errors.append(f'{k}: 선택 {c["id"]} 결과 다음 장면 없음')

# 도달 가능성
start = camp['start']
seen = set()
stack = list(start.values())
while stack:
    k = stack.pop()
    if k in seen or k not in nodes:
        continue
    seen.add(k)
    n = nodes[k]
    outs = []
    for key in ('next', 'win', 'lose', 'ok', 'fail'):
        outs += targets(n.get(key))
    for c in n.get('choices') or []:
        for r in (c.get('results') or {}).values():
            outs += targets(r.get('to'))
    for sl in n.get('slots') or []:
        outs += targets(sl.get('to'))
    if n.get('type') == 'talk':
        npc = npcs.get(n['npc']) if isinstance(n.get('npc'), str) else n.get('npc')
        for e in (npc or {}).get('exits', []):
            outs += targets(e.get('to'))
    stack += outs
unreach = [k for k in nodes if k not in seen]

for f, where in sorted(used_flags):
    if f not in set_flags:
        warns.append(f'플래그 {f} 를 쓰지만 켜는 곳이 없음 ({where})')
for f, where in sorted(used_know):
    if f not in set_know:
        warns.append(f'지식 {f} 를 쓰지만 얻는 곳이 없음 ({where})')
for v in used_vars:
    if v not in set_vars:
        warns.append(f'변수 {v} 를 쓰지만 바꾸는 곳이 없음')

print('chapters', camp['chapters'], 'nodes', len(nodes))
for e in errors:
    print('ERROR', e)
for w in warns:
    print('WARN ', w)
if unreach:
    print('UNREACHABLE', unreach)
print('OK' if not errors else f'{len(errors)} errors')

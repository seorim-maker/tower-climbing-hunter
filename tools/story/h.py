"""이야기 데이터 빌더 공통 조각. 각 챕터 파일이 data/<id>.json을 만든다."""
import json
import os

PB = '---'
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'data')


def T(who, text):
    """대사 한 줄"""
    return {"who": who, "text": text}


def note(t):
    return '※ ' + t


def ch(text, **kw):
    """선택지 결과 하나 (lines + 효과)"""
    out = {"lines": text if isinstance(text, list) else [text]}
    out.update(kw)
    return out


def sec(id_, title, text, **kw):
    """비밀 정보 (핸드아웃)"""
    out = {"id": id_, "title": title, "text": text}
    out.update(kw)
    return out


def split_views(data):
    """한 묘사에 문단(빈 줄)이 여럿이면 문단마다 따로 넣는다"""
    for n in data.get('nodes', {}).values():
        out = []
        for v in n.get('views') or []:
            parts = [x.strip() for x in v['text'].split('\n\n') if x.strip()]
            for i, t in enumerate(parts):
                w = dict(v, text=t)
                if isinstance(v.get('line'), int):
                    w['line'] = v['line'] + i
                out.append(w)
        if out:
            n['views'] = out


def dump(name, data):
    split_views(data)
    path = os.path.join(DATA, name + '.json')
    with open(path, 'w') as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print(name, len(data.get('nodes', {})), 'nodes', os.path.getsize(path), 'bytes')

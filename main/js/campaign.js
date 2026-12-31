import { setCalendar } from './game.js';

// 여러 층(챕터) 파일을 하나로 합친다.
// data/campaign.json 에 적힌 순서대로 data/<id>.json 을 읽어,
// 장면·아이템·NPC·보스를 한 덩어리로 묶고 장면마다 어느 챕터 소속인지(chap) 적어 둔다.

export async function loadCampaign(loadJson) {
  const camp = await loadJson('data/campaign.json');
  const files = await Promise.all(camp.chapters.map((id) => loadJson(`data/${id}.json`)));
  const out = {
    id: camp.id,
    title: camp.title,
    start: camp.start,
    calendar: camp.calendar || null,
    part2: camp.part2 || null, part3: camp.part3 || null, part4: camp.part4 || null, part1End: camp.part1End || null, preset2: camp.preset2 || null,
    chapters: {},
    order: camp.chapters,
    nodes: {},
    items: {},
    npcs: {},
    bosses: {},
    shop: [], // 상점 목록 [{item, price}]
    recipes: {}, // 요리법
    daily: {}, // 일상 하루 고르기 문장
  };
  // 공용 데이터: 상점·요리·일상 (층 파일과 같은 방식으로 아이템을 합친다)
  if (camp.common) {
    const common = await loadJson(`data/${camp.common}.json`);
    Object.assign(out.items, common.items || {});
    Object.assign(out.bosses, common.bosses || {});
    out.shop = common.shop || [];
    out.shopWeek = common.shopWeek || 9;
    out.recipes = common.recipes || {};
    out.daily = common.daily || {};
    // 장비 등급, 백화점·대장간·경매장, 전리품, 행운 줍기
    // 일상 지도, 헌터 일·고등급 게이트 이벤트도 여기
    for (const k of ['equipGrades', 'dept', 'smith', 'auction', 'drops', 'luck', 'map', 'maps', 'gateEvents']) out[k] = common[k] || null;
    // 일상에서 만나는 NPC와 그 대화 장면 (챕터에 속하지 않는다)
    Object.assign(out.npcs, common.npcs || {});
    for (const [k, n] of Object.entries(common.nodes || {})) out.nodes[k] = { ...n, chap: null, common: true };
  }
  // 신문·세계 정세 (진행과 날짜에 따라 바뀐다)
  out.news = camp.news ? await loadJson(`data/${camp.news}.json`) : null;
  for (const c of files) {
    out.chapters[c.id] = {
      id: c.id, kind: c.kind || 'floor', floor: c.floor, title: c.title, mission: c.mission || '',
      meter: c.meter || null, init: c.init || null, chatWatch: c.chatWatch || null,
      places: c.places || {}, people: c.people || {}, harsh: Boolean(c.harsh), thoughtsLoud: Boolean(c.thoughtsLoud), wall: Boolean(c.wall),
    };
    for (const key of ['items', 'npcs', 'bosses']) {
      for (const [k, v] of Object.entries(c[key] || {})) {
        if (out[key][k] && JSON.stringify(out[key][k]) !== JSON.stringify(v)) throw new Error(`${c.id}: ${key}.${k} 이름이 겹칩니다`);
        out[key][k] = v;
      }
    }
    for (const [k, n] of Object.entries(c.nodes)) {
      if (out.nodes[k]) throw new Error(`${c.id}: 장면 이름 ${k}이(가) 겹칩니다`);
      out.nodes[k] = { ...n, chap: c.id };
    }
  }
  setCalendar(out.calendar);
  return out;
}

"""본 게임 공통 데이터 → main/data/common.json: 물건·상점·요리·일상·지도·게이트 출동·돌발·NPC 대화·장비·백화점·대장간·경매"""
import economy as eco
import surprise
from daily import MAP, daily
from daily_npc import TALK_NODES, TALK_NPCS
from gates import GATE_BOSSES, GATE_EVENTS
from h import dump, extras
from items import SHOP_WEEK, items, recipes, shop

items.update(eco.equipment)
items.update(eco.materials)
items.update(eco.divine_foods)
shop = shop + eco.shop_equipment
daily["surprises"] = surprise.SURPRISES
# 6챕터부터는 xN.py가 더한다: 서울 밖 지도(MAPS), 물건(ITEMS), 요리법(RECIPES), 일상 대화(TALK_NPCS·TALK_NODES), 게이트 출동(GATES·GATE_BOSSES)
maps = {}
for x in extras('MAPS'):
    maps.update(x)
for name, store in (('ITEMS', items), ('RECIPES', recipes), ('TALK_NPCS', TALK_NPCS), ('TALK_NODES', TALK_NODES), ('GATE_BOSSES', GATE_BOSSES)):
    for x in extras(name):
        dup = [k for k in x if k in store and store[k] != x[k]]
        assert not dup, (name, dup)
        store.update(x)
for x in extras('TOPICS'):  # 있던 일상 대화 NPC에 새 이야깃거리 (앞에 넣어 먼저 알아듣게)
    for k, topics in x.items():
        TALK_NPCS[k]["topics"] = [*topics, *TALK_NPCS[k]["topics"]]
for x in extras('GATES'):
    GATE_EVENTS["list"].extend(x)
for x in extras('SHOP'):
    shop = shop + x

bosses = {
    "spar": {"pvp": True, "name": "대련", "bgm": "boss_duel",
             "intro": "관리국 지하 훈련장. 매트 위에 두 사람이 마주 선다. 벽에 ‘부수면 변상’이라고 적혀 있다. 한쪽이 쓰러지면 끝난다."},
    **GATE_BOSSES,
}

dump('common', {
    "id": "common", "items": items, "shop": shop, "shopWeek": SHOP_WEEK, "recipes": recipes, "daily": daily, "bosses": bosses,
    "npcs": TALK_NPCS, "nodes": TALK_NODES, "equipGrades": eco.EQUIP_GRADES, "dept": eco.dept, "smith": eco.smith, "auction": eco.auction,
    "drops": eco.drops, "luck": eco.luck, "map": MAP, "maps": maps, "gateEvents": GATE_EVENTS,
})

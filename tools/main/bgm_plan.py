"""장면별 브금 배치표 (25차 피드백 7·8번: 돌려쓰지 않기, 클라이맥스 노래는 뒤 장면까지 이어 가기).

장면 글(cN.py)에 적힌 곡보다 이 표가 우선한다. h.dump가 챕터를 쓸 때 덮어쓴다.
번호는 bgm/ 파일 번호. '노드/캐릭터'는 apart 장면에서 그 사람 쪽 곡만 바꾼다.
"""

from remix_list import LIST

SONGS = {n.split("_")[1]: n for n in """
bgm_24_snow_stairs bgm_31_world_front bgm_32_veil_ruins bgm_33_last_battle bgm_34_after_rain_hangang bgm_35_white_garden
bgm_26_maneria_store bgm_27_forge_workshop bgm_28_pandora_auction bgm_36_night_pursuit bgm_37_seoul_crisis bgm_38_quiet_table bgm_39_named_foe
bgm_45_spring_seoul bgm_46_seoul_night_lights bgm_47_gate_rush bgm_48_rank_break bgm_49_smiling_calamity bgm_50_margin_notes
bgm_51_blank_page bgm_52_handshake bgm_53_storybook_city bgm_54_curtain_call bgm_55_quiet_evidence bgm_56_fog_sea
bgm_57_neon_river bgm_58_harbour_sun bgm_59_red_border bgm_60_winter_rail bgm_61_unsent_words bgm_62_fog_island bgm_63_perfect_tea bgm_64_seven_banners bgm_65_lullaby_village bgm_66_last_page
bgm_67_main_title bgm_68_main_ending bgm_70_vocal_04
bgm_73_first_alarm bgm_74_narrow_room bgm_75_two_rhythms bgm_76_odd_rules bgm_77_old_flag bgm_78_bronze_scale
bgm_79_deep_pressure bgm_80_golden_shield bgm_81_after_the_noise bgm_82_fine_print bgm_83_glass_letters bgm_84_ten_seconds
bgm_85_held_breath bgm_86_rooftop_rain bgm_87_early_summer bgm_88_night_shift bgm_89_names_aloud bgm_90_market_walk
bgm_91_theme_taeha bgm_91b_theme_taeha bgm_92_theme_hanryeong bgm_92b_theme_hanryeong bgm_93_low_pulse bgm_94_counting_down bgm_95_cold_air bgm_96_under_pressure bgm_97_tiptoe bgm_98_think_fast bgm_99_swarm bgm_100_hard_shell bgm_101_crooked_march bgm_102_street_gate
bgm_103_before_it_breaks bgm_103b_before_it_breaks bgm_104_something_huge bgm_104b_something_huge bgm_105_borrowed_waltz bgm_105b_borrowed_waltz bgm_106_hold_the_line bgm_106b_hold_the_line bgm_107_quiet_dread bgm_107b_quiet_dread bgm_108_old_rooms bgm_108b_old_rooms bgm_109_chase_in_rain bgm_109b_chase_in_rain bgm_110_still_standing bgm_110b_still_standing
bgm_111_evening_home bgm_112_market_day bgm_113_night_street bgm_114_desk_hours bgm_115_far_city bgm_116_sparring
bgm_117_talk_till_late bgm_117b_talk_till_late bgm_118_alone_with_it bgm_119_what_was_hidden bgm_119b_what_was_hidden bgm_120_until_tomorrow
""".split() + list(LIST)}   # LIST: 받은 곡을 변주한 것 (remix.py)

# 새 곡이 오기 전에 대신 틀 곡 (main/js/bgm.js BGM_FALLBACK과 같아야 한다. check.py가 견준다)
FALLBACK = {"73": "47", "74": "39", "75": "31", "76": "32", "77": "56", "78": "39", "79": "56", "80": "33", "81": "34",
            "82": "48", "83": "35", "84": "37", "85": "36", "86": "61", "87": "45", "88": "38", "89": "61", "90": "45"}

PLAN = {
    "c1": """
        73 t02 t03 t04 t05 h03 h04 e1_01
        81 c1_03L c1_05
        83 h12
        52 c1_07""",
    "c2": """
        50 t23
        46 h23 c2_05
        83 h24 h28
        74 c2_09a
        81 c2_09aL c2_09bL""",
    "c3": """
        73 c3_07
        88 c3_08 t39
        75 c3_09 c3_10 c3_11 c3_11L
        81 c3_12
        83 h38""",
    "c4": """
        53 c4_02 c4_12b
        83 h43 h46
        88 c4_07 c4_13
        81 c4_10L
        61 c4_11
        50 t44
        54 c4_15L c4_16""",
    "c5": """
        55 c5_06
        83 h55 h57
        88 c5_11
        76 c5_12 c5_12L c5_13
        81 t57""",
    "c6": """
        81 c6_06L
        89 c6_07 c6_08
        77 c6_12 c6_13 c6_13L c6_14
        83 h63
        50 t65""",
    "c7": """
        50 t72b
        78 c7_13 c7_14 c7_14L
        36 c7_17L
        81 c7_19
        83 h73""",
    "c8": """
        58 c8_07 c8_11
        79 c8_12 c8_13 c8_14 c8_15 c8_15L
        80 c8_16 c8_17 c8_17L c8_18
        89 c8_19
        61 t84 t86
        38 t85
        83 h83 c8_23 h86""",
    "c9": """
        52 c9_02 c9_04
        47 c9_03 c9_03L
        82 c9_14 c9_15 c9_15L
        81 c9_16
        61 c9_17 c9_18
        46 t93
        88 c9_20 c9_21 c9_22 c9_24
        64 c9_26
        52 h9
        83 h91 h95""",
    "c10": """
        52 c10_01 c10_02
        89 t101 c10_03 c10_14 c10_15
        81 c10_04L
        88 c10_07
        83 h102 h103
        84 c10_09 c10_10 c10_11 c10_12 c10_12L
        51 c10_16""",
    "c11": """
        88 c11_01 c11_02 c11_03
        50 t111
        83 h111
        85 c11_03b c11_04 c11_05 c11_06 c11_07 t112
        85 c11_04/taeha c11_05/taeha c11_06/taeha c11_07/taeha
        36 c11_08 c11_09 c11_10
        63 c11_11
        48 c11_12 c11_12L
        38 t113
        86 c11_15 c11_16 c11_17 c11_18""",
    "c12": """
        88 c12_01 c12_08
        87 c12_02 t12_1
        83 h12_1 h12_2
        58 c12_03 c12_end
        59 c12_04 c12_06
        52 c12_05
        89 t12_2 c12_13
        73 c12_07
        81 c12_07L c12_09
        46 c12_star h12_3
        87 hcai
        63 c12_10
        38 c12_11
        85 c12_12L
        61 c12_14
        50 t12_3""",
    "c13": """
        85 c13_01
        55 c13_12
        90 c13_02
        88 c13_03 c13_04
        61 t13_1 t13_2 t13_4
        83 h13_1 h13_2 h13_3
        76 c13_05 c13_06 t13_7 t13_7f h13_7 h13_7f c13_08
        52 c13_09
        50 t13_3
        75 c13_10
        81 c13_11L
        84 c13_13
        54 c13_14
        82 c13_15
        89 c13_16
        63 h13_4
        34 hrain
        27 c13_17 t13_5 h13_5
        38 c13_18
        86 t13_6 h13_6""",
    "c14": """
        87 c14_01
        58 c14_02 c14_19
        59 c14_03 c14_09 c14_10
        90 hline
        63 c14_04
        88 c14_05
        56 c14_06 c14_07
        61 t14_1 h14_1 c14_20
        79 c14_08
        81 c14_08L c14_16 c14_18L
        38 c14_11 c14_end
        89 c14_12 c14_13 c14_13b
        82 c14_14
        86 t14_2
        83 h14_2
        52 c14_15
        85 c14_17
        84 c14_18""",
    "c15": """
        58 c15_01 c15_18
        59 c15_02 c15_06
        82 c15_03 c15_05
        63 h15_1
        85 c15_04
        61 t15_1
        56 c15_07 c15_end
        75 c15_08
        81 c15_08L c15_15
        51 c15_09
        89 c15_10 c15_11 c15_11b c15_17
        79 c15_12
        88 c15_16 t15_2
        83 h15_2""",
    "c16": """
        85 c16_01
        59 c16_02
        51 c16_03
        56 c16_04
        38 t16_1 t16_2
        82 h16_1 c16_16
        63 c16_05
        79 c16_06
        81 c16_06L
        49 c16_08
        50 c16_11 c16_13
        89 c16_14 c16_14b
        58 c16_15
        83 h16_2
        87 hcai2
        90 c16_17
        55 c16_18
        34 c16_end""",
    "c17": """
        58 c17_01
        38 c17_02
        61 t17_1 t17_2 c17_11
        83 h17_1
        73 c17_03
        47 c17_04
        81 c17_04L c17_08L c17_12
        36 c17_05
        37 c17_06
        85 c17_07
        48 c17_08
        89 c17_09
        51 c17_10 h17_2
        63 c17_13 c17_14
        50 c17_15""",
    "c18": """
        50 c18_01/taeha t18_1 c18_08 c18_13
        49 c18_01/hanryeong
        56 h18_1 c18_15
        88 c18_02/taeha h18
        57 c18_02/hanryeong
        36 c18_03
        80 c18_04
        81 c18_04L c18_05
        61 c18_06 c18_07 t18_2
        55 c18_09a c18_11L
        82 c18_09b/taeha
        27 c18_09b/hanryeong
        85 c18_09c/taeha c18_16
        58 c18_09c/hanryeong
        51 c18_10
        75 c18_11
        83 c18_12
        38 h18_2
        46 c18_end""",
    "c19": """
        60 c19_01/taeha c19_02 c19_14
        24 c19_01/hanryeong h19
        85 c19_03
        73 c19_04
        61 c19_04L t19_2 h19_2 c19_20
        81 c19_05 c19_14L
        38 c19_06
        35 c19_08
        51 c19_09
        57 c19_10
        53 c19_11a
        36 c19_11b
        63 c19_12
        84 c19_13
        79 c19_15
        82 c19_16
        89 c19_17/taeha
        49 c19_17/hanryeong
        83 c19_18
        34 c19_21
        56 c19_end""",
    "c20": """
        90 c20_01/taeha
        52 c20_01 c20_01/hanryeong c20_21
        82 c20_02
        83 c20_03
        74 c20_04
        75 c20_05
        61 c20_05L c20_15
        51 c20_06
        85 c20_07
        86 c20_08
        63 c20_09 h20_12
        88 c20_10
        87 c20_11
        45 h20
        56 t20_12 c20_end
        54 c20_13
        36 c20_14
        78 c20_16
        81 c20_16L
        89 c20_17
        34 c20_18
        84 c20_19/taeha
        35 c20_19/hanryeong
        53 c20_20""",
    "c21": """
        82 c21_01
        56 c21_02
        76 t21_2 h21_2
        83 c21_04 h21_19
        74 c21_05b
        81 c21_05L t21_9 c21_15L
        85 c21_05 t21_12 h21_12
        61 c21_07 t21_19
        86 t21_8
        88 h21_8
        51 h21_9 c21_16
        34 hriv
        73 c21_10
        84 c21_11
        35 c21_14
        37 c21_15 c21_15b
        75 c21_15c
        52 c21_17
        89 c21_18
        46 c21_end""",
    "c22": """
        82 c22_01
        76 c22_02
        88 t22_3
        78 h22_3
        53 c22_04
        85 c22_05
        75 c22_06
        77 c22_06b
        81 c22_06L c22_13L
        86 c22_07
        58 c22_08
        51 c22_09
        37 c22_10
        63 c22_11 c22_14/hanryeong
        50 c22_12
        24 hsnow
        36 c22_13
        52 c22_14/taeha
        54 c22_15
        89 c22_16
        56 c22_17
        60 c22_18
        34 c22_end""",
    "c23": """
        73 c23_01
        58 c23_02
        46 c23_03/taeha
        28 c23_03/hanryeong
        82 c23_04
        90 hship
        36 c23_05
        27 c23_06
        52 c23_07
        81 t23_8 h23_8
        88 c23_09
        76 c23_10
        79 c23_11
        85 c23_12
        62 c23_13
        81 c23_13L c23_15L
        83 c23_14
        31 c23_15
        87 c23_16
        24 c23_17/taeha
        35 c23_17/hanryeong
        53 c23_18
        62 c23_end""",
    "c24": """
        38 c24_01
        46 c24_02/taeha
        86 c24_02/hanryeong
        62 hisl
        87 c24_03
        55 c24_04/taeha
        51 c24_04/hanryeong
        35 t24_5 h24_5
        52 c24_06
        79 c24_07
        74 b24_1
        90 c24_07L
        82 c24_08
        49 c24_10/taeha
        24 c24_10/hanryeong
        85 c24_11
        75 b24_2
        26 c24_11L
        50 c24_12
        28 c24_13/taeha
        81 c24_13/hanryeong
        83 c24_14
        38 c24_end""",
    "c25": """
        76 c25_01
        61 c25_02/taeha
        82 c25_02/hanryeong
        87 hdub
        79 c25_03
        74 b25_1
        90 c25_03L
        28 c25_04
        45 t25_5
        83 h25_5
        85 c25_06
        34 c25_07
        77 c25_08
        39 b25_2
        55 c25_08L
        89 c25_09
        81 c25_10/taeha
        53 c25_10/hanryeong
        62 c25_end""",
    "c26": """
        62 c26_01
        35 hldn
        55 c26_02/taeha
        38 c26_02/hanryeong
        78 c26_03
        76 b26_0
        84 b26_1
        51 c26_04L
        55 c26_05
        52 c26_05b
        63 t26_6
        75 c26_07
        51 c26_08/taeha
        48 c26_08/hanryeong
        82 c26_08b
        54 c26_09
        85 c26_10/taeha
        56 c26_10/hanryeong
        50 c26_11
        56 c26_end""",
    "c27": """
        90 c27_01
        38 c27_01/hanryeong
        55 c27_02
        46 hyr
        77 c27_03
        52 c27_04
        88 c27_05
        61 t27_6
        50 h27_6
        73 c27_07
        47 c27_08
        77 c27_09
        85 c27_10
        79 c27_11
        80 b27_1
        81 c27_12L
        86 c27_12
        84 c27_13
        89 c27_14
        75 b27_2
        82 c27_15
        64 c27_16
        51 c27_end""",
    "c28": """
        27 c28_01
        31 c28_02
        24 c28_03
        34 c28_04
        90 hseo28
        75 t28_5
        76 h28_5
        84 c28_06
        82 c28_07
        83 c28_08
        73 c28_09
        47 b28_1
        79 c28_09L
        89 c28_10
        48 b28_2
        86 c28_10L
        85 c28_11
        58 c28_syd
        57 c28_sha
        60 c28_mos
        78 c28_cai
        59 c28_con
        80 c28_12
        64 c28_13
        61 c28_end""",
    "c29": """
        53 c29_01
        74 c29_03
        87 hvil
        75 t29_5
        54 h29_5
        76 c29_06
        85 c29_07
        73 b29_1
        61 c29_08
        39 b29_2
        79 c29_09L
        89 c29_10
        35 c29_11
        51 c29_end""",
    "c30": """
        51 c30_01
        82 hlib
        76 b30_1
        75 c30_03
        85 c30_04
        63 c30_05 t30_6
        74 c30_07
        61 c30_08
        84 c30_09
        49 b30_2
        79 c30_09L
        32 c30_10
        89 c30_11
        34 c30_12
        31 c30_end
        48 c30_d1
        36 c30_d2
        84 c30_d3
        35 c30_dend""",
    "c32": """
        75 c32_01
        37 c32_02
        62 hdub32
        63 t32_3
        87 h32_3 c32_13/hanryeong
        85 c32_04
        47 c32_05
        67 b32_1 c32_05L
        58 c32_06
        65 c32_07 c32_07b
        66 c32_08 c32_10 c32_11
        82 c32_09
        90 hspring
        34 c32_12
        38 c32_13
        89 c32_14
        45 c32_15 c32_17
        73 c32_16
        48 b32_2
        68 c32_e1 c32_e2 c32_e3""",
    "c31": """
        31 c31_01
        65 c31_02
        27 hwin
        34 t31_3
        82 h31_3
        24 t31_4
        74 c31_05
        39 b31_1
        85 c31_06
        35 c31_07
        64 c31_08
        33 b31_2
        84 c31_09L
        51 c31_bad
        70 c31_09 c31_10 c31_end""",
}

# 이야기 밖(일상 게이트 전투 등)에서 보스 곡으로 나올 때
BOSSES = {"downowl": "80", "whitepost": "75", "chalk_guard": "76", "kalix26": "84", "vow_lock": "74", "vow_uniform": "39", "stl_lice": "74", "stl_collect": "75", "voy_conch": "74", "voy_knight": "80", "snw_mareum": "77", "snw_reader": "79", "riv_kiln": "74", "riv_flood": "75", "owe_night": "75", "owe_full": "78", "sib_wolf": "73", "sib_engine": "60", "mask_exec": "74", "tide_crab": "75", "door_hand": "76", "fog_general": "77", "sh_keeper": "78", "syd_angler": "79",
          "syd_drake": "80", "ny_target4": "47", "ny_foreman": "82", "la_ten": "84", "tea_unknown": "48", "cai_maw": "73", "cai_fogwall": "59", "hg_priest": "75", "hg_underpass": "79", "eq_fog": "79", "eq_breath": "84", "snk_guard": "75", "zp_beast": "79", "zp_overload": "49", "red_sky": "47", "red_count": "48", "hunt_thunder": "80", "hunt_chair": "75"}

# 이 허브부터는 초여름: 봄 곡(45)이 나올 자리에 초여름 곡(87)
SUMMER = {"h9b", "h10", "hcai", "hcai2"}

# 일상 지도의 장소마다: 낮 곡[/밤 곡]. 안 적은 곳은 그 허브의 곡
SPOTS = {
    "wn_desk": "83", "wn_syd": "58", "wn_seo": "34", "wn_sha": "57", "wn_mos": "60", "wn_cai": "78", "wn_con": "59", "wn_ny": "90", "wn_door": "89", "wn_pot": "53", "wn_heap": "82", "wn_frame": "27",
    "d3_lib": "62", "d3_ice": "85", "d3_quay": "58", "d3_roof": "57", "d3_sq": "78", "d3_stop": "60", "d3_hill": "59", "d3_gate": "90", "d3_market": "37", "d3_bridge": "87", "d3_tower": "74", "d3_candy": "76",
    "s3_room": "111", "s3_pent": "87", "s3_forge": "27", "s3_wall": "34", "s3_tower": "59", "s3_desk": "114", "s3_ward": "89", "s3_hae": "90", "s3_bus": "75", "s3_post": "66", "s3_salon": "63", "s3_hear": "77", "s3_duck": "58", "s3_market": "112", "s3_rest": "65", "s3_bike": "87",
    "vy_cabt": "87/24", "vy_cabh": "35/52", "vy_deck": "58/46", "vy_bridge": "82/88", "vy_mess": "90/38", "vy_eng": "27", "vy_hold": "63", "vy_mast": "115/57", "vy_bow": "58/34", "vy_boat": "90",
    "sw_home": "87", "sw_attic": "24/52", "sw_camp": "88", "sw_post": "114", "sw_air": "58/90", "sw_giwon": "85", "sw_ward": "83", "sw_ham": "89", "sw_market": "90/113", "sw_road": "24/56", "sw_hq": "81/88", "sw_mast": "35/56", "sw_soup": "27", "sw_store": "88",
    "rv_home": "87", "rv_attic": "87/52", "rv_glass": "83", "rv_market": "112/113", "rv_forge": "27", "rv_paper": "85", "rv_eri": "63", "rv_park": "35/34", "rv_dome": "56", "rv_store": "113", "rv_hae": "53", "rv_ward": "53", "rv_hq": "56/88", "rv_hall": "52", "rv_gate": "61",
    "sm_home": "87", "sm_attic": "87/52", "sm_forge": "27", "sm_brush": "83", "sm_market": "112/57", "sm_hae": "53", "sm_station": "90/60", "sm_river": "35/34", "sm_store": "88", "sm_hq": "114/88", "sm_ward": "83", "sm_cloud": "54", "sm_tea": "63",
    "taehaHome": "111", "hanHome": "45/111", "mangwon": "112/113", "yeonnam": "112/113", "riverside": "90/46", "pub7": "46/38",
    "arena": "45/46", "bureau": "114/38", "command": "114/88", "clinic": "55", "lab": "114", "archive": "55",
    "jongno": "27", "obelisk": "26", "apex": "28",
    "sh_room7": "111", "sh_room17": "111", "sh_park": "112/57", "sh_night": "90/113", "sh_buro": "114", "sh_file": "55", "sh_clinic": "55",
    "syd_room_e": "38/111", "syd_room_w": "38/111", "syd_garden": "115/58", "syd_fish": "112/58",
    "ny_room_t": "111", "ny_room_h": "111", "ny_gym": "55", "ny_library": "114", "ny_bagel": "112/113", "ny_park": "115/46", "ny_gukbap": "90/46",
    "cai_room_t": "38/111", "cai_room_h": "38/111", "cai_front": "55/88", "cai_camp": "90/38", "cai_ward": "55", "cai_bazaar": "112/46", "cai_bakery": "90/113",
    "cai_pier": "115/46", "cai_plaza": "115/113", "cai_cafe": "38", "cai_found": "63",
    "eq_room_t": "111", "eq_room_h": "111", "eq_stakes": "59/85", "eq_office": "114", "eq_clinic": "63", "eq_radio": "88", "eq_river": "115/57", "eq_mess": "90/38",
    "sn_home": "111", "sn_attic": "111/46", "sn_forge": "27", "sn_gukbap": "38", "sn_laundry": "113", "sn_vend": "57", "sn_books": "55", "sn_market": "112/46", "sn_ddm": "57",
    "sn_store": "113", "sn_deck": "58/113", "sn_48": "46", "sn_hq": "114/88", "sn_cell": "63", "sn_ward": "55",
    "ms_room_t": "111", "ms_room_h": "38/111", "ms_station": "115/57", "ms_under": "57", "ms_banya": "38", "ms_bridge": "90/24", "ms_books": "114", "ms_army": "88", "ms_soc": "82",
    "ms_metro": "53", "ms_soup": "38", "ms_field": "24", "ms_park": "87/113",
    "ny_ferry": "115/113", "ny_record": "46", "ny_theater": "46", "ny_harlem": "46/113",
    "yr_room": "111", "yr_attic": "111", "yr_mill": "112", "yr_desk": "114", "sv_attic": "111", "sv_market": "112", "sv_dong": "114",
}


# 10챕터부터: 챕터마다 저만의 팽팽한 곡(t·s)과 싸움 곡(b)을 둔다 (2027-01-01 유림: 긴장되는 데·전투 직전 곡이 너무 똑같다).
# PLAN보다 나중에 덮어쓴다. 변주 목록은 remix_list.py
TENSE = {
    "c10": """
        91 t102
        92 h104""",
    "c12": """
        t12 c12_06 c12_12L
        b12 c12_07
        91 t12_1
        92 h12_3""",
    "c13": """
        t13 c13_01 c13_10 c13_13
        b13 c13_11
        91b t13_6""",
    "c14": """
        93 c14_17
        b14 c14_08
        107 c14_07
        104 c14_18""",
    "c15": """
        94 c15_04
        t15 c15_07 c15_12
        b15 c15_08""",
    "c16": """
        96 c16_01 c16_02
        t16 h16_1
        b16 c16_06
        91 t16_2
        92 h16_2""",
    "c17": """
        t17 c17_05
        94 c17_07
        99 c17_04
        b17s c17_08
        110 c17_12
        91b t17_2""",
    "c18": """
        93 c18_09c/taeha c18_16
        t18 c18_10
        105 c18_11
        109 c18_03
        92b h18_2""",
    "c19": """
        95 c19_03 c19_15
        b19 c19_04
        107b c19_13
        109b c19_11b""",
    "c20": """
        97 c20_04 c20_14
        t20 c20_07 c20_19/taeha
        101 c20_05
        92 h20_12""",
    "c21": """
        98 t21_2 h21_2
        t21 c21_05 c21_11 t21_12 h21_12
        106 c21_15c
        91 t21_19""",
    "c22": """
        t22 c22_05 c22_06
        94 c22_10/taeha c22_10/hanryeong
        95 c22_13
        b22 c22_13b
        91b t22_3
        92b h22_3""",
    "c23": """
        t23 c23_01 c23_12
        s23 c23_10
        96 c23_11
        100 b23_1
        109b c23_05
        110b c23_15L""",
    "c24": """
        t24 c24_11
        99 b24_1
        b24r b24_2
        108 c24_07""",
    "c25": """
        t25 c25_01 c25_03
        93 c25_06
        b25 b25_1""",
    "c26": """
        97 c26_03
        t26 c26_08/hanryeong c26_10/taeha
        101 b26_0
        104 b26_1
        108b c26_07""",
    "c27": """
        t27 c27_07 c27_08 c27_10 c27_11
        98 c27_13
        b27 b27_1
        b27m b27_2""",
    "c28": """
        t28 c28_09 c28_09L
        s32 c28_11
        b28 b28_1
        103 c28_06
        104b b28_2
        110 c28_10L""",
    "c29": """
        t29 c29_03 t29_5
        98 c29_06
        b29 b29_1
        100 b29_2
        q23 c29_09L
        107b c29_07""",
    "c30": """
        t30 c30_03 c30_07
        s30 c30_09L c30_d1
        b30 b30_1
        103 c30_09
        105b b30_2
        107 c30_d2 c30_d3""",
    "c31": """
        t31 c31_05 c31_06 c31_09L
        106b b31_1
        91b t31_3""",
    "c32": """
        t32 c32_01
        94 c32_05
        103b c32_04 c32_04/taeha c32_04/hanryeong
        110b c32_06
        92b h32_3""",
}

# 자주 나오는 조용한 곡은 뒤로 갈수록 변주로 갈아 낀다: (첫 챕터, 끝 챕터, 바탕 곡, 대신할 곡)
VARY = [
    (14, 16, "81", "q81b"), (18, 18, "81", "q14"), (19, 19, "81", "q23"), (20, 20, "81", "q14"), (21, 23, "81", "q81d"), (24, 24, "81", "q14"), (25, 25, "81", "q23"), (27, 27, "81", "q81b"),
    (20, 32, "50", "q50b"), (18, 23, "51", "q51b"), (24, 32, "51", "q51c"), (19, 32, "55", "q55b"), (16, 21, "61", "q61b"), (22, 32, "61", "q61c"),
    (17, 23, "83", "q83b"), (24, 32, "83", "q83c"), (20, 32, "52", "q52b"), (19, 25, "89", "q89b"), (26, 31, "89", "q89c"), (20, 32, "63", "q63b"), (20, 32, "88", "q88b"), (21, 32, "82", "q82b"),
]

# 일상에서 오래 듣는 곡이 몇 곡에 몰려서 나눈 자리 (의뢰서 4). TENSE보다도 나중에 덮는다
DAILY = {
    "c10": "119 c10_08",
    "c11": "113 t113",
    "c12": """
        117 c12_14
        120 c12_end""",
    "c13": """
        111 c13_18
        117b t13_1""",
    "c14": """
        115 c14_02 hline
        118 t14_1 h14_1
        117 c14_11 c14_20
        120 c14_end""",
    "c15": """
        119 c15_09
        120 c15_end""",
    "c16": """
        115 hcai2
        119 c16_18""",
    "c17": """
        115 c17_01
        117 c17_02
        118 t17_1 c17_11""",
    "c18": """
        117 c18_06 c18_07
        119 c18_12
        118 t18_2""",
    "c19": """
        117b c19_06
        119 c19_09""",
    "c20": """
        112 c20_01/taeha
        119 c20_06
        117b c20_21
        120 c20_end""",
    "c21": """
        118 h21_9 h21_19
        119b c21_16
        117b c21_17""",
    "c23": """
        115 hship
        117 t23_8
        117b h23_8""",
    "c24": "111 c24_01 c24_end",
    "c25": "119b c25_02/taeha",
    "c26": """
        111 c26_02/hanryeong
        119b c26_05
        117 c26_11
        120 c26_end""",
    "c27": """
        117b t27_6
        120 c27_end""",
    "c30": "119b c30_01",
    "c32": "112 hspring",
}

# 일상에서 만나는 게이트 싸움(common의 gate_*): 허브마다 다른 곡
GATES = ["102", "bg1", "102", "bg2", "bg3"]
GATE_HUBS = ["h10", "hcai", "hrain", "hline", "hcai2", "h18", "h19", "h20", "hriv", "hsnow", "hship", "hisl", "hdub", "hldn", "hyr", "hseo28", "hvil", "hlib", "hwin", "hdub32", "hspring"]


def vary(name, nodes):
    no = int(name[1:]) if name[1:].isdigit() else 0
    swap = {SONGS[a]: SONGS[b] for s, e, a, b in VARY if s <= no <= e}

    def fix(o):
        if o.get("bgm") in swap:
            o["bgm"] = swap[o["bgm"]]
    for nid, n in nodes.items():
        fix(n)
        for side in (n.get("apart") or {}).values():
            fix(side)
        if nid in GATE_HUBS:
            n["gateBgm"] = SONGS[GATES[GATE_HUBS.index(nid) % len(GATES)]]


def place(name, nodes, plan):
    for line in plan.get(name, "").split("\n"):
        song, *ids = line.split() or [None]
        for nid in ids:
            nid, _, who = nid.partition("/")
            if nid not in nodes:
                raise SystemExit(f"bgm_plan {name}: 없는 장면 {nid}")
            target = nodes[nid]["apart"][who] if who else nodes[nid]
            target["bgm"] = SONGS[song]


def apply_map(m):
    """일상 지도 하나의 장소 곡 (common.py)"""
    for sid, spot in m["spots"].items():
        if sid in SPOTS:
            day, _, night = SPOTS[sid].partition("/")
            spot["bgm"] = SONGS[day]
            if night:
                spot["bgmNight"] = SONGS[night]


def apply(name, data):
    if name == "common":
        for m in [data["map"], *data["maps"].values()]:
            apply_map(m)
        for boss in data["bosses"].values():
            if boss.get("bgm") == "bgm_29_gate_battle":
                boss["bgm"] = SONGS["47"]
        data["bosses"]["spar"]["bgm"] = SONGS["116"]
        return
    nodes = data.get("nodes") or {}
    place(name, nodes, PLAN)
    vary(name, nodes)
    place(name, nodes, TENSE)
    place(name, nodes, DAILY)
    for nid in SUMMER & set(nodes):
        nodes[nid]["bgmSwap"] = {SONGS["45"]: SONGS["87"]}
    for bid, boss in (data.get("bosses") or {}).items():
        if bid in BOSSES:
            boss["bgm"] = SONGS[BOSSES[bid]]

"""BaZi reference tables: heavenly stems, earthly branches, Wu Xing cycles, animal compatibility."""

from __future__ import annotations

from typing import Any

STEMS: list[dict[str, Any]] = [
    {
        "han": "甲",
        "pinyin": "Jiǎ",
        "element": "Wood",
        "polarity": "Yang",
        "nature": "the great tree — upright leadership, growth, pioneering",
    },
    {
        "han": "乙",
        "pinyin": "Yǐ",
        "element": "Wood",
        "polarity": "Yin",
        "nature": "the vine/grass — adaptable, persistent, diplomatic",
    },
    {
        "han": "丙",
        "pinyin": "Bǐng",
        "element": "Fire",
        "polarity": "Yang",
        "nature": "the sun — radiant, generous, expressive, warm",
    },
    {
        "han": "丁",
        "pinyin": "Dīng",
        "element": "Fire",
        "polarity": "Yin",
        "nature": "the lamp/candle — focused, refined, illuminating",
    },
    {
        "han": "戊",
        "pinyin": "Wù",
        "element": "Earth",
        "polarity": "Yang",
        "nature": "the mountain — solid, dependable, steadfast",
    },
    {
        "han": "己",
        "pinyin": "Jǐ",
        "element": "Earth",
        "polarity": "Yin",
        "nature": "the field/soil — nurturing, receptive, productive",
    },
    {
        "han": "庚",
        "pinyin": "Gēng",
        "element": "Metal",
        "polarity": "Yang",
        "nature": "the axe/sword — decisive, righteous, forceful",
    },
    {
        "han": "辛",
        "pinyin": "Xīn",
        "element": "Metal",
        "polarity": "Yin",
        "nature": "the jewel — refined, sensitive, precise, elegant",
    },
    {
        "han": "壬",
        "pinyin": "Rén",
        "element": "Water",
        "polarity": "Yang",
        "nature": "the ocean/river — strategic, resourceful, flowing",
    },
    {
        "han": "癸",
        "pinyin": "Guǐ",
        "element": "Water",
        "polarity": "Yin",
        "nature": "the rain/mist — gentle, wise, penetrating, intuitive",
    },
]


BRANCHES: list[dict[str, Any]] = [
    {
        "han": "子",
        "pinyin": "Zǐ",
        "animal": "Rat",
        "element": "Water",
        "hidden": ["Guǐ"],
        "hours": "23:00–00:59",
    },
    {
        "han": "丑",
        "pinyin": "Chǒu",
        "animal": "Ox",
        "element": "Earth",
        "hidden": ["Jǐ", "Guǐ", "Xīn"],
        "hours": "01:00–02:59",
    },
    {
        "han": "寅",
        "pinyin": "Yín",
        "animal": "Tiger",
        "element": "Wood",
        "hidden": ["Jiǎ", "Bǐng", "Wù"],
        "hours": "03:00–04:59",
    },
    {
        "han": "卯",
        "pinyin": "Mǎo",
        "animal": "Rabbit",
        "element": "Wood",
        "hidden": ["Yǐ"],
        "hours": "05:00–06:59",
    },
    {
        "han": "辰",
        "pinyin": "Chén",
        "animal": "Dragon",
        "element": "Earth",
        "hidden": ["Wù", "Yǐ", "Guǐ"],
        "hours": "07:00–08:59",
    },
    {
        "han": "巳",
        "pinyin": "Sì",
        "animal": "Snake",
        "element": "Fire",
        "hidden": ["Bǐng", "Wù", "Gēng"],
        "hours": "09:00–10:59",
    },
    {
        "han": "午",
        "pinyin": "Wǔ",
        "animal": "Horse",
        "element": "Fire",
        "hidden": ["Dīng", "Jǐ"],
        "hours": "11:00–12:59",
    },
    {
        "han": "未",
        "pinyin": "Wèi",
        "animal": "Goat",
        "element": "Earth",
        "hidden": ["Jǐ", "Dīng", "Yǐ"],
        "hours": "13:00–14:59",
    },
    {
        "han": "申",
        "pinyin": "Shēn",
        "animal": "Monkey",
        "element": "Metal",
        "hidden": ["Gēng", "Rén", "Wù"],
        "hours": "15:00–16:59",
    },
    {
        "han": "酉",
        "pinyin": "Yǒu",
        "animal": "Rooster",
        "element": "Metal",
        "hidden": ["Xīn"],
        "hours": "17:00–18:59",
    },
    {
        "han": "戌",
        "pinyin": "Xū",
        "animal": "Dog",
        "element": "Earth",
        "hidden": ["Wù", "Xīn", "Dīng"],
        "hours": "19:00–20:59",
    },
    {
        "han": "亥",
        "pinyin": "Hài",
        "animal": "Pig",
        "element": "Water",
        "hidden": ["Rén", "Jiǎ"],
        "hours": "21:00–22:59",
    },
]


PINYIN_ELEM = {s["pinyin"]: s["element"] for s in STEMS}


# Wu Xing cycles
GENERATES = {
    "Wood": "Fire",
    "Fire": "Earth",
    "Earth": "Metal",
    "Metal": "Water",
    "Water": "Wood",
}


GENERATED_BY = {v: k for k, v in GENERATES.items()}


CONTROLS = {
    "Wood": "Earth",
    "Earth": "Water",
    "Water": "Fire",
    "Fire": "Metal",
    "Metal": "Wood",
}


CONTROLLED_BY = {v: k for k, v in CONTROLS.items()}


ELEMENT_ADVICE = {
    "Wood": "Strengthen with growth, learning, nature, green foods, the east, planning; weaken by pruning over-extension.",
    "Fire": "Strengthen with sunlight, joy, social warmth, red, the south, expression; weaken by cooling impulsiveness.",
    "Earth": "Strengthen with routine, grounding, yellow/brown foods, the centre, reliability; weaken by avoiding over-worry.",
    "Metal": "Strengthen with structure, precision, white/metal, the west, decluttering; weaken by softening rigidity.",
    "Water": "Strengthen with stillness, study, black/blue, the north, flow, intuition; weaken by avoiding withdrawal.",
}


ZODIAC_COMPAT = {
    "Rat": {"best": ["Dragon", "Monkey", "Ox"], "clash": "Horse", "harm": "Goat"},
    "Ox": {"best": ["Snake", "Rooster", "Rat"], "clash": "Goat", "harm": "Horse"},
    "Tiger": {"best": ["Horse", "Dog", "Pig"], "clash": "Monkey", "harm": "Snake"},
    "Rabbit": {"best": ["Goat", "Pig", "Dog"], "clash": "Rooster", "harm": "Dragon"},
    "Dragon": {"best": ["Rat", "Monkey", "Rooster"], "clash": "Dog", "harm": "Rabbit"},
    "Snake": {"best": ["Ox", "Rooster", "Monkey"], "clash": "Pig", "harm": "Tiger"},
    "Horse": {"best": ["Tiger", "Dog", "Goat"], "clash": "Rat", "harm": "Ox"},
    "Goat": {"best": ["Rabbit", "Pig", "Horse"], "clash": "Ox", "harm": "Rat"},
    "Monkey": {"best": ["Rat", "Dragon", "Snake"], "clash": "Tiger", "harm": "Pig"},
    "Rooster": {"best": ["Ox", "Snake", "Dragon"], "clash": "Rabbit", "harm": "Dog"},
    "Dog": {"best": ["Tiger", "Horse", "Rabbit"], "clash": "Dragon", "harm": "Rooster"},
    "Pig": {"best": ["Rabbit", "Goat", "Tiger"], "clash": "Snake", "harm": "Monkey"},
}


# Branch-pair relations (지지 관계) for compatibility between two people. Each table maps a
# pair of branches (written in a fixed order) to a short note; a pair can sit in more than
# one table (e.g. 巳申 is 육합, 형 and 파 at once).
BRANCH_SAN_HE = {  # 三合: two of the three branches of one frame (반합)
    ("申", "子"): "申子辰 수국(水局)의 두 글자",
    ("子", "辰"): "申子辰 수국(水局)의 두 글자",
    ("申", "辰"): "申子辰 수국(水局)의 두 글자",
    ("寅", "午"): "寅午戌 화국(火局)의 두 글자",
    ("午", "戌"): "寅午戌 화국(火局)의 두 글자",
    ("寅", "戌"): "寅午戌 화국(火局)의 두 글자",
    ("巳", "酉"): "巳酉丑 금국(金局)의 두 글자",
    ("酉", "丑"): "巳酉丑 금국(金局)의 두 글자",
    ("巳", "丑"): "巳酉丑 금국(金局)의 두 글자",
    ("亥", "卯"): "亥卯未 목국(木局)의 두 글자",
    ("卯", "未"): "亥卯未 목국(木局)의 두 글자",
    ("亥", "未"): "亥卯未 목국(木局)의 두 글자",
}

BRANCH_LIU_HE = {  # 六合
    ("子", "丑"): "子丑합 토(土)",
    ("寅", "亥"): "寅亥합 목(木)",
    ("卯", "戌"): "卯戌합 화(火)",
    ("辰", "酉"): "辰酉합 금(金)",
    ("巳", "申"): "巳申합 수(水)",
    ("午", "未"): "午未합 화·토(火·土)",
}

BRANCH_CHONG = {  # 沖: opposite branches
    ("子", "午"): "子午충",
    ("丑", "未"): "丑未충",
    ("寅", "申"): "寅申충",
    ("卯", "酉"): "卯酉충",
    ("辰", "戌"): "辰戌충",
    ("巳", "亥"): "巳亥충",
}

BRANCH_XING = {  # 刑
    ("寅", "巳"): "寅巳申 무은지형(無恩之刑)",
    ("巳", "申"): "寅巳申 무은지형(無恩之刑)",
    ("寅", "申"): "寅巳申 무은지형(無恩之刑)",
    ("丑", "戌"): "丑戌未 지세지형(持勢之刑)",
    ("戌", "未"): "丑戌未 지세지형(持勢之刑)",
    ("丑", "未"): "丑戌未 지세지형(持勢之刑)",
    ("子", "卯"): "子卯 무례지형(無禮之刑)",
    ("辰", "辰"): "辰辰 자형(自刑)",
    ("午", "午"): "午午 자형(自刑)",
    ("酉", "酉"): "酉酉 자형(自刑)",
    ("亥", "亥"): "亥亥 자형(自刑)",
}

BRANCH_PO = {  # 破
    ("子", "酉"): "子酉파",
    ("丑", "辰"): "丑辰파",
    ("寅", "亥"): "寅亥파",
    ("卯", "午"): "卯午파",
    ("巳", "申"): "巳申파",
    ("未", "戌"): "未戌파",
}

BRANCH_HAI = {  # 害 (also 穿)
    ("子", "未"): "子未해",
    ("丑", "午"): "丑午해",
    ("寅", "巳"): "寅巳해",
    ("卯", "辰"): "卯辰해",
    ("申", "亥"): "申亥해",
    ("酉", "戌"): "酉戌해",
}

BRANCH_YUAN_JIN = {  # 怨嗔
    ("子", "未"): "子未원진",
    ("丑", "午"): "丑午원진",
    ("寅", "酉"): "寅酉원진",
    ("卯", "申"): "卯申원진",
    ("辰", "亥"): "辰亥원진",
    ("巳", "戌"): "巳戌원진",
}

#: Relation tables in reporting order: (Korean name, hanja, table).
BRANCH_RELATIONS = (
    ("삼합", "三合", BRANCH_SAN_HE),
    ("육합", "六合", BRANCH_LIU_HE),
    ("충", "沖", BRANCH_CHONG),
    ("형", "刑", BRANCH_XING),
    ("파", "破", BRANCH_PO),
    ("해", "害", BRANCH_HAI),
    ("원진", "怨嗔", BRANCH_YUAN_JIN),
)


# Solar-term month boundaries: month branch starts when Sun reaches these tropical longitudes.
# Tiger month (寅, idx 2) begins at Li Chun, Sun = 315°.
SOLAR_TERM_START_LON = 315.0  # Li Chun → start of Tiger month / BaZi solar year

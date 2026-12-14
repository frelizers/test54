import random

# Country codes with language + timezone
REGIONS = {
    # Africa (34)
    "dz": ("ar-DZ", "Africa/Algiers"),
    "ao": ("pt-AO", "Africa/Luanda"),
    "bw": ("en-BW", "Africa/Gaborone"),
    "bi": ("fr-BI", "Africa/Bujumbura"),
    "cm": ("fr-CM", "Africa/Douala"),
    "ci": ("fr-CI", "Africa/Abidjan"),
    "cd": ("fr-CD", "Africa/Kinshasa"),
    "dj": ("fr-DJ", "Africa/Djibouti"),
    "gq": ("es-GQ", "Africa/Malabo"),
    "et": ("am-ET", "Africa/Addis_Ababa"),
    "ga": ("fr-GA", "Africa/Libreville"),
    "gm": ("en-GM", "Africa/Banjul"),
    "gn": ("fr-GN", "Africa/Conakry"),
    "ly": ("ar-LY", "Africa/Tripoli"),
    "mg": ("fr-MG", "Africa/Antananarivo"),
    "mw": ("en-MW", "Africa/Lilongwe"),
    "ml": ("fr-ML", "Africa/Bamako"),
    "mu": ("en-MU", "Indian/Mauritius"),
    "yt": ("fr-YT", "Indian/Mayotte"),
    "ma": ("ar-MA", "Africa/Casablanca"),
    "mz": ("pt-MZ", "Africa/Maputo"),
    "ne": ("fr-NE", "Africa/Niamey"),
    "ng": ("en-NG", "Africa/Lagos"),
    "re": ("fr-Re", "Indian/Reunion"),
    "st": ("pt-ST", "Africa/Sao_Tome"),
    "sn": ("fr-SN", "Africa/Dakar"),
    "sl": ("en-SL", "Africa/Freetown"),
    "so": ("so-SO", "Africa/Mogadishu"),
    "za": ("en-ZA", "Africa/Johannesburg"),
    "sz": ("en-SZ", "Africa/Mbabane"),
    "tz": ("sw-TZ", "Africa/Dar_es_Salaam"),
    "tg": ("fr-TG", "Africa/Lome"),
    "tn": ("ar-TN", "Africa/Tunis"),
    "zw": ("sn-ZW", "Africa/Harare"),
    # Americas (27)
    "ai": ("en-AI", "America/Anguilla"),
    "ag": ("en-AG", "America/Antigua"),
    "bb": ("en-BB", "America/Barbados"),
    "bz": ("en-BZ", "America/Belize"),
    "ca": ("en-CA", "America/Toronto"),
    "ky": ("en-KY", "America/Cayman"),
    "cl": ("es-CL", "America/Santiago"),
    "co": ("es-CO", "America/Bogota"),
    "cr": ("es-CR", "America/Costa_Rica"),
    "cu": ("es-CU", "America/Havana"),
    "cw": ("pap-CW", "America/Curacao"),
    "gl": ("kl-GL", "America/Nuuk"),
    "gd": ("en-GD", "America/Grenada"),
    "gt": ("es-GT", "America/Guatemala"),
    "gy": ("en-GY", "America/Guyana"),
    "ht": ("fr-HT", "America/Port-au-Prince"),
    "hn": ("es-HN", "America/Tegucigalpa"),
    "jm": ("en-JM", "America/Jamaica"),
    "mq": ("fr-MQ", "America/Fort_of_France"),
    "ni": ("es-NI", "America/Managua"),
    "pa": ("es-PA", "America/Panama"),
    "py": ("es-PY", "America/Asuncion"),
    "pe": ("es-PE", "America/Lima"),
    "kn": ("en-KN", "America/St_Kitts"),
    "sx": ("en-SX", "America/Gibraltar"),
    "tt": ("en-TT", "America/Port_of_Spain"),
    "ve": ("es-VE", "America/Caracas"),
    # Asia (28, Israel excluded)
    "am": ("hy-AM", "Asia/Yerevan"),
    "az": ("az-AZ", "Asia/Baku"),
    "bh": ("ar-BH", "Asia/Bahrain"),
    "bd": ("bn-BD", "Asia/Dhaka"),
    "bt": ("dz-BT", "Asia/Thimphu"),
    "bn": ("ms-BN", "Asia/Brunei"),
    "kh": ("km-KH", "Asia/Phnom_Penh"),
    "cn": ("zh-CN", "Asia/Shanghai"),
    "in": ("hi-IN", "Asia/Kolkata"),
    "id": ("id-ID", "Asia/Jakarta"),
    "ir": ("fa-IR", "Asia/Tehran"),
    "kz": ("kk-KZ", "Asia/Almaty"),
    "kg": ("ky-KG", "Asia/Bishkek"),
    "lb": ("ar-LB", "Asia/Beirut"),
    "mo": ("zh-MO", "Asia/Macau"),
    "mn": ("mn-MN", "Asia/Ulaanbaatar"),
    "mm": ("my-MM", "Asia/Yangon"),
    "np": ("ne-NP", "Asia/Kathmandu"),
    "om": ("ar-OM", "Asia/Muscat"),
    "pk": ("en-PK", "Asia/Karachi"),
    "ps": ("ar-PS", "Asia/Hebron"),
    "ph": ("en-PH", "Asia/Manila"),
    "ru": ("ru-RU", "Europe/Moscow"),
    "sa": ("ar-SA", "Asia/Riyadh"),
    "sg": ("en-SG", "Asia/Singapore"),
    "sy": ("ar-SY", "Asia/Damascus"),
    "tw": ("zh-TW", "Asia/Taipei"),
    "th": ("th-TH", "Asia/Bangkok"),
    "tr": ("tr-TR", "Europe/Istanbul"),
    "ae": ("ar-AE", "Asia/Dubai"),
    "uz": ("uz-UZ", "Asia/Tashkent"),
    # Europe (26)
    "by": ("be-BY", "Europe/Minsk"),
    "ba": ("bs-BA", "Europe/Sarajevo"),
    "hr": ("hr-HR", "Europe/Zagreb"),
    "cz": ("cs-CZ", "Europe/Prague"),
    "dk": ("da-DK", "Europe/Copenhagen"),
    "fi": ("fi-FI", "Europe/Helsinki"),
    "fr": ("fr-FR", "Europe/Paris"),
    "de": ("de-DE", "Europe/Berlin"),
    "gr": ("el-GR", "Europe/Athens"),
    "is": ("is-IS", "Atlantic/Reykjavik"),
    "ie": ("en-IE", "Europe/Dublin"),
    "xk": ("sq-XK", "Europe/Pristina"),
    "lv": ("lv-LV", "Europe/Riga"),
    "li": ("de-LI", "Europe/Vaduz"),
    "lt": ("lt-LT", "Europe/Vilnius"),
    "mt": ("mt-MT", "Europe/Malta"),
    "nl": ("nl-NL", "Europe/Amsterdam"),
    "pl": ("pl-PL", "Europe/Warsaw"),
    "pt": ("pt-PT", "Europe/Lisbon"),
    "ro": ("ro-RO", "Europe/Bucharest"),
    "sm": ("it-SM", "Europe/San_Marino"),
    "si": ("sl-SI", "Europe/Ljubljana"),
    "es": ("es-ES", "Europe/Madrid"),
    "se": ("sv-SE", "Europe/Stockholm"),
    "ua": ("uk-UA", "Europe/Kiev"),
    "gb": ("en-GB", "Europe/London"),
    # Oceania (11)
    "ck": ("en-CK", "Pacific/Rarotonga"),
    "fj": ("en-FJ", "Pacific/Fiji"),
    "gu": ("en-GU", "Pacific/Guam"),
    "ki": ("en-KI", "Pacific/Tarawa"),
    "mh": ("en-MH", "Pacific/Majuro"),
    "nz": ("en-NZ", "Pacific/Auckland"),
    "mp": ("en-MP", "Pacific/Saipan"),
    "pw": ("en-PW", "Pacific/Palau"),
    "sb": ("en-SB", "Pacific/Honiara"),
    "to": ("to-TO", "Pacific/Tongatapu"),
    "vu": ("en-VU", "Pacific/Efate")
}
# gb is the ISO code used in workflows - alias uk to gb
REGIONS["uk"] = REGIONS["gb"]

DEFAULT_LANG = "en-US"
DEFAULT_TZ = "UTC"

# Device aliases - workflow sends "iphone", internal key is "ios"
DEVICE_ALIASES = {"iphone": "ios", "ip": "ios", "apple": "ios"}

# Android device models by brand - top 50 countries (Israel excluded),
# including India (Micromax, Lava, Karbonn, Intex, Jio, Celkon) and Pakistan
# (QMobile, VGO Tel, XMobile, E-TACHI). ~1000 models total.
ANDROID_MODELS = {
    # --- Samsung (Korea) ---
    "samsung": [
        "Galaxy S25 Ultra", "Galaxy S25+", "Galaxy S25", "Galaxy S24 Ultra", "Galaxy S24+", "Galaxy S24",
        "Galaxy S23 Ultra", "Galaxy S23+", "Galaxy S23", "Galaxy S22", "Galaxy S21", "Galaxy S20",
        "Galaxy A56", "Galaxy A55", "Galaxy A54", "Galaxy A53", "Galaxy A35", "Galaxy A34", "Galaxy A33", "Galaxy A32",
        "Galaxy A25", "Galaxy A24", "Galaxy A23", "Galaxy A22", "Galaxy A16", "Galaxy A15", "Galaxy A14", "Galaxy A13",
        "Galaxy A12", "Galaxy A11", "Galaxy A05", "Galaxy A04", "Galaxy A03", "Galaxy A02", "Galaxy A01",
        "Galaxy M55", "Galaxy M54", "Galaxy M35", "Galaxy M34", "Galaxy M33", "Galaxy M14", "Galaxy M13", "Galaxy M12",
        "Galaxy F54", "Galaxy F34", "Galaxy F23", "Galaxy F15", "Galaxy F14",
        "Galaxy Z Fold 6", "Galaxy Z Fold 5", "Galaxy Z Fold 4", "Galaxy Z Flip 6", "Galaxy Z Flip 5", "Galaxy Z Flip 4",
        "Galaxy Note 20", "Galaxy Note 10", "Galaxy S10", "Galaxy S9", "Galaxy A50", "Galaxy A70", "Galaxy M30", "Galaxy J7",
    ],
    # --- Xiaomi / Redmi / POCO (China) ---
    "xiaomi": [
        "Xiaomi 15 Ultra", "Xiaomi 15 Pro", "Xiaomi 15", "Xiaomi 14 Ultra", "Xiaomi 14 Pro", "Xiaomi 14",
        "Xiaomi 13 Pro", "Xiaomi 13", "Xiaomi 12 Pro", "Xiaomi 12", "Mi 11", "Mi 10", "Mi 9", "Mi A3",
    ],
    "redmi": [
        "Redmi Note 14 Pro+", "Redmi Note 14 Pro", "Redmi Note 14", "Redmi Note 13 Pro+", "Redmi Note 13 Pro", "Redmi Note 13",
        "Redmi Note 12 Pro", "Redmi Note 12", "Redmi Note 11", "Redmi Note 10", "Redmi Note 9",
        "Redmi 14C", "Redmi 13C", "Redmi 12", "Redmi 10", "Redmi 9", "Redmi Go",
    ],
    "poco": [
        "POCO F7 Pro", "POCO F7", "POCO X7 Pro", "POCO X7", "POCO X6 Pro", "POCO X6",
        "POCO F5", "POCO F3", "POCO X3 Pro", "POCO M6 Pro", "POCO M6", "POCO M3",
    ],
    # --- OnePlus (China/India) ---
    "oneplus": [
        "OnePlus 13", "OnePlus 12", "OnePlus 12R", "OnePlus 11", "OnePlus 10 Pro", "OnePlus 10T",
        "OnePlus 9", "OnePlus 9R", "OnePlus 8", "OnePlus 8T", "OnePlus 7T", "OnePlus 7 Pro",
        "OnePlus 6T", "OnePlus 5T", "Nord 4", "Nord CE 4", "Nord CE 3", "Nord N20", "Nord N10", "Nord",
    ],
    # --- Oppo / OnePlus family (China) ---
    "oppo": [
        "Oppo Find X8 Pro", "Oppo Find X8", "Oppo Find X7 Ultra", "Oppo Find X7", "Oppo Find X6 Pro",
        "Oppo Find N5", "Oppo Find N3", "Oppo Reno 12 Pro", "Oppo Reno 12", "Oppo Reno 11 Pro", "Oppo Reno 11",
        "Oppo Reno 10 Pro", "Oppo Reno 10", "Oppo A79", "Oppo A78", "Oppo A58", "Oppo A38", "Oppo A18",
        "Oppo A17", "Oppo A16", "Oppo A94", "Oppo A93", "Oppo A74", "Oppo A54",
    ],
    # --- Vivo / iQOO (China) ---
    "vivo": [
        "Vivo X200 Pro", "Vivo X200", "Vivo X100 Pro", "Vivo X100", "Vivo X90 Pro", "Vivo X90",
        "Vivo V40", "Vivo V40 Pro", "Vivo V30 Pro", "Vivo V30", "Vivo V29", "Vivo V27",
        "Vivo Y300", "Vivo Y200", "Vivo Y27", "Vivo Y16", "Vivo T3", "Vivo S16",
    ],
    "iqoo": [
        "iQOO 13", "iQOO 12", "iQOO 11", "iQOO Neo 9 Pro", "iQOO Neo 9", "iQOO Z9", "iQOO Z7", "iQOO Z6",
    ],
    # --- Realme (China/India) ---
    "realme": [
        "Realme GT 7 Pro", "Realme GT 6", "Realme GT 5 Pro", "Realme GT Neo 6", "Realme GT 2 Pro",
        "Realme 14 Pro+", "Realme 14 Pro", "Realme 13 Pro+", "Realme 13 Pro", "Realme 12 Pro+", "Realme 12 Pro", "Realme 12",
        "Realme 11 Pro+", "Realme 11 Pro", "Realme 11", "Realme Note 60", "Realme Note 50",
        "Realme C65", "Realme C67", "Realme C55", "Realme C53", "Realme C35", "Realme C33",
    ],
    # --- Honor (China) ---
    "honor": [
        "Honor Magic 7 Pro", "Honor Magic 7", "Honor Magic 6 Pro", "Honor Magic 6", "Honor Magic V3",
        "Honor 200 Pro", "Honor 200", "Honor 100 Pro", "Honor 100", "Honor 90 Pro", "Honor 90",
        "Honor X9c", "Honor X9b", "Honor X8b", "Honor X7c", "Honor Play 40",
    ],
    # --- Huawei (China) ---
    "huawei": [
        "Huawei Pura 70 Ultra", "Huawei Pura 70 Pro", "Huawei Pura 70", "Huawei Mate 60 Pro", "Huawei Mate 60",
        "Huawei P60 Pro", "Huawei P60", "Huawei Nova 12", "Huawei Y9a", "Huawei Y9 Prime",
    ],
    # --- Google Pixel (USA) ---
    "google": [
        "Pixel 9 Pro XL", "Pixel 9 Pro", "Pixel 9", "Pixel 9a", "Pixel 8 Pro", "Pixel 8", "Pixel 8a",
        "Pixel 7 Pro", "Pixel 7", "Pixel 7a", "Pixel 6 Pro", "Pixel 6", "Pixel 6a", "Pixel 5", "Pixel 4a",
    ],
    # --- Motorola (USA) ---
    "motorola": [
        "Motorola Edge 50 Ultra", "Motorola Edge 50 Pro", "Motorola Edge 40", "Motorola Edge 30",
        "Moto G85", "Moto G75", "Moto G54", "Moto G53", "Moto G42", "Moto G stylus 5G",
        "Moto e14", "Moto e13", "Moto G power", "Razr 40", "Razr 40 Ultra",
    ],
    # --- Nothing / CMF (UK) ---
    "nothing": [
        "Nothing Phone (3a) Pro", "Nothing Phone (3a)", "Nothing Phone (2a)", "Nothing Phone (2)", "Nothing Phone (1)",
        "CMF Phone 1", "CMF Phone 2 Pro",
    ],
    # --- Nokia (Finland) ---
    "nokia": [
        "Nokia G42 5G", "Nokia G32", "Nokia G21", "Nokia G20", "Nokia X30", "Nokia C32",
        "Nokia 8.3", "Nokia 7.2", "Nokia 5.4", "Nokia 4.2", "Nokia 3.4",
    ],
    # --- Sony (Japan) ---
    "sony": [
        "Sony Xperia 1 VI", "Sony Xperia 5 V", "Sony Xperia 10 VI", "Sony Xperia 10 V",
        "Sony Xperia 5 III", "Sony Xperia 1 III",
    ],
    # --- Asus (Taiwan) ---
    "asus": [
        "Asus ROG Phone 9", "Asus ROG Phone 8 Pro", "Asus Zenfone 11 Ultra", "Asus Zenfone 10",
        "Asus ROG Phone 7", "Asus Zenfone 9",
    ],
    # --- ZTE / nubia (China) ---
    "zte": [
        "ZTE nubia Z70 Ultra", "ZTE nubia Z60 Ultra", "ZTE Blade V50", "ZTE Axon 40",
        "nubia RedMagic 10 Pro", "nubia RedMagic 9 Pro",
    ],
    # --- Lenovo (China) ---
    "lenovo": [
        "Lenovo Legion Y70", "Lenovo Legion Pro", "Lenovo Z5 Pro",
    ],
    # --- HTC (Taiwan) ---
    "htc": [
        "HTC U24 Pro", "HTC U23 Pro", "HTC U23", "HTC One M9",
    ],
    # --- LG (Korea) ---
    "lg": [
        "LG Velvet 5G", "LG V50", "LG G8 ThinQ", "LG K71",
    ],
    # --- Sharp / Kyocera / Fujitsu (Japan) ---
    "sharp": [
        "Sharp Aquos R9", "Sharp Aquos R8", "Sharp Aquos sense8", "Sharp Aquos wish",
    ],
    "kyocera": [
        "Kyocera Digno", "Kyocera GRATICINA", "Kyocera Torino",
    ],
    "fujitsu": [
        "Fujitsu Arrows We", "Fujitsu Arrows Be", "Fujitsu Arrows Z",
    ],
    # --- Transsion: Tecno (China/Africa) ---
    "tecno": [
        "Tecno Spark 40 Pro 5G", "Tecno Spark 40 Pro", "Tecno Spark 40", "Tecno Spark 40C",
        "Tecno Spark 30 Pro", "Tecno Spark 30", "Tecno Spark 20 Pro", "Tecno Spark 20", "Tecno Spark 10",
        "Tecno Camon 40 Premier 5G", "Tecno Camon 40 Pro", "Tecno Camon 40", "Tecno Camon 30 Premier",
        "Tecno Camon 30 Pro", "Tecno Camon 30", "Tecno Camon 20 Pro", "Tecno Pop 9", "Tecno Pop 8",
    ],
    # --- Transsion: Infinix (China/Africa) ---
    "infinix": [
        "Infinix Note 40 Pro", "Infinix Note 40", "Infinix GT 20 Pro", "Infinix Hot 50", "Infinix Hot 50i",
        "Infinix Hot 40i", "Infinix Hot 30", "Infinix Zero 30", "Infinix Zero Ultra",
    ],
    # --- Transsion: Itel (China/Africa) ---
    "itel": [
        "Itel S23", "Itel S23+", "Itel P55", "Itel A70", "Itel A60", "Itel Vision 3",
    ],
    # --- India brands ---
    "micromax": [
        "Micromax IN Note 2", "Micromax IN 2b", "Micromax IN 1", "Micromax Bharat 5",
    ],
    "lava": [
        "Lava Agni 3", "Lava Blaze 2", "Lava Blaze Pro", "Lava Z6", "Lava Bold 2",
    ],
    "karbonn": [
        "Karbonn A12", "Karbonn K9", "Karbonn Ultra",
    ],
    "jio": [
        "JioPhone Next", "Jio 2", "Jio 1",
    ],
    "intex": [
        "Intex Aqua", "Intex Cloud",
    ],
    "celkon": [
        "Celkon A119",
    ],
    # --- Pakistan brands ---
    "vgotel": [
        "VGO Tel Onyx 2", "VGO Tel Smart 9 Pro", "VGO Tel Smart 9", "VGO Tel Nox 5",
    ],
    "qmobile": [
        "QMobile A2", "QMobile i7", "QMobile Noir",
    ],
    "xmobile": [
        "XMobile X2", "XMobile T20",
    ],
    "etachi": [
        "E-TACHI B500", "E-TACHI N1",
    ],
    # --- Bangladesh brands ---
    "symphony": [
        "Symphony Z50", "Symphony Z15", "Symphony Max 70",
    ],
    "walton": [
        "Walton Prime", "Walton X4", "Walton Prithvi",
    ],
    # --- Other global / regional brands ---
    "tcl": [
        "TCL 40 SE", "TCL 30 SE", "TCL 20 SE", "TCL 10 SE",
    ],
    "alcatel": [
        "Alcatel 3V 2020", "Alcatel 1S", "Alcatel 1",
    ],
    "wiko": [
        "Wiko View 5", "Wiko Pulp",
    ],
    "cat": [
        "Cat S61", "Cat S75",
    ],
    "blackview": [
        "Blackview BV9300", "Blackview Shark 9",
    ],
    "doogee": [
        "Doogee S110", "Doogee V30",
    ],
    "ulefone": [
        "Ulefone Armor 27", "Ulefone Note 18",
    ],
    "blu": [
        "BLU G91", "BLU G80",
    ],
    "sonim": [
        "Sonim XP10",
    ],
    "positivo": [
        "Positivo Twist",
    ],
    "multilaser": [
        "Multilaser TC",
    ],
    "generalmobile": [
        "General Mobile GM 24", "General Mobile Explore",
    ],
    "casper": [
        "CasperVia A4", "CasperAkvila",
    ],
    "reeder": [
        "Reeder T9",
    ],
    "vestel": [
        "Vestel Vensee",
    ],
}

# iOS device models - Apple iPhone, iPhone 17 to original (no limit needed)
IOS_MODELS = {
    "iphone": [
        # Latest
        "iPhone 17", "iPhone 17 Pro", "iPhone 17 Pro Max", "iPhone Air", "iPhone 17e",
        # 2024-25
        "iPhone 16", "iPhone 16 Plus", "iPhone 16 Pro", "iPhone 16 Pro Max", "iPhone 16e",
        # 2023
        "iPhone 15", "iPhone 15 Plus", "iPhone 15 Pro", "iPhone 15 Pro Max",
        # 2022
        "iPhone 14", "iPhone 14 Plus", "iPhone 14 Pro", "iPhone 14 Pro Max", "iPhone SE (3rd)",
        # 2021
        "iPhone 13", "iPhone 13 mini", "iPhone 13 Pro", "iPhone 13 Pro Max",
        # 2020
        "iPhone 12", "iPhone 12 mini", "iPhone 12 Pro", "iPhone 12 Pro Max", "iPhone SE (2nd)",
        # 2019
        "iPhone 11", "iPhone 11 Pro", "iPhone 11 Pro Max",
        # Older
        "iPhone X", "iPhone XS", "iPhone XS Max", "iPhone XR",
        "iPhone 8", "iPhone 8 Plus", "iPhone 7", "iPhone 7 Plus",
        "iPhone 6s", "iPhone 6s Plus", "iPhone 6", "iPhone 6 Plus", "iPhone SE (1st)",
        "iPhone 5s", "iPhone 5c", "iPhone 5", "iPhone 4s", "iPhone 4",
        "iPhone 3GS", "iPhone 3G", "iPhone",
    ],
}

# --- iOS OS version by model (max supported iOS) - for realistic Safari/Chrome UAs ---
IOS_MODEL_OS = {
    "iPhone 17": "26_1", "iPhone 17 Pro": "26_1", "iPhone 17 Pro Max": "26_1",
    "iPhone Air": "26_1", "iPhone 17e": "26_1",
    "iPhone 16": "18_3", "iPhone 16 Plus": "18_3", "iPhone 16 Pro": "18_3", "iPhone 16 Pro Max": "18_3", "iPhone 16e": "18_3",
    "iPhone 15": "17_6", "iPhone 15 Plus": "17_6", "iPhone 15 Pro": "17_6", "iPhone 15 Pro Max": "17_6",
    "iPhone 14": "16_7", "iPhone 14 Plus": "16_7", "iPhone 14 Pro": "16_7", "iPhone 14 Pro Max": "16_7",
    "iPhone SE (3rd)": "16_7",
    "iPhone 13": "15_8", "iPhone 13 mini": "15_8", "iPhone 13 Pro": "15_8", "iPhone 13 Pro Max": "15_8",
    "iPhone 12": "14_8", "iPhone 12 mini": "14_8", "iPhone 12 Pro": "14_8", "iPhone 12 Pro Max": "14_8",
    "iPhone SE (2nd)": "15_8",
    "iPhone 11": "12_5", "iPhone 11 Pro": "12_5", "iPhone 11 Pro Max": "12_5",
    "iPhone X": "11_4", "iPhone XS": "11_4", "iPhone XS Max": "11_4", "iPhone XR": "11_4",
    "iPhone 8": "10_3", "iPhone 8 Plus": "10_3",
    "iPhone 7": "9_3", "iPhone 7 Plus": "9_3",
    "iPhone 6s": "8_4", "iPhone 6s Plus": "8_4", "iPhone 6": "7_1", "iPhone 6 Plus": "7_1",
    "iPhone SE (1st)": "9_3",
    "iPhone 5s": "7_1", "iPhone 5c": "7_1", "iPhone 5": "6_1",
    "iPhone 4s": "6_1", "iPhone 4": "5_1", "iPhone 3GS": "4_2", "iPhone 3G": "3_1", "iPhone": "2_2",
}

# --- Android version + browser versions by model era ---
ANDROID_NEW_MODELS = {  # 2023+ flagships/mid-rangers -> Android 14/15, new browsers
    "Galaxy S25 Ultra", "Galaxy S25+", "Galaxy S25", "Galaxy S24 Ultra", "Galaxy S24+", "Galaxy S24",
    "Galaxy A56", "Galaxy A55", "Galaxy A35", "Galaxy A25", "Galaxy A16", "Galaxy M55", "Galaxy M35",
    "Galaxy F54", "Galaxy F15", "Galaxy Z Fold 6", "Galaxy Z Flip 6",
    "Xiaomi 15 Ultra", "Xiaomi 15 Pro", "Xiaomi 15",
    "Redmi Note 14 Pro+", "Redmi Note 14 Pro", "Redmi Note 14", "Redmi 14C",
    "POCO F7 Pro", "POCO F7", "POCO X7 Pro", "POCO X7", "POCO M6 Pro", "POCO M6",
    "OnePlus 13", "OnePlus 12", "OnePlus 12R", "Nord 4", "Nord CE 4",
    "Realme GT 7 Pro", "Realme GT 6", "Realme 14 Pro+", "Realme 14 Pro", "Realme Note 60", "Realme C65",
    "Vivo X200 Pro", "Vivo X200", "Vivo V40", "Vivo Y300",
    "Oppo Find X8 Pro", "Oppo Find X8", "Oppo Reno 12 Pro", "Oppo Reno 12",
    "Pixel 9 Pro XL", "Pixel 9 Pro", "Pixel 9", "Pixel 9a", "Pixel 8 Pro", "Pixel 8", "Pixel 8a",
    "Honor Magic 7 Pro", "Honor 200", "Honor 200 Pro", "Honor 100",
    "Tecno Spark 40 Pro 5G", "Tecno Spark 40 Pro", "Tecno Spark 40", "Tecno Camon 40 Premier 5G", "Tecno Camon 40 Pro", "Tecno Pop 9",
    "Infinix Note 40 Pro", "Infinix Note 40", "Infinix GT 20 Pro", "Infinix Hot 50", "Infinix Hot 50i",
    "Motorola Edge 50 Ultra", "Motorola Edge 50 Pro", "Moto G85", "Moto G75",
    "Nothing Phone (3a)", "Nothing Phone (3a) Pro", "Nothing Phone (2a)", "CMF Phone 1",
    "Nokia G42 5G", "Nokia X30", "Nokia C32", "Nokia G21",
    "Sony Xperia 1 VI", "Sony Xperia 5 V", "Sony Xperia 10 VI",
    "Asus ROG Phone 9", "Asus ROG Phone 8 Pro", "Asus Zenfone 11 Ultra", "Asus Zenfone 10",
    "Huawei Pura 70 Ultra", "Huawei Pura 70 Pro", "Huawei Mate 60 Pro",
    "LG Velvet 5G", "HTC U24 Pro", "HTC U23 Pro", "Sharp Aquos R9",
    "Symphony Z50", "Walton Prime", "Micromax IN Note 2", "Lava Blaze 2", "Lava Agni 3",
    "VGO Tel Onyx 2", "VGO Tel Smart 9", "QMobile A2",
}
ANDROID_OLD_MODELS = {  # pre-2021 era -> Android 9-12, old browsers
    "Galaxy S20", "Galaxy S10", "Galaxy S9", "Galaxy A50", "Galaxy A70", "Galaxy M30", "Galaxy J7",
    "Galaxy Note 10", "Galaxy Note 20",
    "Mi 11", "Mi 10", "Mi 9", "Mi A3",
    "Redmi Note 10", "Redmi Note 9", "Redmi 9", "Redmi 10", "Redmi Go",
    "POCO F3", "POCO X3 Pro", "POCO M3",
    "OnePlus 9", "OnePlus 8", "OnePlus 7T", "OnePlus 7 Pro", "OnePlus 6T",
    "Realme GT 2 Pro", "Realme C35", "Realme C33",
    "Vivo Y16", "Vivo Y27", "Vivo S16",
    "Oppo A78", "Oppo A58", "Oppo A38", "Oppo A18",
    "Pixel 7", "Pixel 7a", "Pixel 6 Pro", "Pixel 6", "Pixel 6a", "Pixel 5", "Pixel 4a",
    "Moto G53", "Moto G42", "Moto G stylus 5G", "Moto e13", "Moto e14", "Razr 40",
    "Nokia 8.3", "Nokia 7.2", "Nokia 5.4", "Nokia 4.2", "Nokia 3.4",
    "LG G8 ThinQ", "LG V50", "LG K71",
    "HTC One M9", "Sony Xperia 10 V",
    "Intex Aqua", "Intex Cloud", "Celkon A119", "Karbonn K9", "Micromax Bharat 5",
    "Lava Z6", "QMobile Noir", "QMobile i7", "XMobile X2", "E-TACHI B500",
    "Symphony Z15", "Walton X4", "Positivo Twist", "Multilaser TC",
    "Wiko View 5", "Wiko Pulp", "Cat S61", "Blackview BV9300",
}

# Browser version sets per era (android)
ANDROID_BROWSER_VERSIONS = {
    "new": {
        "chrome": ["131.0.0.0", "130.0.0.0", "129.0.0.0", "128.0.0.0"],
        "edge": ["131.0.0.0", "130.0.0.0", "129.0.0.0"],
        "firefox": ["133.0", "132.0", "131.0"],
        "opera": ["90.0.4430.0", "89.0.4430.0", "88.0.4430.0"],
    },
    "mid": {
        "chrome": ["120.0.0.0", "119.0.0.0", "118.0.0.0", "117.0.0.0"],
        "edge": ["120.0.0.0", "119.0.0.0", "118.0.0.0"],
        "firefox": ["121.0", "120.0", "119.0"],
        "opera": ["76.0.4389.0", "75.0.3951.0", "74.0.3900.0"],
    },
    "old": {
        "chrome": ["95.0.4638.0", "94.0.4606.0", "93.0.4577.0", "92.0.4515.0"],
        "edge": ["95.0.2600.0", "94.0.961.0", "93.0.951.0"],
        "firefox": ["96.0", "95.0", "94.0"],
        "opera": ["48.0.2220.0", "47.0.2195.0", "46.0.2164.0"],
    },
}

# Device profiles
DEVICES = {
    "android": {
        "ua_base": "Mozilla/5.0 (Linux; Android",
        "viewport": {"width": 390, "height": 844},
        "touch": 5,
        "dpr": 2.6,
        "platform": "Linux armv81",
    },
    "ios": {
        "ua_base": "Mozilla/5.0 (iPhone; CPU iPhone OS",
        "viewport": {"width": 390, "height": 844},
        "touch": 5,
        "dpr": 3,
        "platform": "iPhone",
    },
    "desktop": {
        "ua_base": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
        "viewport": {"width": 1366, "height": 768},
        "touch": 0,
        "dpr": 1,
        "platform": "Win32",
    },
}



# Real browser UAs - desktop suffixes (mobile UAs built dynamically per model)
BROWSER_UA = {
    "desktop": {
        "chrome": " AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
        "edge": " AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36 Edg/131.0.0.0",
        "firefox": " Gecko/20100101 Firefox/133.0",
        "opera": " AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36 OPR/117.0.0.0",
    },
}

# iOS browser versions by iOS era (safari Version/, CriOS/)
IOS_BROWSER_VERSIONS = {
    "latest": {"safari": "18.2", "chrome": "CriOS/131.0.6778.73"},   # iOS 18+
    "recent": {"safari": "16.6", "chrome": "CriOS/118.0.5993.119"},  # iOS 15-17
    "older":  {"safari": "14.0", "chrome": "CriOS/101.0.4951.54"},   # iOS 12-14
    "legacy": {"safari": "9.0",  "chrome": "CriOS/89.0.4389.105"},   # iOS <12
}

def _ios_era(model):
    """Classify iPhone model into browser era"""
    ver = IOS_MODEL_OS.get(model, "16_7")
    major = int(ver.split("_")[0])
    if major >= 18:
        return "latest"
    if major >= 15:
        return "recent"
    if major >= 12:
        return "older"
    return "legacy"

def make_ua(device, browser, model=None):
    """Build real UA string - model-aware with era-appropriate versions"""
    if device == "ios" and model:
        os_ver = IOS_MODEL_OS.get(model, "16_7")
        era = _ios_era(model)
        bv = IOS_BROWSER_VERSIONS[era]
        base = f"Mozilla/5.0 (iPhone; CPU iPhone OS {os_ver} like Mac OS X)"
        if browser == "safari":
            return base + f" AppleWebKit/605.1.15 (KHTML, like Gecko) Version/{bv['safari']} Mobile/15E148 Safari/604.1"
        return base + f" AppleWebKit/605.1.15 (KHTML, like Gecko) {bv['chrome']} Mobile/15E148 Safari/604.1"
    if device == "android" and model:
        if model in ANDROID_OLD_MODELS:
            era, android_ver = "old", random.choice(["9", "10", "11"])
        elif model in ANDROID_NEW_MODELS:
            era, android_ver = "new", random.choice(["14", "15"])
        else:
            era, android_ver = "mid", random.choice(["12", "13"])
        versions = ANDROID_BROWSER_VERSIONS[era]
        if browser == "firefox":
            ff_ver = random.choice(versions["firefox"])
            return f"Mozilla/5.0 (Android {android_ver}; Mobile; rv:{ff_ver}) Gecko/{ff_ver} Firefox/{ff_ver}"
        chrome_ver = random.choice(versions["chrome"])
        base = f"Mozilla/5.0 (Linux; Android {android_ver}; {model}) AppleWebKit/537.36 (KHTML, like Gecko)"
        if browser == "edge":
            edge_ver = random.choice(versions["edge"])
            return base + f" Chrome/{chrome_ver} Mobile Safari/537.36 EdgA/{edge_ver}"
        if browser == "opera":
            opr_ver = random.choice(versions["opera"])
            return base + f" Chrome/{chrome_ver} Mobile Safari/537.36 OPR/{opr_ver}"
        return base + f" Chrome/{chrome_ver} Mobile Safari/537.36"
    if device == "desktop":
        base = DEVICES["desktop"]["ua_base"]
        return base + BROWSER_UA["desktop"][browser]
    base = DEVICES[device]["ua_base"]
    if browser == "firefox":
        return "Mozilla/5.0 (Android 14; Mobile; rv:133.0) Gecko/133.0 Firefox/133.0"
    legacy = {
        "android": " AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Mobile Safari/537.36",
        "ios": " AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.2 Mobile/15E148 Safari/604.1",
    }
    return base + legacy.get(device, "")

# Browser per device
BROWSERS = {
    "android": ["chrome", "edge", "firefox", "opera"],
    "ios": ["safari", "chrome"],
    "desktop": ["chrome", "edge", "firefox", "opera"],
}

# Links (sirf YouTube source - masrawytrend.com)
CUTW = [
    "https://www.masrawytrend.com/w4S7?utm_source=youtube&utm_medium=video_description",
    "https://www.masrawytrend.com/eZXx?utm_source=youtube&utm_medium=video_description",
    "https://www.masrawytrend.com/CMq3?utm_source=youtube&utm_medium=video_description",
    "https://www.masrawytrend.com/XpAbSU?utm_source=youtube&utm_medium=video_description",
    "https://www.masrawytrend.com/JRRVaRl?utm_source=youtube&utm_medium=video_description",
]

# Middle East countries -> Arabic language (mandatory)
MIDDLE_EAST = {
    "sa": "ar-SA", "ae": "ar-AE", "eg": "ar-EG", "ma": "ar-MA", "dz": "ar-DZ",
    "tn": "ar-TN", "ly": "ar-LY", "jo": "ar-JO", "lb": "ar-LB", "sy": "ar-SY",
    "iq": "ar-IQ", "ir": "ar-IR", "ye": "ar-YE", "om": "ar-OM", "bh": "ar-BH",
    "kw": "ar-KW", "qa": "ar-QA", "ps": "ar-PS",
}

# Top 50 countries by web traffic -> use own language
TOP_50 = {
    "us", "cn", "in", "jp", "de", "gb", "fr", "br", "ru", "kr",
    "it", "ca", "es", "mx", "id", "tr", "au", "nl", "sa", "pl",
    "tw", "th", "va", "sg", "my", "ph", "vn", "ua", "eg", "co",
    "ir", "ar", "ro", "nl", "ch", "at", "be", "cl", "pe", "ve",
    "ec", "gt", "cu", "do", "hn", "ni", "sv", "cr", "pa", "uy", "py",
}

def resolve_lang(country):
    """Middle East -> Arabic, top 50 -> own language, rest -> English"""
    if country in MIDDLE_EAST:
        return MIDDLE_EAST[country]
    if country in TOP_50:
        return REGIONS.get(country, (DEFAULT_LANG, DEFAULT_TZ))[0]
    return "en-US"

# Captcha patterns
CAPTCHA_SELECTORS = [
    "iframe[src*='captcha']", "iframe[src*='turnstile']",
    ".g-recaptcha", ".h-captcha", "[class*='cf-turnstile']",
]
CAPTCHA_TEXT = ["verify you are human", "attention required", "checking your browser", "are you a human"]

def lang_for(code):
    if code in MIDDLE_EAST:
        return MIDDLE_EAST[code]
    return REGIONS.get(code, (DEFAULT_LANG, DEFAULT_TZ))[0]

def tz_for(code):
    if code in MIDDLE_EAST:
        # MIDDLE_EAST only has language; derive a timezone from the language tag
        tz_map = {
            "ar-SA": "Asia/Riyadh", "ar-AE": "Asia/Dubai", "ar-EG": "Africa/Cairo",
            "ar-MA": "Africa/Casablanca", "ar-DZ": "Africa/Algiers", "ar-TN": "Africa/Tunis",
            "ar-LY": "Africa/Tripoli", "ar-JO": "Asia/Amman", "ar-LB": "Asia/Beirut",
            "ar-SY": "Asia/Damascus", "ar-IQ": "Asia/Baghdad", "ar-IR": "Asia/Tehran",
            "ar-YE": "Asia/Aden", "ar-OM": "Asia/Muscat", "ar-BH": "Asia/Bahrain",
            "ar-KW": "Asia/Kuwait", "ar-QA": "Asia/Qatar", "ar-PS": "Asia/Gaza",
        }
        return tz_map.get(MIDDLE_EAST[code], DEFAULT_TZ)
    return REGIONS.get(code, (DEFAULT_LANG, DEFAULT_TZ))[1]

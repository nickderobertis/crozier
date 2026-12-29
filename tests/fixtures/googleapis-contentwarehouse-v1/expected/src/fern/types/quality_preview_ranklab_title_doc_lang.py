

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class QualityPreviewRanklabTitleDocLang(enum.StrEnum):
    """
    Document language for this title. It is used for model inference and hence flattened into RanklabTitle instead of RanklabDoc.
    """

    ENGLISH = "ENGLISH"
    DANISH = "DANISH"
    DUTCH = "DUTCH"
    FINNISH = "FINNISH"
    FRENCH = "FRENCH"
    GERMAN = "GERMAN"
    HEBREW = "HEBREW"
    ITALIAN = "ITALIAN"
    JAPANESE = "JAPANESE"
    KOREAN = "KOREAN"
    NORWEGIAN = "NORWEGIAN"
    POLISH = "POLISH"
    PORTUGUESE = "PORTUGUESE"
    RUSSIAN = "RUSSIAN"
    SPANISH = "SPANISH"
    SWEDISH = "SWEDISH"
    CHINESE = "CHINESE"
    CZECH = "CZECH"
    GREEK = "GREEK"
    ICELANDIC = "ICELANDIC"
    LATVIAN = "LATVIAN"
    LITHUANIAN = "LITHUANIAN"
    ROMANIAN = "ROMANIAN"
    HUNGARIAN = "HUNGARIAN"
    ESTONIAN = "ESTONIAN"
    TG_UNKNOWN_LANGUAGE = "TG_UNKNOWN_LANGUAGE"
    UNKNOWN_LANGUAGE = "UNKNOWN_LANGUAGE"
    BULGARIAN = "BULGARIAN"
    CROATIAN = "CROATIAN"
    SERBIAN = "SERBIAN"
    IRISH = "IRISH"
    GALICIAN = "GALICIAN"
    TAGALOG = "TAGALOG"
    TURKISH = "TURKISH"
    UKRAINIAN = "UKRAINIAN"
    HINDI = "HINDI"
    MACEDONIAN = "MACEDONIAN"
    BENGALI = "BENGALI"
    INDONESIAN = "INDONESIAN"
    LATIN = "LATIN"
    MALAY = "MALAY"
    MALAYALAM = "MALAYALAM"
    WELSH = "WELSH"
    NEPALI = "NEPALI"
    TELUGU = "TELUGU"
    ALBANIAN = "ALBANIAN"
    TAMIL = "TAMIL"
    BELARUSIAN = "BELARUSIAN"
    JAVANESE = "JAVANESE"
    OCCITAN = "OCCITAN"
    URDU = "URDU"
    BIHARI = "BIHARI"
    GUJARATI = "GUJARATI"
    THAI = "THAI"
    ARABIC = "ARABIC"
    CATALAN = "CATALAN"
    ESPERANTO = "ESPERANTO"
    BASQUE = "BASQUE"
    INTERLINGUA = "INTERLINGUA"
    KANNADA = "KANNADA"
    PUNJABI = "PUNJABI"
    SCOTS_GAELIC = "SCOTS_GAELIC"
    SWAHILI = "SWAHILI"
    SLOVENIAN = "SLOVENIAN"
    MARATHI = "MARATHI"
    MALTESE = "MALTESE"
    VIETNAMESE = "VIETNAMESE"
    FRISIAN = "FRISIAN"
    SLOVAK = "SLOVAK"
    CHINESE_T = "CHINESE_T"
    FAROESE = "FAROESE"
    SUNDANESE = "SUNDANESE"
    UZBEK = "UZBEK"
    AMHARIC = "AMHARIC"
    AZERBAIJANI = "AZERBAIJANI"
    GEORGIAN = "GEORGIAN"
    TIGRINYA = "TIGRINYA"
    PERSIAN = "PERSIAN"
    BOSNIAN = "BOSNIAN"
    SINHALESE = "SINHALESE"
    NORWEGIAN_N = "NORWEGIAN_N"
    PORTUGUESE_P = "PORTUGUESE_P"
    PORTUGUESE_B = "PORTUGUESE_B"
    XHOSA = "XHOSA"
    ZULU = "ZULU"
    GUARANI = "GUARANI"
    SESOTHO = "SESOTHO"
    TURKMEN = "TURKMEN"
    KYRGYZ = "KYRGYZ"
    BRETON = "BRETON"
    TWI = "TWI"
    YIDDISH = "YIDDISH"
    SERBO_CROATIAN = "SERBO_CROATIAN"
    SOMALI = "SOMALI"
    UIGHUR = "UIGHUR"
    KURDISH = "KURDISH"
    MONGOLIAN = "MONGOLIAN"
    ARMENIAN = "ARMENIAN"
    LAOTHIAN = "LAOTHIAN"
    SINDHI = "SINDHI"
    RHAETO_ROMANCE = "RHAETO_ROMANCE"
    AFRIKAANS = "AFRIKAANS"
    LUXEMBOURGISH = "LUXEMBOURGISH"
    BURMESE = "BURMESE"
    KHMER = "KHMER"
    TIBETAN = "TIBETAN"
    DHIVEHI = "DHIVEHI"
    CHEROKEE = "CHEROKEE"
    SYRIAC = "SYRIAC"
    LIMBU = "LIMBU"
    ORIYA = "ORIYA"
    ASSAMESE = "ASSAMESE"
    CORSICAN = "CORSICAN"
    INTERLINGUE = "INTERLINGUE"
    KAZAKH = "KAZAKH"
    LINGALA = "LINGALA"
    MOLDAVIAN = "MOLDAVIAN"
    PASHTO = "PASHTO"
    QUECHUA = "QUECHUA"
    SHONA = "SHONA"
    TAJIK = "TAJIK"
    TATAR = "TATAR"
    TONGA = "TONGA"
    YORUBA = "YORUBA"
    CREOLES_AND_PIDGINS_ENGLISH_BASED = "CREOLES_AND_PIDGINS_ENGLISH_BASED"
    CREOLES_AND_PIDGINS_FRENCH_BASED = "CREOLES_AND_PIDGINS_FRENCH_BASED"
    CREOLES_AND_PIDGINS_PORTUGUESE_BASED = "CREOLES_AND_PIDGINS_PORTUGUESE_BASED"
    CREOLES_AND_PIDGINS_OTHER = "CREOLES_AND_PIDGINS_OTHER"
    MAORI = "MAORI"
    WOLOF = "WOLOF"
    ABKHAZIAN = "ABKHAZIAN"
    AFAR = "AFAR"
    AYMARA = "AYMARA"
    BASHKIR = "BASHKIR"
    BISLAMA = "BISLAMA"
    DZONGKHA = "DZONGKHA"
    FIJIAN = "FIJIAN"
    GREENLANDIC = "GREENLANDIC"
    HAUSA = "HAUSA"
    HAITIAN_CREOLE = "HAITIAN_CREOLE"
    INUPIAK = "INUPIAK"
    INUKTITUT = "INUKTITUT"
    KASHMIRI = "KASHMIRI"
    KINYARWANDA = "KINYARWANDA"
    MALAGASY = "MALAGASY"
    NAURU = "NAURU"
    OROMO = "OROMO"
    RUNDI = "RUNDI"
    SAMOAN = "SAMOAN"
    SANGO = "SANGO"
    SANSKRIT = "SANSKRIT"
    SISWANT = "SISWANT"
    TSONGA = "TSONGA"
    TSWANA = "TSWANA"
    VOLAPUK = "VOLAPUK"
    ZHUANG = "ZHUANG"
    KHASI = "KHASI"
    SCOTS = "SCOTS"
    GANDA = "GANDA"
    MANX = "MANX"
    MONTENEGRIN = "MONTENEGRIN"
    AKAN = "AKAN"
    IGBO = "IGBO"
    MAURITIAN_CREOLE = "MAURITIAN_CREOLE"
    HAWAIIAN = "HAWAIIAN"
    CEBUANO = "CEBUANO"
    EWE = "EWE"
    GA = "GA"
    HMONG = "HMONG"
    KRIO = "KRIO"
    LOZI = "LOZI"
    LUBA_LULUA = "LUBA_LULUA"
    LUO_KENYA_AND_TANZANIA = "LUO_KENYA_AND_TANZANIA"
    NEWARI = "NEWARI"
    NYANJA = "NYANJA"
    OSSETIAN = "OSSETIAN"
    PAMPANGA = "PAMPANGA"
    PEDI = "PEDI"
    RAJASTHANI = "RAJASTHANI"
    SESELWA_CREOLE_FRENCH = "SESELWA_CREOLE_FRENCH"
    TUMBUKA = "TUMBUKA"
    VENDA = "VENDA"
    WARAY_PHILIPPINES = "WARAY_PHILIPPINES"
    NUM_LANGUAGES = "NUM_LANGUAGES"

    def visit(
        self,
        english: typing.Callable[[], T_Result],
        danish: typing.Callable[[], T_Result],
        dutch: typing.Callable[[], T_Result],
        finnish: typing.Callable[[], T_Result],
        french: typing.Callable[[], T_Result],
        german: typing.Callable[[], T_Result],
        hebrew: typing.Callable[[], T_Result],
        italian: typing.Callable[[], T_Result],
        japanese: typing.Callable[[], T_Result],
        korean: typing.Callable[[], T_Result],
        norwegian: typing.Callable[[], T_Result],
        polish: typing.Callable[[], T_Result],
        portuguese: typing.Callable[[], T_Result],
        russian: typing.Callable[[], T_Result],
        spanish: typing.Callable[[], T_Result],
        swedish: typing.Callable[[], T_Result],
        chinese: typing.Callable[[], T_Result],
        czech: typing.Callable[[], T_Result],
        greek: typing.Callable[[], T_Result],
        icelandic: typing.Callable[[], T_Result],
        latvian: typing.Callable[[], T_Result],
        lithuanian: typing.Callable[[], T_Result],
        romanian: typing.Callable[[], T_Result],
        hungarian: typing.Callable[[], T_Result],
        estonian: typing.Callable[[], T_Result],
        tg_unknown_language: typing.Callable[[], T_Result],
        unknown_language: typing.Callable[[], T_Result],
        bulgarian: typing.Callable[[], T_Result],
        croatian: typing.Callable[[], T_Result],
        serbian: typing.Callable[[], T_Result],
        irish: typing.Callable[[], T_Result],
        galician: typing.Callable[[], T_Result],
        tagalog: typing.Callable[[], T_Result],
        turkish: typing.Callable[[], T_Result],
        ukrainian: typing.Callable[[], T_Result],
        hindi: typing.Callable[[], T_Result],
        macedonian: typing.Callable[[], T_Result],
        bengali: typing.Callable[[], T_Result],
        indonesian: typing.Callable[[], T_Result],
        latin: typing.Callable[[], T_Result],
        malay: typing.Callable[[], T_Result],
        malayalam: typing.Callable[[], T_Result],
        welsh: typing.Callable[[], T_Result],
        nepali: typing.Callable[[], T_Result],
        telugu: typing.Callable[[], T_Result],
        albanian: typing.Callable[[], T_Result],
        tamil: typing.Callable[[], T_Result],
        belarusian: typing.Callable[[], T_Result],
        javanese: typing.Callable[[], T_Result],
        occitan: typing.Callable[[], T_Result],
        urdu: typing.Callable[[], T_Result],
        bihari: typing.Callable[[], T_Result],
        gujarati: typing.Callable[[], T_Result],
        thai: typing.Callable[[], T_Result],
        arabic: typing.Callable[[], T_Result],
        catalan: typing.Callable[[], T_Result],
        esperanto: typing.Callable[[], T_Result],
        basque: typing.Callable[[], T_Result],
        interlingua: typing.Callable[[], T_Result],
        kannada: typing.Callable[[], T_Result],
        punjabi: typing.Callable[[], T_Result],
        scots_gaelic: typing.Callable[[], T_Result],
        swahili: typing.Callable[[], T_Result],
        slovenian: typing.Callable[[], T_Result],
        marathi: typing.Callable[[], T_Result],
        maltese: typing.Callable[[], T_Result],
        vietnamese: typing.Callable[[], T_Result],
        frisian: typing.Callable[[], T_Result],
        slovak: typing.Callable[[], T_Result],
        chinese_t: typing.Callable[[], T_Result],
        faroese: typing.Callable[[], T_Result],
        sundanese: typing.Callable[[], T_Result],
        uzbek: typing.Callable[[], T_Result],
        amharic: typing.Callable[[], T_Result],
        azerbaijani: typing.Callable[[], T_Result],
        georgian: typing.Callable[[], T_Result],
        tigrinya: typing.Callable[[], T_Result],
        persian: typing.Callable[[], T_Result],
        bosnian: typing.Callable[[], T_Result],
        sinhalese: typing.Callable[[], T_Result],
        norwegian_n: typing.Callable[[], T_Result],
        portuguese_p: typing.Callable[[], T_Result],
        portuguese_b: typing.Callable[[], T_Result],
        xhosa: typing.Callable[[], T_Result],
        zulu: typing.Callable[[], T_Result],
        guarani: typing.Callable[[], T_Result],
        sesotho: typing.Callable[[], T_Result],
        turkmen: typing.Callable[[], T_Result],
        kyrgyz: typing.Callable[[], T_Result],
        breton: typing.Callable[[], T_Result],
        twi: typing.Callable[[], T_Result],
        yiddish: typing.Callable[[], T_Result],
        serbo_croatian: typing.Callable[[], T_Result],
        somali: typing.Callable[[], T_Result],
        uighur: typing.Callable[[], T_Result],
        kurdish: typing.Callable[[], T_Result],
        mongolian: typing.Callable[[], T_Result],
        armenian: typing.Callable[[], T_Result],
        laothian: typing.Callable[[], T_Result],
        sindhi: typing.Callable[[], T_Result],
        rhaeto_romance: typing.Callable[[], T_Result],
        afrikaans: typing.Callable[[], T_Result],
        luxembourgish: typing.Callable[[], T_Result],
        burmese: typing.Callable[[], T_Result],
        khmer: typing.Callable[[], T_Result],
        tibetan: typing.Callable[[], T_Result],
        dhivehi: typing.Callable[[], T_Result],
        cherokee: typing.Callable[[], T_Result],
        syriac: typing.Callable[[], T_Result],
        limbu: typing.Callable[[], T_Result],
        oriya: typing.Callable[[], T_Result],
        assamese: typing.Callable[[], T_Result],
        corsican: typing.Callable[[], T_Result],
        interlingue: typing.Callable[[], T_Result],
        kazakh: typing.Callable[[], T_Result],
        lingala: typing.Callable[[], T_Result],
        moldavian: typing.Callable[[], T_Result],
        pashto: typing.Callable[[], T_Result],
        quechua: typing.Callable[[], T_Result],
        shona: typing.Callable[[], T_Result],
        tajik: typing.Callable[[], T_Result],
        tatar: typing.Callable[[], T_Result],
        tonga: typing.Callable[[], T_Result],
        yoruba: typing.Callable[[], T_Result],
        creoles_and_pidgins_english_based: typing.Callable[[], T_Result],
        creoles_and_pidgins_french_based: typing.Callable[[], T_Result],
        creoles_and_pidgins_portuguese_based: typing.Callable[[], T_Result],
        creoles_and_pidgins_other: typing.Callable[[], T_Result],
        maori: typing.Callable[[], T_Result],
        wolof: typing.Callable[[], T_Result],
        abkhazian: typing.Callable[[], T_Result],
        afar: typing.Callable[[], T_Result],
        aymara: typing.Callable[[], T_Result],
        bashkir: typing.Callable[[], T_Result],
        bislama: typing.Callable[[], T_Result],
        dzongkha: typing.Callable[[], T_Result],
        fijian: typing.Callable[[], T_Result],
        greenlandic: typing.Callable[[], T_Result],
        hausa: typing.Callable[[], T_Result],
        haitian_creole: typing.Callable[[], T_Result],
        inupiak: typing.Callable[[], T_Result],
        inuktitut: typing.Callable[[], T_Result],
        kashmiri: typing.Callable[[], T_Result],
        kinyarwanda: typing.Callable[[], T_Result],
        malagasy: typing.Callable[[], T_Result],
        nauru: typing.Callable[[], T_Result],
        oromo: typing.Callable[[], T_Result],
        rundi: typing.Callable[[], T_Result],
        samoan: typing.Callable[[], T_Result],
        sango: typing.Callable[[], T_Result],
        sanskrit: typing.Callable[[], T_Result],
        siswant: typing.Callable[[], T_Result],
        tsonga: typing.Callable[[], T_Result],
        tswana: typing.Callable[[], T_Result],
        volapuk: typing.Callable[[], T_Result],
        zhuang: typing.Callable[[], T_Result],
        khasi: typing.Callable[[], T_Result],
        scots: typing.Callable[[], T_Result],
        ganda: typing.Callable[[], T_Result],
        manx: typing.Callable[[], T_Result],
        montenegrin: typing.Callable[[], T_Result],
        akan: typing.Callable[[], T_Result],
        igbo: typing.Callable[[], T_Result],
        mauritian_creole: typing.Callable[[], T_Result],
        hawaiian: typing.Callable[[], T_Result],
        cebuano: typing.Callable[[], T_Result],
        ewe: typing.Callable[[], T_Result],
        ga: typing.Callable[[], T_Result],
        hmong: typing.Callable[[], T_Result],
        krio: typing.Callable[[], T_Result],
        lozi: typing.Callable[[], T_Result],
        luba_lulua: typing.Callable[[], T_Result],
        luo_kenya_and_tanzania: typing.Callable[[], T_Result],
        newari: typing.Callable[[], T_Result],
        nyanja: typing.Callable[[], T_Result],
        ossetian: typing.Callable[[], T_Result],
        pampanga: typing.Callable[[], T_Result],
        pedi: typing.Callable[[], T_Result],
        rajasthani: typing.Callable[[], T_Result],
        seselwa_creole_french: typing.Callable[[], T_Result],
        tumbuka: typing.Callable[[], T_Result],
        venda: typing.Callable[[], T_Result],
        waray_philippines: typing.Callable[[], T_Result],
        num_languages: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is QualityPreviewRanklabTitleDocLang.ENGLISH:
            return english()
        if self is QualityPreviewRanklabTitleDocLang.DANISH:
            return danish()
        if self is QualityPreviewRanklabTitleDocLang.DUTCH:
            return dutch()
        if self is QualityPreviewRanklabTitleDocLang.FINNISH:
            return finnish()
        if self is QualityPreviewRanklabTitleDocLang.FRENCH:
            return french()
        if self is QualityPreviewRanklabTitleDocLang.GERMAN:
            return german()
        if self is QualityPreviewRanklabTitleDocLang.HEBREW:
            return hebrew()
        if self is QualityPreviewRanklabTitleDocLang.ITALIAN:
            return italian()
        if self is QualityPreviewRanklabTitleDocLang.JAPANESE:
            return japanese()
        if self is QualityPreviewRanklabTitleDocLang.KOREAN:
            return korean()
        if self is QualityPreviewRanklabTitleDocLang.NORWEGIAN:
            return norwegian()
        if self is QualityPreviewRanklabTitleDocLang.POLISH:
            return polish()
        if self is QualityPreviewRanklabTitleDocLang.PORTUGUESE:
            return portuguese()
        if self is QualityPreviewRanklabTitleDocLang.RUSSIAN:
            return russian()
        if self is QualityPreviewRanklabTitleDocLang.SPANISH:
            return spanish()
        if self is QualityPreviewRanklabTitleDocLang.SWEDISH:
            return swedish()
        if self is QualityPreviewRanklabTitleDocLang.CHINESE:
            return chinese()
        if self is QualityPreviewRanklabTitleDocLang.CZECH:
            return czech()
        if self is QualityPreviewRanklabTitleDocLang.GREEK:
            return greek()
        if self is QualityPreviewRanklabTitleDocLang.ICELANDIC:
            return icelandic()
        if self is QualityPreviewRanklabTitleDocLang.LATVIAN:
            return latvian()
        if self is QualityPreviewRanklabTitleDocLang.LITHUANIAN:
            return lithuanian()
        if self is QualityPreviewRanklabTitleDocLang.ROMANIAN:
            return romanian()
        if self is QualityPreviewRanklabTitleDocLang.HUNGARIAN:
            return hungarian()
        if self is QualityPreviewRanklabTitleDocLang.ESTONIAN:
            return estonian()
        if self is QualityPreviewRanklabTitleDocLang.TG_UNKNOWN_LANGUAGE:
            return tg_unknown_language()
        if self is QualityPreviewRanklabTitleDocLang.UNKNOWN_LANGUAGE:
            return unknown_language()
        if self is QualityPreviewRanklabTitleDocLang.BULGARIAN:
            return bulgarian()
        if self is QualityPreviewRanklabTitleDocLang.CROATIAN:
            return croatian()
        if self is QualityPreviewRanklabTitleDocLang.SERBIAN:
            return serbian()
        if self is QualityPreviewRanklabTitleDocLang.IRISH:
            return irish()
        if self is QualityPreviewRanklabTitleDocLang.GALICIAN:
            return galician()
        if self is QualityPreviewRanklabTitleDocLang.TAGALOG:
            return tagalog()
        if self is QualityPreviewRanklabTitleDocLang.TURKISH:
            return turkish()
        if self is QualityPreviewRanklabTitleDocLang.UKRAINIAN:
            return ukrainian()
        if self is QualityPreviewRanklabTitleDocLang.HINDI:
            return hindi()
        if self is QualityPreviewRanklabTitleDocLang.MACEDONIAN:
            return macedonian()
        if self is QualityPreviewRanklabTitleDocLang.BENGALI:
            return bengali()
        if self is QualityPreviewRanklabTitleDocLang.INDONESIAN:
            return indonesian()
        if self is QualityPreviewRanklabTitleDocLang.LATIN:
            return latin()
        if self is QualityPreviewRanklabTitleDocLang.MALAY:
            return malay()
        if self is QualityPreviewRanklabTitleDocLang.MALAYALAM:
            return malayalam()
        if self is QualityPreviewRanklabTitleDocLang.WELSH:
            return welsh()
        if self is QualityPreviewRanklabTitleDocLang.NEPALI:
            return nepali()
        if self is QualityPreviewRanklabTitleDocLang.TELUGU:
            return telugu()
        if self is QualityPreviewRanklabTitleDocLang.ALBANIAN:
            return albanian()
        if self is QualityPreviewRanklabTitleDocLang.TAMIL:
            return tamil()
        if self is QualityPreviewRanklabTitleDocLang.BELARUSIAN:
            return belarusian()
        if self is QualityPreviewRanklabTitleDocLang.JAVANESE:
            return javanese()
        if self is QualityPreviewRanklabTitleDocLang.OCCITAN:
            return occitan()
        if self is QualityPreviewRanklabTitleDocLang.URDU:
            return urdu()
        if self is QualityPreviewRanklabTitleDocLang.BIHARI:
            return bihari()
        if self is QualityPreviewRanklabTitleDocLang.GUJARATI:
            return gujarati()
        if self is QualityPreviewRanklabTitleDocLang.THAI:
            return thai()
        if self is QualityPreviewRanklabTitleDocLang.ARABIC:
            return arabic()
        if self is QualityPreviewRanklabTitleDocLang.CATALAN:
            return catalan()
        if self is QualityPreviewRanklabTitleDocLang.ESPERANTO:
            return esperanto()
        if self is QualityPreviewRanklabTitleDocLang.BASQUE:
            return basque()
        if self is QualityPreviewRanklabTitleDocLang.INTERLINGUA:
            return interlingua()
        if self is QualityPreviewRanklabTitleDocLang.KANNADA:
            return kannada()
        if self is QualityPreviewRanklabTitleDocLang.PUNJABI:
            return punjabi()
        if self is QualityPreviewRanklabTitleDocLang.SCOTS_GAELIC:
            return scots_gaelic()
        if self is QualityPreviewRanklabTitleDocLang.SWAHILI:
            return swahili()
        if self is QualityPreviewRanklabTitleDocLang.SLOVENIAN:
            return slovenian()
        if self is QualityPreviewRanklabTitleDocLang.MARATHI:
            return marathi()
        if self is QualityPreviewRanklabTitleDocLang.MALTESE:
            return maltese()
        if self is QualityPreviewRanklabTitleDocLang.VIETNAMESE:
            return vietnamese()
        if self is QualityPreviewRanklabTitleDocLang.FRISIAN:
            return frisian()
        if self is QualityPreviewRanklabTitleDocLang.SLOVAK:
            return slovak()
        if self is QualityPreviewRanklabTitleDocLang.CHINESE_T:
            return chinese_t()
        if self is QualityPreviewRanklabTitleDocLang.FAROESE:
            return faroese()
        if self is QualityPreviewRanklabTitleDocLang.SUNDANESE:
            return sundanese()
        if self is QualityPreviewRanklabTitleDocLang.UZBEK:
            return uzbek()
        if self is QualityPreviewRanklabTitleDocLang.AMHARIC:
            return amharic()
        if self is QualityPreviewRanklabTitleDocLang.AZERBAIJANI:
            return azerbaijani()
        if self is QualityPreviewRanklabTitleDocLang.GEORGIAN:
            return georgian()
        if self is QualityPreviewRanklabTitleDocLang.TIGRINYA:
            return tigrinya()
        if self is QualityPreviewRanklabTitleDocLang.PERSIAN:
            return persian()
        if self is QualityPreviewRanklabTitleDocLang.BOSNIAN:
            return bosnian()
        if self is QualityPreviewRanklabTitleDocLang.SINHALESE:
            return sinhalese()
        if self is QualityPreviewRanklabTitleDocLang.NORWEGIAN_N:
            return norwegian_n()
        if self is QualityPreviewRanklabTitleDocLang.PORTUGUESE_P:
            return portuguese_p()
        if self is QualityPreviewRanklabTitleDocLang.PORTUGUESE_B:
            return portuguese_b()
        if self is QualityPreviewRanklabTitleDocLang.XHOSA:
            return xhosa()
        if self is QualityPreviewRanklabTitleDocLang.ZULU:
            return zulu()
        if self is QualityPreviewRanklabTitleDocLang.GUARANI:
            return guarani()
        if self is QualityPreviewRanklabTitleDocLang.SESOTHO:
            return sesotho()
        if self is QualityPreviewRanklabTitleDocLang.TURKMEN:
            return turkmen()
        if self is QualityPreviewRanklabTitleDocLang.KYRGYZ:
            return kyrgyz()
        if self is QualityPreviewRanklabTitleDocLang.BRETON:
            return breton()
        if self is QualityPreviewRanklabTitleDocLang.TWI:
            return twi()
        if self is QualityPreviewRanklabTitleDocLang.YIDDISH:
            return yiddish()
        if self is QualityPreviewRanklabTitleDocLang.SERBO_CROATIAN:
            return serbo_croatian()
        if self is QualityPreviewRanklabTitleDocLang.SOMALI:
            return somali()
        if self is QualityPreviewRanklabTitleDocLang.UIGHUR:
            return uighur()
        if self is QualityPreviewRanklabTitleDocLang.KURDISH:
            return kurdish()
        if self is QualityPreviewRanklabTitleDocLang.MONGOLIAN:
            return mongolian()
        if self is QualityPreviewRanklabTitleDocLang.ARMENIAN:
            return armenian()
        if self is QualityPreviewRanklabTitleDocLang.LAOTHIAN:
            return laothian()
        if self is QualityPreviewRanklabTitleDocLang.SINDHI:
            return sindhi()
        if self is QualityPreviewRanklabTitleDocLang.RHAETO_ROMANCE:
            return rhaeto_romance()
        if self is QualityPreviewRanklabTitleDocLang.AFRIKAANS:
            return afrikaans()
        if self is QualityPreviewRanklabTitleDocLang.LUXEMBOURGISH:
            return luxembourgish()
        if self is QualityPreviewRanklabTitleDocLang.BURMESE:
            return burmese()
        if self is QualityPreviewRanklabTitleDocLang.KHMER:
            return khmer()
        if self is QualityPreviewRanklabTitleDocLang.TIBETAN:
            return tibetan()
        if self is QualityPreviewRanklabTitleDocLang.DHIVEHI:
            return dhivehi()
        if self is QualityPreviewRanklabTitleDocLang.CHEROKEE:
            return cherokee()
        if self is QualityPreviewRanklabTitleDocLang.SYRIAC:
            return syriac()
        if self is QualityPreviewRanklabTitleDocLang.LIMBU:
            return limbu()
        if self is QualityPreviewRanklabTitleDocLang.ORIYA:
            return oriya()
        if self is QualityPreviewRanklabTitleDocLang.ASSAMESE:
            return assamese()
        if self is QualityPreviewRanklabTitleDocLang.CORSICAN:
            return corsican()
        if self is QualityPreviewRanklabTitleDocLang.INTERLINGUE:
            return interlingue()
        if self is QualityPreviewRanklabTitleDocLang.KAZAKH:
            return kazakh()
        if self is QualityPreviewRanklabTitleDocLang.LINGALA:
            return lingala()
        if self is QualityPreviewRanklabTitleDocLang.MOLDAVIAN:
            return moldavian()
        if self is QualityPreviewRanklabTitleDocLang.PASHTO:
            return pashto()
        if self is QualityPreviewRanklabTitleDocLang.QUECHUA:
            return quechua()
        if self is QualityPreviewRanklabTitleDocLang.SHONA:
            return shona()
        if self is QualityPreviewRanklabTitleDocLang.TAJIK:
            return tajik()
        if self is QualityPreviewRanklabTitleDocLang.TATAR:
            return tatar()
        if self is QualityPreviewRanklabTitleDocLang.TONGA:
            return tonga()
        if self is QualityPreviewRanklabTitleDocLang.YORUBA:
            return yoruba()
        if self is QualityPreviewRanklabTitleDocLang.CREOLES_AND_PIDGINS_ENGLISH_BASED:
            return creoles_and_pidgins_english_based()
        if self is QualityPreviewRanklabTitleDocLang.CREOLES_AND_PIDGINS_FRENCH_BASED:
            return creoles_and_pidgins_french_based()
        if self is QualityPreviewRanklabTitleDocLang.CREOLES_AND_PIDGINS_PORTUGUESE_BASED:
            return creoles_and_pidgins_portuguese_based()
        if self is QualityPreviewRanklabTitleDocLang.CREOLES_AND_PIDGINS_OTHER:
            return creoles_and_pidgins_other()
        if self is QualityPreviewRanklabTitleDocLang.MAORI:
            return maori()
        if self is QualityPreviewRanklabTitleDocLang.WOLOF:
            return wolof()
        if self is QualityPreviewRanklabTitleDocLang.ABKHAZIAN:
            return abkhazian()
        if self is QualityPreviewRanklabTitleDocLang.AFAR:
            return afar()
        if self is QualityPreviewRanklabTitleDocLang.AYMARA:
            return aymara()
        if self is QualityPreviewRanklabTitleDocLang.BASHKIR:
            return bashkir()
        if self is QualityPreviewRanklabTitleDocLang.BISLAMA:
            return bislama()
        if self is QualityPreviewRanklabTitleDocLang.DZONGKHA:
            return dzongkha()
        if self is QualityPreviewRanklabTitleDocLang.FIJIAN:
            return fijian()
        if self is QualityPreviewRanklabTitleDocLang.GREENLANDIC:
            return greenlandic()
        if self is QualityPreviewRanklabTitleDocLang.HAUSA:
            return hausa()
        if self is QualityPreviewRanklabTitleDocLang.HAITIAN_CREOLE:
            return haitian_creole()
        if self is QualityPreviewRanklabTitleDocLang.INUPIAK:
            return inupiak()
        if self is QualityPreviewRanklabTitleDocLang.INUKTITUT:
            return inuktitut()
        if self is QualityPreviewRanklabTitleDocLang.KASHMIRI:
            return kashmiri()
        if self is QualityPreviewRanklabTitleDocLang.KINYARWANDA:
            return kinyarwanda()
        if self is QualityPreviewRanklabTitleDocLang.MALAGASY:
            return malagasy()
        if self is QualityPreviewRanklabTitleDocLang.NAURU:
            return nauru()
        if self is QualityPreviewRanklabTitleDocLang.OROMO:
            return oromo()
        if self is QualityPreviewRanklabTitleDocLang.RUNDI:
            return rundi()
        if self is QualityPreviewRanklabTitleDocLang.SAMOAN:
            return samoan()
        if self is QualityPreviewRanklabTitleDocLang.SANGO:
            return sango()
        if self is QualityPreviewRanklabTitleDocLang.SANSKRIT:
            return sanskrit()
        if self is QualityPreviewRanklabTitleDocLang.SISWANT:
            return siswant()
        if self is QualityPreviewRanklabTitleDocLang.TSONGA:
            return tsonga()
        if self is QualityPreviewRanklabTitleDocLang.TSWANA:
            return tswana()
        if self is QualityPreviewRanklabTitleDocLang.VOLAPUK:
            return volapuk()
        if self is QualityPreviewRanklabTitleDocLang.ZHUANG:
            return zhuang()
        if self is QualityPreviewRanklabTitleDocLang.KHASI:
            return khasi()
        if self is QualityPreviewRanklabTitleDocLang.SCOTS:
            return scots()
        if self is QualityPreviewRanklabTitleDocLang.GANDA:
            return ganda()
        if self is QualityPreviewRanklabTitleDocLang.MANX:
            return manx()
        if self is QualityPreviewRanklabTitleDocLang.MONTENEGRIN:
            return montenegrin()
        if self is QualityPreviewRanklabTitleDocLang.AKAN:
            return akan()
        if self is QualityPreviewRanklabTitleDocLang.IGBO:
            return igbo()
        if self is QualityPreviewRanklabTitleDocLang.MAURITIAN_CREOLE:
            return mauritian_creole()
        if self is QualityPreviewRanklabTitleDocLang.HAWAIIAN:
            return hawaiian()
        if self is QualityPreviewRanklabTitleDocLang.CEBUANO:
            return cebuano()
        if self is QualityPreviewRanklabTitleDocLang.EWE:
            return ewe()
        if self is QualityPreviewRanklabTitleDocLang.GA:
            return ga()
        if self is QualityPreviewRanklabTitleDocLang.HMONG:
            return hmong()
        if self is QualityPreviewRanklabTitleDocLang.KRIO:
            return krio()
        if self is QualityPreviewRanklabTitleDocLang.LOZI:
            return lozi()
        if self is QualityPreviewRanklabTitleDocLang.LUBA_LULUA:
            return luba_lulua()
        if self is QualityPreviewRanklabTitleDocLang.LUO_KENYA_AND_TANZANIA:
            return luo_kenya_and_tanzania()
        if self is QualityPreviewRanklabTitleDocLang.NEWARI:
            return newari()
        if self is QualityPreviewRanklabTitleDocLang.NYANJA:
            return nyanja()
        if self is QualityPreviewRanklabTitleDocLang.OSSETIAN:
            return ossetian()
        if self is QualityPreviewRanklabTitleDocLang.PAMPANGA:
            return pampanga()
        if self is QualityPreviewRanklabTitleDocLang.PEDI:
            return pedi()
        if self is QualityPreviewRanklabTitleDocLang.RAJASTHANI:
            return rajasthani()
        if self is QualityPreviewRanklabTitleDocLang.SESELWA_CREOLE_FRENCH:
            return seselwa_creole_french()
        if self is QualityPreviewRanklabTitleDocLang.TUMBUKA:
            return tumbuka()
        if self is QualityPreviewRanklabTitleDocLang.VENDA:
            return venda()
        if self is QualityPreviewRanklabTitleDocLang.WARAY_PHILIPPINES:
            return waray_philippines()
        if self is QualityPreviewRanklabTitleDocLang.NUM_LANGUAGES:
            return num_languages()



import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage(enum.StrEnum):
    """
    The language being set by the crawler. Defaults to UNKNOWN_LANGUAGE which indicates to not apply an accept-language header on the FetchRequest. When a language is specified, on crawling this language is converted into an accept-language header (e.g. GERMAN -> "Accept-language: de"). Script variations, e.g. ZH-HANS vs. ZH-HANT, are handled as different enum values (e.g. CHINESE vs. CHINESE_T).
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
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.ENGLISH:
            return english()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.DANISH:
            return danish()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.DUTCH:
            return dutch()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.FINNISH:
            return finnish()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.FRENCH:
            return french()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.GERMAN:
            return german()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.HEBREW:
            return hebrew()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.ITALIAN:
            return italian()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.JAPANESE:
            return japanese()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.KOREAN:
            return korean()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.NORWEGIAN:
            return norwegian()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.POLISH:
            return polish()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.PORTUGUESE:
            return portuguese()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.RUSSIAN:
            return russian()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.SPANISH:
            return spanish()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.SWEDISH:
            return swedish()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.CHINESE:
            return chinese()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.CZECH:
            return czech()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.GREEK:
            return greek()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.ICELANDIC:
            return icelandic()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.LATVIAN:
            return latvian()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.LITHUANIAN:
            return lithuanian()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.ROMANIAN:
            return romanian()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.HUNGARIAN:
            return hungarian()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.ESTONIAN:
            return estonian()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.TG_UNKNOWN_LANGUAGE:
            return tg_unknown_language()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.UNKNOWN_LANGUAGE:
            return unknown_language()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.BULGARIAN:
            return bulgarian()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.CROATIAN:
            return croatian()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.SERBIAN:
            return serbian()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.IRISH:
            return irish()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.GALICIAN:
            return galician()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.TAGALOG:
            return tagalog()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.TURKISH:
            return turkish()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.UKRAINIAN:
            return ukrainian()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.HINDI:
            return hindi()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.MACEDONIAN:
            return macedonian()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.BENGALI:
            return bengali()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.INDONESIAN:
            return indonesian()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.LATIN:
            return latin()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.MALAY:
            return malay()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.MALAYALAM:
            return malayalam()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.WELSH:
            return welsh()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.NEPALI:
            return nepali()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.TELUGU:
            return telugu()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.ALBANIAN:
            return albanian()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.TAMIL:
            return tamil()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.BELARUSIAN:
            return belarusian()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.JAVANESE:
            return javanese()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.OCCITAN:
            return occitan()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.URDU:
            return urdu()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.BIHARI:
            return bihari()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.GUJARATI:
            return gujarati()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.THAI:
            return thai()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.ARABIC:
            return arabic()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.CATALAN:
            return catalan()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.ESPERANTO:
            return esperanto()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.BASQUE:
            return basque()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.INTERLINGUA:
            return interlingua()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.KANNADA:
            return kannada()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.PUNJABI:
            return punjabi()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.SCOTS_GAELIC:
            return scots_gaelic()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.SWAHILI:
            return swahili()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.SLOVENIAN:
            return slovenian()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.MARATHI:
            return marathi()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.MALTESE:
            return maltese()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.VIETNAMESE:
            return vietnamese()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.FRISIAN:
            return frisian()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.SLOVAK:
            return slovak()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.CHINESE_T:
            return chinese_t()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.FAROESE:
            return faroese()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.SUNDANESE:
            return sundanese()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.UZBEK:
            return uzbek()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.AMHARIC:
            return amharic()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.AZERBAIJANI:
            return azerbaijani()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.GEORGIAN:
            return georgian()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.TIGRINYA:
            return tigrinya()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.PERSIAN:
            return persian()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.BOSNIAN:
            return bosnian()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.SINHALESE:
            return sinhalese()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.NORWEGIAN_N:
            return norwegian_n()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.PORTUGUESE_P:
            return portuguese_p()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.PORTUGUESE_B:
            return portuguese_b()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.XHOSA:
            return xhosa()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.ZULU:
            return zulu()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.GUARANI:
            return guarani()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.SESOTHO:
            return sesotho()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.TURKMEN:
            return turkmen()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.KYRGYZ:
            return kyrgyz()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.BRETON:
            return breton()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.TWI:
            return twi()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.YIDDISH:
            return yiddish()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.SERBO_CROATIAN:
            return serbo_croatian()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.SOMALI:
            return somali()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.UIGHUR:
            return uighur()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.KURDISH:
            return kurdish()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.MONGOLIAN:
            return mongolian()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.ARMENIAN:
            return armenian()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.LAOTHIAN:
            return laothian()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.SINDHI:
            return sindhi()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.RHAETO_ROMANCE:
            return rhaeto_romance()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.AFRIKAANS:
            return afrikaans()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.LUXEMBOURGISH:
            return luxembourgish()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.BURMESE:
            return burmese()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.KHMER:
            return khmer()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.TIBETAN:
            return tibetan()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.DHIVEHI:
            return dhivehi()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.CHEROKEE:
            return cherokee()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.SYRIAC:
            return syriac()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.LIMBU:
            return limbu()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.ORIYA:
            return oriya()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.ASSAMESE:
            return assamese()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.CORSICAN:
            return corsican()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.INTERLINGUE:
            return interlingue()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.KAZAKH:
            return kazakh()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.LINGALA:
            return lingala()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.MOLDAVIAN:
            return moldavian()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.PASHTO:
            return pashto()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.QUECHUA:
            return quechua()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.SHONA:
            return shona()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.TAJIK:
            return tajik()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.TATAR:
            return tatar()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.TONGA:
            return tonga()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.YORUBA:
            return yoruba()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.CREOLES_AND_PIDGINS_ENGLISH_BASED:
            return creoles_and_pidgins_english_based()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.CREOLES_AND_PIDGINS_FRENCH_BASED:
            return creoles_and_pidgins_french_based()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.CREOLES_AND_PIDGINS_PORTUGUESE_BASED:
            return creoles_and_pidgins_portuguese_based()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.CREOLES_AND_PIDGINS_OTHER:
            return creoles_and_pidgins_other()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.MAORI:
            return maori()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.WOLOF:
            return wolof()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.ABKHAZIAN:
            return abkhazian()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.AFAR:
            return afar()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.AYMARA:
            return aymara()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.BASHKIR:
            return bashkir()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.BISLAMA:
            return bislama()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.DZONGKHA:
            return dzongkha()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.FIJIAN:
            return fijian()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.GREENLANDIC:
            return greenlandic()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.HAUSA:
            return hausa()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.HAITIAN_CREOLE:
            return haitian_creole()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.INUPIAK:
            return inupiak()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.INUKTITUT:
            return inuktitut()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.KASHMIRI:
            return kashmiri()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.KINYARWANDA:
            return kinyarwanda()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.MALAGASY:
            return malagasy()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.NAURU:
            return nauru()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.OROMO:
            return oromo()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.RUNDI:
            return rundi()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.SAMOAN:
            return samoan()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.SANGO:
            return sango()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.SANSKRIT:
            return sanskrit()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.SISWANT:
            return siswant()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.TSONGA:
            return tsonga()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.TSWANA:
            return tswana()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.VOLAPUK:
            return volapuk()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.ZHUANG:
            return zhuang()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.KHASI:
            return khasi()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.SCOTS:
            return scots()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.GANDA:
            return ganda()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.MANX:
            return manx()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.MONTENEGRIN:
            return montenegrin()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.AKAN:
            return akan()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.IGBO:
            return igbo()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.MAURITIAN_CREOLE:
            return mauritian_creole()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.HAWAIIAN:
            return hawaiian()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.CEBUANO:
            return cebuano()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.EWE:
            return ewe()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.GA:
            return ga()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.HMONG:
            return hmong()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.KRIO:
            return krio()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.LOZI:
            return lozi()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.LUBA_LULUA:
            return luba_lulua()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.LUO_KENYA_AND_TANZANIA:
            return luo_kenya_and_tanzania()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.NEWARI:
            return newari()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.NYANJA:
            return nyanja()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.OSSETIAN:
            return ossetian()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.PAMPANGA:
            return pampanga()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.PEDI:
            return pedi()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.RAJASTHANI:
            return rajasthani()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.SESELWA_CREOLE_FRENCH:
            return seselwa_creole_french()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.TUMBUKA:
            return tumbuka()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.VENDA:
            return venda()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.WARAY_PHILIPPINES:
            return waray_philippines()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage.NUM_LANGUAGES:
            return num_languages()



import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage(enum.StrEnum):
    """
    The detected on-page content language of the document.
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
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.ENGLISH:
            return english()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.DANISH:
            return danish()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.DUTCH:
            return dutch()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.FINNISH:
            return finnish()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.FRENCH:
            return french()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.GERMAN:
            return german()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.HEBREW:
            return hebrew()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.ITALIAN:
            return italian()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.JAPANESE:
            return japanese()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.KOREAN:
            return korean()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.NORWEGIAN:
            return norwegian()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.POLISH:
            return polish()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.PORTUGUESE:
            return portuguese()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.RUSSIAN:
            return russian()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.SPANISH:
            return spanish()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.SWEDISH:
            return swedish()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.CHINESE:
            return chinese()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.CZECH:
            return czech()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.GREEK:
            return greek()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.ICELANDIC:
            return icelandic()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.LATVIAN:
            return latvian()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.LITHUANIAN:
            return lithuanian()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.ROMANIAN:
            return romanian()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.HUNGARIAN:
            return hungarian()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.ESTONIAN:
            return estonian()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.TG_UNKNOWN_LANGUAGE:
            return tg_unknown_language()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.UNKNOWN_LANGUAGE:
            return unknown_language()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.BULGARIAN:
            return bulgarian()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.CROATIAN:
            return croatian()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.SERBIAN:
            return serbian()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.IRISH:
            return irish()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.GALICIAN:
            return galician()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.TAGALOG:
            return tagalog()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.TURKISH:
            return turkish()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.UKRAINIAN:
            return ukrainian()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.HINDI:
            return hindi()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.MACEDONIAN:
            return macedonian()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.BENGALI:
            return bengali()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.INDONESIAN:
            return indonesian()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.LATIN:
            return latin()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.MALAY:
            return malay()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.MALAYALAM:
            return malayalam()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.WELSH:
            return welsh()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.NEPALI:
            return nepali()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.TELUGU:
            return telugu()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.ALBANIAN:
            return albanian()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.TAMIL:
            return tamil()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.BELARUSIAN:
            return belarusian()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.JAVANESE:
            return javanese()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.OCCITAN:
            return occitan()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.URDU:
            return urdu()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.BIHARI:
            return bihari()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.GUJARATI:
            return gujarati()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.THAI:
            return thai()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.ARABIC:
            return arabic()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.CATALAN:
            return catalan()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.ESPERANTO:
            return esperanto()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.BASQUE:
            return basque()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.INTERLINGUA:
            return interlingua()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.KANNADA:
            return kannada()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.PUNJABI:
            return punjabi()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.SCOTS_GAELIC:
            return scots_gaelic()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.SWAHILI:
            return swahili()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.SLOVENIAN:
            return slovenian()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.MARATHI:
            return marathi()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.MALTESE:
            return maltese()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.VIETNAMESE:
            return vietnamese()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.FRISIAN:
            return frisian()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.SLOVAK:
            return slovak()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.CHINESE_T:
            return chinese_t()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.FAROESE:
            return faroese()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.SUNDANESE:
            return sundanese()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.UZBEK:
            return uzbek()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.AMHARIC:
            return amharic()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.AZERBAIJANI:
            return azerbaijani()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.GEORGIAN:
            return georgian()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.TIGRINYA:
            return tigrinya()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.PERSIAN:
            return persian()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.BOSNIAN:
            return bosnian()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.SINHALESE:
            return sinhalese()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.NORWEGIAN_N:
            return norwegian_n()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.PORTUGUESE_P:
            return portuguese_p()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.PORTUGUESE_B:
            return portuguese_b()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.XHOSA:
            return xhosa()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.ZULU:
            return zulu()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.GUARANI:
            return guarani()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.SESOTHO:
            return sesotho()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.TURKMEN:
            return turkmen()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.KYRGYZ:
            return kyrgyz()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.BRETON:
            return breton()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.TWI:
            return twi()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.YIDDISH:
            return yiddish()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.SERBO_CROATIAN:
            return serbo_croatian()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.SOMALI:
            return somali()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.UIGHUR:
            return uighur()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.KURDISH:
            return kurdish()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.MONGOLIAN:
            return mongolian()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.ARMENIAN:
            return armenian()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.LAOTHIAN:
            return laothian()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.SINDHI:
            return sindhi()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.RHAETO_ROMANCE:
            return rhaeto_romance()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.AFRIKAANS:
            return afrikaans()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.LUXEMBOURGISH:
            return luxembourgish()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.BURMESE:
            return burmese()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.KHMER:
            return khmer()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.TIBETAN:
            return tibetan()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.DHIVEHI:
            return dhivehi()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.CHEROKEE:
            return cherokee()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.SYRIAC:
            return syriac()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.LIMBU:
            return limbu()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.ORIYA:
            return oriya()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.ASSAMESE:
            return assamese()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.CORSICAN:
            return corsican()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.INTERLINGUE:
            return interlingue()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.KAZAKH:
            return kazakh()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.LINGALA:
            return lingala()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.MOLDAVIAN:
            return moldavian()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.PASHTO:
            return pashto()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.QUECHUA:
            return quechua()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.SHONA:
            return shona()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.TAJIK:
            return tajik()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.TATAR:
            return tatar()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.TONGA:
            return tonga()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.YORUBA:
            return yoruba()
        if (
            self
            is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.CREOLES_AND_PIDGINS_ENGLISH_BASED
        ):
            return creoles_and_pidgins_english_based()
        if (
            self
            is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.CREOLES_AND_PIDGINS_FRENCH_BASED
        ):
            return creoles_and_pidgins_french_based()
        if (
            self
            is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.CREOLES_AND_PIDGINS_PORTUGUESE_BASED
        ):
            return creoles_and_pidgins_portuguese_based()
        if (
            self
            is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.CREOLES_AND_PIDGINS_OTHER
        ):
            return creoles_and_pidgins_other()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.MAORI:
            return maori()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.WOLOF:
            return wolof()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.ABKHAZIAN:
            return abkhazian()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.AFAR:
            return afar()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.AYMARA:
            return aymara()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.BASHKIR:
            return bashkir()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.BISLAMA:
            return bislama()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.DZONGKHA:
            return dzongkha()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.FIJIAN:
            return fijian()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.GREENLANDIC:
            return greenlandic()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.HAUSA:
            return hausa()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.HAITIAN_CREOLE:
            return haitian_creole()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.INUPIAK:
            return inupiak()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.INUKTITUT:
            return inuktitut()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.KASHMIRI:
            return kashmiri()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.KINYARWANDA:
            return kinyarwanda()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.MALAGASY:
            return malagasy()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.NAURU:
            return nauru()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.OROMO:
            return oromo()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.RUNDI:
            return rundi()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.SAMOAN:
            return samoan()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.SANGO:
            return sango()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.SANSKRIT:
            return sanskrit()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.SISWANT:
            return siswant()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.TSONGA:
            return tsonga()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.TSWANA:
            return tswana()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.VOLAPUK:
            return volapuk()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.ZHUANG:
            return zhuang()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.KHASI:
            return khasi()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.SCOTS:
            return scots()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.GANDA:
            return ganda()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.MANX:
            return manx()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.MONTENEGRIN:
            return montenegrin()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.AKAN:
            return akan()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.IGBO:
            return igbo()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.MAURITIAN_CREOLE:
            return mauritian_creole()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.HAWAIIAN:
            return hawaiian()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.CEBUANO:
            return cebuano()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.EWE:
            return ewe()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.GA:
            return ga()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.HMONG:
            return hmong()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.KRIO:
            return krio()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.LOZI:
            return lozi()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.LUBA_LULUA:
            return luba_lulua()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.LUO_KENYA_AND_TANZANIA:
            return luo_kenya_and_tanzania()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.NEWARI:
            return newari()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.NYANJA:
            return nyanja()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.OSSETIAN:
            return ossetian()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.PAMPANGA:
            return pampanga()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.PEDI:
            return pedi()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.RAJASTHANI:
            return rajasthani()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.SESELWA_CREOLE_FRENCH:
            return seselwa_creole_french()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.TUMBUKA:
            return tumbuka()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.VENDA:
            return venda()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.WARAY_PHILIPPINES:
            return waray_philippines()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataContentLanguage.NUM_LANGUAGES:
            return num_languages()

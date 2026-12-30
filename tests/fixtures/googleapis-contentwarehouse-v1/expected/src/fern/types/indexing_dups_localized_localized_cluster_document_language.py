

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class IndexingDupsLocalizedLocalizedClusterDocumentLanguage(enum.StrEnum):
    """
    The language of this document (as detected by on-page language detection, not influenced by external anchor signals or other indirect conclusions).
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
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.ENGLISH:
            return english()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.DANISH:
            return danish()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.DUTCH:
            return dutch()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.FINNISH:
            return finnish()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.FRENCH:
            return french()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.GERMAN:
            return german()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.HEBREW:
            return hebrew()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.ITALIAN:
            return italian()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.JAPANESE:
            return japanese()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.KOREAN:
            return korean()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.NORWEGIAN:
            return norwegian()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.POLISH:
            return polish()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.PORTUGUESE:
            return portuguese()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.RUSSIAN:
            return russian()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.SPANISH:
            return spanish()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.SWEDISH:
            return swedish()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.CHINESE:
            return chinese()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.CZECH:
            return czech()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.GREEK:
            return greek()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.ICELANDIC:
            return icelandic()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.LATVIAN:
            return latvian()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.LITHUANIAN:
            return lithuanian()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.ROMANIAN:
            return romanian()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.HUNGARIAN:
            return hungarian()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.ESTONIAN:
            return estonian()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.TG_UNKNOWN_LANGUAGE:
            return tg_unknown_language()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.UNKNOWN_LANGUAGE:
            return unknown_language()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.BULGARIAN:
            return bulgarian()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.CROATIAN:
            return croatian()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.SERBIAN:
            return serbian()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.IRISH:
            return irish()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.GALICIAN:
            return galician()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.TAGALOG:
            return tagalog()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.TURKISH:
            return turkish()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.UKRAINIAN:
            return ukrainian()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.HINDI:
            return hindi()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.MACEDONIAN:
            return macedonian()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.BENGALI:
            return bengali()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.INDONESIAN:
            return indonesian()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.LATIN:
            return latin()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.MALAY:
            return malay()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.MALAYALAM:
            return malayalam()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.WELSH:
            return welsh()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.NEPALI:
            return nepali()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.TELUGU:
            return telugu()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.ALBANIAN:
            return albanian()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.TAMIL:
            return tamil()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.BELARUSIAN:
            return belarusian()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.JAVANESE:
            return javanese()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.OCCITAN:
            return occitan()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.URDU:
            return urdu()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.BIHARI:
            return bihari()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.GUJARATI:
            return gujarati()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.THAI:
            return thai()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.ARABIC:
            return arabic()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.CATALAN:
            return catalan()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.ESPERANTO:
            return esperanto()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.BASQUE:
            return basque()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.INTERLINGUA:
            return interlingua()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.KANNADA:
            return kannada()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.PUNJABI:
            return punjabi()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.SCOTS_GAELIC:
            return scots_gaelic()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.SWAHILI:
            return swahili()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.SLOVENIAN:
            return slovenian()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.MARATHI:
            return marathi()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.MALTESE:
            return maltese()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.VIETNAMESE:
            return vietnamese()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.FRISIAN:
            return frisian()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.SLOVAK:
            return slovak()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.CHINESE_T:
            return chinese_t()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.FAROESE:
            return faroese()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.SUNDANESE:
            return sundanese()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.UZBEK:
            return uzbek()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.AMHARIC:
            return amharic()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.AZERBAIJANI:
            return azerbaijani()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.GEORGIAN:
            return georgian()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.TIGRINYA:
            return tigrinya()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.PERSIAN:
            return persian()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.BOSNIAN:
            return bosnian()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.SINHALESE:
            return sinhalese()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.NORWEGIAN_N:
            return norwegian_n()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.PORTUGUESE_P:
            return portuguese_p()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.PORTUGUESE_B:
            return portuguese_b()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.XHOSA:
            return xhosa()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.ZULU:
            return zulu()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.GUARANI:
            return guarani()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.SESOTHO:
            return sesotho()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.TURKMEN:
            return turkmen()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.KYRGYZ:
            return kyrgyz()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.BRETON:
            return breton()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.TWI:
            return twi()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.YIDDISH:
            return yiddish()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.SERBO_CROATIAN:
            return serbo_croatian()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.SOMALI:
            return somali()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.UIGHUR:
            return uighur()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.KURDISH:
            return kurdish()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.MONGOLIAN:
            return mongolian()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.ARMENIAN:
            return armenian()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.LAOTHIAN:
            return laothian()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.SINDHI:
            return sindhi()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.RHAETO_ROMANCE:
            return rhaeto_romance()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.AFRIKAANS:
            return afrikaans()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.LUXEMBOURGISH:
            return luxembourgish()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.BURMESE:
            return burmese()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.KHMER:
            return khmer()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.TIBETAN:
            return tibetan()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.DHIVEHI:
            return dhivehi()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.CHEROKEE:
            return cherokee()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.SYRIAC:
            return syriac()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.LIMBU:
            return limbu()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.ORIYA:
            return oriya()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.ASSAMESE:
            return assamese()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.CORSICAN:
            return corsican()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.INTERLINGUE:
            return interlingue()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.KAZAKH:
            return kazakh()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.LINGALA:
            return lingala()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.MOLDAVIAN:
            return moldavian()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.PASHTO:
            return pashto()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.QUECHUA:
            return quechua()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.SHONA:
            return shona()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.TAJIK:
            return tajik()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.TATAR:
            return tatar()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.TONGA:
            return tonga()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.YORUBA:
            return yoruba()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.CREOLES_AND_PIDGINS_ENGLISH_BASED:
            return creoles_and_pidgins_english_based()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.CREOLES_AND_PIDGINS_FRENCH_BASED:
            return creoles_and_pidgins_french_based()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.CREOLES_AND_PIDGINS_PORTUGUESE_BASED:
            return creoles_and_pidgins_portuguese_based()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.CREOLES_AND_PIDGINS_OTHER:
            return creoles_and_pidgins_other()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.MAORI:
            return maori()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.WOLOF:
            return wolof()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.ABKHAZIAN:
            return abkhazian()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.AFAR:
            return afar()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.AYMARA:
            return aymara()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.BASHKIR:
            return bashkir()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.BISLAMA:
            return bislama()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.DZONGKHA:
            return dzongkha()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.FIJIAN:
            return fijian()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.GREENLANDIC:
            return greenlandic()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.HAUSA:
            return hausa()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.HAITIAN_CREOLE:
            return haitian_creole()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.INUPIAK:
            return inupiak()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.INUKTITUT:
            return inuktitut()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.KASHMIRI:
            return kashmiri()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.KINYARWANDA:
            return kinyarwanda()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.MALAGASY:
            return malagasy()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.NAURU:
            return nauru()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.OROMO:
            return oromo()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.RUNDI:
            return rundi()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.SAMOAN:
            return samoan()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.SANGO:
            return sango()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.SANSKRIT:
            return sanskrit()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.SISWANT:
            return siswant()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.TSONGA:
            return tsonga()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.TSWANA:
            return tswana()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.VOLAPUK:
            return volapuk()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.ZHUANG:
            return zhuang()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.KHASI:
            return khasi()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.SCOTS:
            return scots()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.GANDA:
            return ganda()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.MANX:
            return manx()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.MONTENEGRIN:
            return montenegrin()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.AKAN:
            return akan()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.IGBO:
            return igbo()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.MAURITIAN_CREOLE:
            return mauritian_creole()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.HAWAIIAN:
            return hawaiian()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.CEBUANO:
            return cebuano()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.EWE:
            return ewe()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.GA:
            return ga()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.HMONG:
            return hmong()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.KRIO:
            return krio()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.LOZI:
            return lozi()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.LUBA_LULUA:
            return luba_lulua()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.LUO_KENYA_AND_TANZANIA:
            return luo_kenya_and_tanzania()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.NEWARI:
            return newari()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.NYANJA:
            return nyanja()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.OSSETIAN:
            return ossetian()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.PAMPANGA:
            return pampanga()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.PEDI:
            return pedi()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.RAJASTHANI:
            return rajasthani()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.SESELWA_CREOLE_FRENCH:
            return seselwa_creole_french()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.TUMBUKA:
            return tumbuka()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.VENDA:
            return venda()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.WARAY_PHILIPPINES:
            return waray_philippines()
        if self is IndexingDupsLocalizedLocalizedClusterDocumentLanguage.NUM_LANGUAGES:
            return num_languages()

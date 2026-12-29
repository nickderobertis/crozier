

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class QualitySalientTermsDocDataLanguage(enum.StrEnum):
    """
    language is the main language of this SalientTermSet.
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
        if self is QualitySalientTermsDocDataLanguage.ENGLISH:
            return english()
        if self is QualitySalientTermsDocDataLanguage.DANISH:
            return danish()
        if self is QualitySalientTermsDocDataLanguage.DUTCH:
            return dutch()
        if self is QualitySalientTermsDocDataLanguage.FINNISH:
            return finnish()
        if self is QualitySalientTermsDocDataLanguage.FRENCH:
            return french()
        if self is QualitySalientTermsDocDataLanguage.GERMAN:
            return german()
        if self is QualitySalientTermsDocDataLanguage.HEBREW:
            return hebrew()
        if self is QualitySalientTermsDocDataLanguage.ITALIAN:
            return italian()
        if self is QualitySalientTermsDocDataLanguage.JAPANESE:
            return japanese()
        if self is QualitySalientTermsDocDataLanguage.KOREAN:
            return korean()
        if self is QualitySalientTermsDocDataLanguage.NORWEGIAN:
            return norwegian()
        if self is QualitySalientTermsDocDataLanguage.POLISH:
            return polish()
        if self is QualitySalientTermsDocDataLanguage.PORTUGUESE:
            return portuguese()
        if self is QualitySalientTermsDocDataLanguage.RUSSIAN:
            return russian()
        if self is QualitySalientTermsDocDataLanguage.SPANISH:
            return spanish()
        if self is QualitySalientTermsDocDataLanguage.SWEDISH:
            return swedish()
        if self is QualitySalientTermsDocDataLanguage.CHINESE:
            return chinese()
        if self is QualitySalientTermsDocDataLanguage.CZECH:
            return czech()
        if self is QualitySalientTermsDocDataLanguage.GREEK:
            return greek()
        if self is QualitySalientTermsDocDataLanguage.ICELANDIC:
            return icelandic()
        if self is QualitySalientTermsDocDataLanguage.LATVIAN:
            return latvian()
        if self is QualitySalientTermsDocDataLanguage.LITHUANIAN:
            return lithuanian()
        if self is QualitySalientTermsDocDataLanguage.ROMANIAN:
            return romanian()
        if self is QualitySalientTermsDocDataLanguage.HUNGARIAN:
            return hungarian()
        if self is QualitySalientTermsDocDataLanguage.ESTONIAN:
            return estonian()
        if self is QualitySalientTermsDocDataLanguage.TG_UNKNOWN_LANGUAGE:
            return tg_unknown_language()
        if self is QualitySalientTermsDocDataLanguage.UNKNOWN_LANGUAGE:
            return unknown_language()
        if self is QualitySalientTermsDocDataLanguage.BULGARIAN:
            return bulgarian()
        if self is QualitySalientTermsDocDataLanguage.CROATIAN:
            return croatian()
        if self is QualitySalientTermsDocDataLanguage.SERBIAN:
            return serbian()
        if self is QualitySalientTermsDocDataLanguage.IRISH:
            return irish()
        if self is QualitySalientTermsDocDataLanguage.GALICIAN:
            return galician()
        if self is QualitySalientTermsDocDataLanguage.TAGALOG:
            return tagalog()
        if self is QualitySalientTermsDocDataLanguage.TURKISH:
            return turkish()
        if self is QualitySalientTermsDocDataLanguage.UKRAINIAN:
            return ukrainian()
        if self is QualitySalientTermsDocDataLanguage.HINDI:
            return hindi()
        if self is QualitySalientTermsDocDataLanguage.MACEDONIAN:
            return macedonian()
        if self is QualitySalientTermsDocDataLanguage.BENGALI:
            return bengali()
        if self is QualitySalientTermsDocDataLanguage.INDONESIAN:
            return indonesian()
        if self is QualitySalientTermsDocDataLanguage.LATIN:
            return latin()
        if self is QualitySalientTermsDocDataLanguage.MALAY:
            return malay()
        if self is QualitySalientTermsDocDataLanguage.MALAYALAM:
            return malayalam()
        if self is QualitySalientTermsDocDataLanguage.WELSH:
            return welsh()
        if self is QualitySalientTermsDocDataLanguage.NEPALI:
            return nepali()
        if self is QualitySalientTermsDocDataLanguage.TELUGU:
            return telugu()
        if self is QualitySalientTermsDocDataLanguage.ALBANIAN:
            return albanian()
        if self is QualitySalientTermsDocDataLanguage.TAMIL:
            return tamil()
        if self is QualitySalientTermsDocDataLanguage.BELARUSIAN:
            return belarusian()
        if self is QualitySalientTermsDocDataLanguage.JAVANESE:
            return javanese()
        if self is QualitySalientTermsDocDataLanguage.OCCITAN:
            return occitan()
        if self is QualitySalientTermsDocDataLanguage.URDU:
            return urdu()
        if self is QualitySalientTermsDocDataLanguage.BIHARI:
            return bihari()
        if self is QualitySalientTermsDocDataLanguage.GUJARATI:
            return gujarati()
        if self is QualitySalientTermsDocDataLanguage.THAI:
            return thai()
        if self is QualitySalientTermsDocDataLanguage.ARABIC:
            return arabic()
        if self is QualitySalientTermsDocDataLanguage.CATALAN:
            return catalan()
        if self is QualitySalientTermsDocDataLanguage.ESPERANTO:
            return esperanto()
        if self is QualitySalientTermsDocDataLanguage.BASQUE:
            return basque()
        if self is QualitySalientTermsDocDataLanguage.INTERLINGUA:
            return interlingua()
        if self is QualitySalientTermsDocDataLanguage.KANNADA:
            return kannada()
        if self is QualitySalientTermsDocDataLanguage.PUNJABI:
            return punjabi()
        if self is QualitySalientTermsDocDataLanguage.SCOTS_GAELIC:
            return scots_gaelic()
        if self is QualitySalientTermsDocDataLanguage.SWAHILI:
            return swahili()
        if self is QualitySalientTermsDocDataLanguage.SLOVENIAN:
            return slovenian()
        if self is QualitySalientTermsDocDataLanguage.MARATHI:
            return marathi()
        if self is QualitySalientTermsDocDataLanguage.MALTESE:
            return maltese()
        if self is QualitySalientTermsDocDataLanguage.VIETNAMESE:
            return vietnamese()
        if self is QualitySalientTermsDocDataLanguage.FRISIAN:
            return frisian()
        if self is QualitySalientTermsDocDataLanguage.SLOVAK:
            return slovak()
        if self is QualitySalientTermsDocDataLanguage.CHINESE_T:
            return chinese_t()
        if self is QualitySalientTermsDocDataLanguage.FAROESE:
            return faroese()
        if self is QualitySalientTermsDocDataLanguage.SUNDANESE:
            return sundanese()
        if self is QualitySalientTermsDocDataLanguage.UZBEK:
            return uzbek()
        if self is QualitySalientTermsDocDataLanguage.AMHARIC:
            return amharic()
        if self is QualitySalientTermsDocDataLanguage.AZERBAIJANI:
            return azerbaijani()
        if self is QualitySalientTermsDocDataLanguage.GEORGIAN:
            return georgian()
        if self is QualitySalientTermsDocDataLanguage.TIGRINYA:
            return tigrinya()
        if self is QualitySalientTermsDocDataLanguage.PERSIAN:
            return persian()
        if self is QualitySalientTermsDocDataLanguage.BOSNIAN:
            return bosnian()
        if self is QualitySalientTermsDocDataLanguage.SINHALESE:
            return sinhalese()
        if self is QualitySalientTermsDocDataLanguage.NORWEGIAN_N:
            return norwegian_n()
        if self is QualitySalientTermsDocDataLanguage.PORTUGUESE_P:
            return portuguese_p()
        if self is QualitySalientTermsDocDataLanguage.PORTUGUESE_B:
            return portuguese_b()
        if self is QualitySalientTermsDocDataLanguage.XHOSA:
            return xhosa()
        if self is QualitySalientTermsDocDataLanguage.ZULU:
            return zulu()
        if self is QualitySalientTermsDocDataLanguage.GUARANI:
            return guarani()
        if self is QualitySalientTermsDocDataLanguage.SESOTHO:
            return sesotho()
        if self is QualitySalientTermsDocDataLanguage.TURKMEN:
            return turkmen()
        if self is QualitySalientTermsDocDataLanguage.KYRGYZ:
            return kyrgyz()
        if self is QualitySalientTermsDocDataLanguage.BRETON:
            return breton()
        if self is QualitySalientTermsDocDataLanguage.TWI:
            return twi()
        if self is QualitySalientTermsDocDataLanguage.YIDDISH:
            return yiddish()
        if self is QualitySalientTermsDocDataLanguage.SERBO_CROATIAN:
            return serbo_croatian()
        if self is QualitySalientTermsDocDataLanguage.SOMALI:
            return somali()
        if self is QualitySalientTermsDocDataLanguage.UIGHUR:
            return uighur()
        if self is QualitySalientTermsDocDataLanguage.KURDISH:
            return kurdish()
        if self is QualitySalientTermsDocDataLanguage.MONGOLIAN:
            return mongolian()
        if self is QualitySalientTermsDocDataLanguage.ARMENIAN:
            return armenian()
        if self is QualitySalientTermsDocDataLanguage.LAOTHIAN:
            return laothian()
        if self is QualitySalientTermsDocDataLanguage.SINDHI:
            return sindhi()
        if self is QualitySalientTermsDocDataLanguage.RHAETO_ROMANCE:
            return rhaeto_romance()
        if self is QualitySalientTermsDocDataLanguage.AFRIKAANS:
            return afrikaans()
        if self is QualitySalientTermsDocDataLanguage.LUXEMBOURGISH:
            return luxembourgish()
        if self is QualitySalientTermsDocDataLanguage.BURMESE:
            return burmese()
        if self is QualitySalientTermsDocDataLanguage.KHMER:
            return khmer()
        if self is QualitySalientTermsDocDataLanguage.TIBETAN:
            return tibetan()
        if self is QualitySalientTermsDocDataLanguage.DHIVEHI:
            return dhivehi()
        if self is QualitySalientTermsDocDataLanguage.CHEROKEE:
            return cherokee()
        if self is QualitySalientTermsDocDataLanguage.SYRIAC:
            return syriac()
        if self is QualitySalientTermsDocDataLanguage.LIMBU:
            return limbu()
        if self is QualitySalientTermsDocDataLanguage.ORIYA:
            return oriya()
        if self is QualitySalientTermsDocDataLanguage.ASSAMESE:
            return assamese()
        if self is QualitySalientTermsDocDataLanguage.CORSICAN:
            return corsican()
        if self is QualitySalientTermsDocDataLanguage.INTERLINGUE:
            return interlingue()
        if self is QualitySalientTermsDocDataLanguage.KAZAKH:
            return kazakh()
        if self is QualitySalientTermsDocDataLanguage.LINGALA:
            return lingala()
        if self is QualitySalientTermsDocDataLanguage.MOLDAVIAN:
            return moldavian()
        if self is QualitySalientTermsDocDataLanguage.PASHTO:
            return pashto()
        if self is QualitySalientTermsDocDataLanguage.QUECHUA:
            return quechua()
        if self is QualitySalientTermsDocDataLanguage.SHONA:
            return shona()
        if self is QualitySalientTermsDocDataLanguage.TAJIK:
            return tajik()
        if self is QualitySalientTermsDocDataLanguage.TATAR:
            return tatar()
        if self is QualitySalientTermsDocDataLanguage.TONGA:
            return tonga()
        if self is QualitySalientTermsDocDataLanguage.YORUBA:
            return yoruba()
        if self is QualitySalientTermsDocDataLanguage.CREOLES_AND_PIDGINS_ENGLISH_BASED:
            return creoles_and_pidgins_english_based()
        if self is QualitySalientTermsDocDataLanguage.CREOLES_AND_PIDGINS_FRENCH_BASED:
            return creoles_and_pidgins_french_based()
        if self is QualitySalientTermsDocDataLanguage.CREOLES_AND_PIDGINS_PORTUGUESE_BASED:
            return creoles_and_pidgins_portuguese_based()
        if self is QualitySalientTermsDocDataLanguage.CREOLES_AND_PIDGINS_OTHER:
            return creoles_and_pidgins_other()
        if self is QualitySalientTermsDocDataLanguage.MAORI:
            return maori()
        if self is QualitySalientTermsDocDataLanguage.WOLOF:
            return wolof()
        if self is QualitySalientTermsDocDataLanguage.ABKHAZIAN:
            return abkhazian()
        if self is QualitySalientTermsDocDataLanguage.AFAR:
            return afar()
        if self is QualitySalientTermsDocDataLanguage.AYMARA:
            return aymara()
        if self is QualitySalientTermsDocDataLanguage.BASHKIR:
            return bashkir()
        if self is QualitySalientTermsDocDataLanguage.BISLAMA:
            return bislama()
        if self is QualitySalientTermsDocDataLanguage.DZONGKHA:
            return dzongkha()
        if self is QualitySalientTermsDocDataLanguage.FIJIAN:
            return fijian()
        if self is QualitySalientTermsDocDataLanguage.GREENLANDIC:
            return greenlandic()
        if self is QualitySalientTermsDocDataLanguage.HAUSA:
            return hausa()
        if self is QualitySalientTermsDocDataLanguage.HAITIAN_CREOLE:
            return haitian_creole()
        if self is QualitySalientTermsDocDataLanguage.INUPIAK:
            return inupiak()
        if self is QualitySalientTermsDocDataLanguage.INUKTITUT:
            return inuktitut()
        if self is QualitySalientTermsDocDataLanguage.KASHMIRI:
            return kashmiri()
        if self is QualitySalientTermsDocDataLanguage.KINYARWANDA:
            return kinyarwanda()
        if self is QualitySalientTermsDocDataLanguage.MALAGASY:
            return malagasy()
        if self is QualitySalientTermsDocDataLanguage.NAURU:
            return nauru()
        if self is QualitySalientTermsDocDataLanguage.OROMO:
            return oromo()
        if self is QualitySalientTermsDocDataLanguage.RUNDI:
            return rundi()
        if self is QualitySalientTermsDocDataLanguage.SAMOAN:
            return samoan()
        if self is QualitySalientTermsDocDataLanguage.SANGO:
            return sango()
        if self is QualitySalientTermsDocDataLanguage.SANSKRIT:
            return sanskrit()
        if self is QualitySalientTermsDocDataLanguage.SISWANT:
            return siswant()
        if self is QualitySalientTermsDocDataLanguage.TSONGA:
            return tsonga()
        if self is QualitySalientTermsDocDataLanguage.TSWANA:
            return tswana()
        if self is QualitySalientTermsDocDataLanguage.VOLAPUK:
            return volapuk()
        if self is QualitySalientTermsDocDataLanguage.ZHUANG:
            return zhuang()
        if self is QualitySalientTermsDocDataLanguage.KHASI:
            return khasi()
        if self is QualitySalientTermsDocDataLanguage.SCOTS:
            return scots()
        if self is QualitySalientTermsDocDataLanguage.GANDA:
            return ganda()
        if self is QualitySalientTermsDocDataLanguage.MANX:
            return manx()
        if self is QualitySalientTermsDocDataLanguage.MONTENEGRIN:
            return montenegrin()
        if self is QualitySalientTermsDocDataLanguage.AKAN:
            return akan()
        if self is QualitySalientTermsDocDataLanguage.IGBO:
            return igbo()
        if self is QualitySalientTermsDocDataLanguage.MAURITIAN_CREOLE:
            return mauritian_creole()
        if self is QualitySalientTermsDocDataLanguage.HAWAIIAN:
            return hawaiian()
        if self is QualitySalientTermsDocDataLanguage.CEBUANO:
            return cebuano()
        if self is QualitySalientTermsDocDataLanguage.EWE:
            return ewe()
        if self is QualitySalientTermsDocDataLanguage.GA:
            return ga()
        if self is QualitySalientTermsDocDataLanguage.HMONG:
            return hmong()
        if self is QualitySalientTermsDocDataLanguage.KRIO:
            return krio()
        if self is QualitySalientTermsDocDataLanguage.LOZI:
            return lozi()
        if self is QualitySalientTermsDocDataLanguage.LUBA_LULUA:
            return luba_lulua()
        if self is QualitySalientTermsDocDataLanguage.LUO_KENYA_AND_TANZANIA:
            return luo_kenya_and_tanzania()
        if self is QualitySalientTermsDocDataLanguage.NEWARI:
            return newari()
        if self is QualitySalientTermsDocDataLanguage.NYANJA:
            return nyanja()
        if self is QualitySalientTermsDocDataLanguage.OSSETIAN:
            return ossetian()
        if self is QualitySalientTermsDocDataLanguage.PAMPANGA:
            return pampanga()
        if self is QualitySalientTermsDocDataLanguage.PEDI:
            return pedi()
        if self is QualitySalientTermsDocDataLanguage.RAJASTHANI:
            return rajasthani()
        if self is QualitySalientTermsDocDataLanguage.SESELWA_CREOLE_FRENCH:
            return seselwa_creole_french()
        if self is QualitySalientTermsDocDataLanguage.TUMBUKA:
            return tumbuka()
        if self is QualitySalientTermsDocDataLanguage.VENDA:
            return venda()
        if self is QualitySalientTermsDocDataLanguage.WARAY_PHILIPPINES:
            return waray_philippines()
        if self is QualitySalientTermsDocDataLanguage.NUM_LANGUAGES:
            return num_languages()

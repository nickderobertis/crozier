

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class S3AudioLanguageS3AudioLanguageLanguage(enum.StrEnum):
    """
    Audio language of video classified by Automatic Language Identification. It corresponds to the langid_result in S3LangIdSignals.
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
        if self is S3AudioLanguageS3AudioLanguageLanguage.ENGLISH:
            return english()
        if self is S3AudioLanguageS3AudioLanguageLanguage.DANISH:
            return danish()
        if self is S3AudioLanguageS3AudioLanguageLanguage.DUTCH:
            return dutch()
        if self is S3AudioLanguageS3AudioLanguageLanguage.FINNISH:
            return finnish()
        if self is S3AudioLanguageS3AudioLanguageLanguage.FRENCH:
            return french()
        if self is S3AudioLanguageS3AudioLanguageLanguage.GERMAN:
            return german()
        if self is S3AudioLanguageS3AudioLanguageLanguage.HEBREW:
            return hebrew()
        if self is S3AudioLanguageS3AudioLanguageLanguage.ITALIAN:
            return italian()
        if self is S3AudioLanguageS3AudioLanguageLanguage.JAPANESE:
            return japanese()
        if self is S3AudioLanguageS3AudioLanguageLanguage.KOREAN:
            return korean()
        if self is S3AudioLanguageS3AudioLanguageLanguage.NORWEGIAN:
            return norwegian()
        if self is S3AudioLanguageS3AudioLanguageLanguage.POLISH:
            return polish()
        if self is S3AudioLanguageS3AudioLanguageLanguage.PORTUGUESE:
            return portuguese()
        if self is S3AudioLanguageS3AudioLanguageLanguage.RUSSIAN:
            return russian()
        if self is S3AudioLanguageS3AudioLanguageLanguage.SPANISH:
            return spanish()
        if self is S3AudioLanguageS3AudioLanguageLanguage.SWEDISH:
            return swedish()
        if self is S3AudioLanguageS3AudioLanguageLanguage.CHINESE:
            return chinese()
        if self is S3AudioLanguageS3AudioLanguageLanguage.CZECH:
            return czech()
        if self is S3AudioLanguageS3AudioLanguageLanguage.GREEK:
            return greek()
        if self is S3AudioLanguageS3AudioLanguageLanguage.ICELANDIC:
            return icelandic()
        if self is S3AudioLanguageS3AudioLanguageLanguage.LATVIAN:
            return latvian()
        if self is S3AudioLanguageS3AudioLanguageLanguage.LITHUANIAN:
            return lithuanian()
        if self is S3AudioLanguageS3AudioLanguageLanguage.ROMANIAN:
            return romanian()
        if self is S3AudioLanguageS3AudioLanguageLanguage.HUNGARIAN:
            return hungarian()
        if self is S3AudioLanguageS3AudioLanguageLanguage.ESTONIAN:
            return estonian()
        if self is S3AudioLanguageS3AudioLanguageLanguage.TG_UNKNOWN_LANGUAGE:
            return tg_unknown_language()
        if self is S3AudioLanguageS3AudioLanguageLanguage.UNKNOWN_LANGUAGE:
            return unknown_language()
        if self is S3AudioLanguageS3AudioLanguageLanguage.BULGARIAN:
            return bulgarian()
        if self is S3AudioLanguageS3AudioLanguageLanguage.CROATIAN:
            return croatian()
        if self is S3AudioLanguageS3AudioLanguageLanguage.SERBIAN:
            return serbian()
        if self is S3AudioLanguageS3AudioLanguageLanguage.IRISH:
            return irish()
        if self is S3AudioLanguageS3AudioLanguageLanguage.GALICIAN:
            return galician()
        if self is S3AudioLanguageS3AudioLanguageLanguage.TAGALOG:
            return tagalog()
        if self is S3AudioLanguageS3AudioLanguageLanguage.TURKISH:
            return turkish()
        if self is S3AudioLanguageS3AudioLanguageLanguage.UKRAINIAN:
            return ukrainian()
        if self is S3AudioLanguageS3AudioLanguageLanguage.HINDI:
            return hindi()
        if self is S3AudioLanguageS3AudioLanguageLanguage.MACEDONIAN:
            return macedonian()
        if self is S3AudioLanguageS3AudioLanguageLanguage.BENGALI:
            return bengali()
        if self is S3AudioLanguageS3AudioLanguageLanguage.INDONESIAN:
            return indonesian()
        if self is S3AudioLanguageS3AudioLanguageLanguage.LATIN:
            return latin()
        if self is S3AudioLanguageS3AudioLanguageLanguage.MALAY:
            return malay()
        if self is S3AudioLanguageS3AudioLanguageLanguage.MALAYALAM:
            return malayalam()
        if self is S3AudioLanguageS3AudioLanguageLanguage.WELSH:
            return welsh()
        if self is S3AudioLanguageS3AudioLanguageLanguage.NEPALI:
            return nepali()
        if self is S3AudioLanguageS3AudioLanguageLanguage.TELUGU:
            return telugu()
        if self is S3AudioLanguageS3AudioLanguageLanguage.ALBANIAN:
            return albanian()
        if self is S3AudioLanguageS3AudioLanguageLanguage.TAMIL:
            return tamil()
        if self is S3AudioLanguageS3AudioLanguageLanguage.BELARUSIAN:
            return belarusian()
        if self is S3AudioLanguageS3AudioLanguageLanguage.JAVANESE:
            return javanese()
        if self is S3AudioLanguageS3AudioLanguageLanguage.OCCITAN:
            return occitan()
        if self is S3AudioLanguageS3AudioLanguageLanguage.URDU:
            return urdu()
        if self is S3AudioLanguageS3AudioLanguageLanguage.BIHARI:
            return bihari()
        if self is S3AudioLanguageS3AudioLanguageLanguage.GUJARATI:
            return gujarati()
        if self is S3AudioLanguageS3AudioLanguageLanguage.THAI:
            return thai()
        if self is S3AudioLanguageS3AudioLanguageLanguage.ARABIC:
            return arabic()
        if self is S3AudioLanguageS3AudioLanguageLanguage.CATALAN:
            return catalan()
        if self is S3AudioLanguageS3AudioLanguageLanguage.ESPERANTO:
            return esperanto()
        if self is S3AudioLanguageS3AudioLanguageLanguage.BASQUE:
            return basque()
        if self is S3AudioLanguageS3AudioLanguageLanguage.INTERLINGUA:
            return interlingua()
        if self is S3AudioLanguageS3AudioLanguageLanguage.KANNADA:
            return kannada()
        if self is S3AudioLanguageS3AudioLanguageLanguage.PUNJABI:
            return punjabi()
        if self is S3AudioLanguageS3AudioLanguageLanguage.SCOTS_GAELIC:
            return scots_gaelic()
        if self is S3AudioLanguageS3AudioLanguageLanguage.SWAHILI:
            return swahili()
        if self is S3AudioLanguageS3AudioLanguageLanguage.SLOVENIAN:
            return slovenian()
        if self is S3AudioLanguageS3AudioLanguageLanguage.MARATHI:
            return marathi()
        if self is S3AudioLanguageS3AudioLanguageLanguage.MALTESE:
            return maltese()
        if self is S3AudioLanguageS3AudioLanguageLanguage.VIETNAMESE:
            return vietnamese()
        if self is S3AudioLanguageS3AudioLanguageLanguage.FRISIAN:
            return frisian()
        if self is S3AudioLanguageS3AudioLanguageLanguage.SLOVAK:
            return slovak()
        if self is S3AudioLanguageS3AudioLanguageLanguage.CHINESE_T:
            return chinese_t()
        if self is S3AudioLanguageS3AudioLanguageLanguage.FAROESE:
            return faroese()
        if self is S3AudioLanguageS3AudioLanguageLanguage.SUNDANESE:
            return sundanese()
        if self is S3AudioLanguageS3AudioLanguageLanguage.UZBEK:
            return uzbek()
        if self is S3AudioLanguageS3AudioLanguageLanguage.AMHARIC:
            return amharic()
        if self is S3AudioLanguageS3AudioLanguageLanguage.AZERBAIJANI:
            return azerbaijani()
        if self is S3AudioLanguageS3AudioLanguageLanguage.GEORGIAN:
            return georgian()
        if self is S3AudioLanguageS3AudioLanguageLanguage.TIGRINYA:
            return tigrinya()
        if self is S3AudioLanguageS3AudioLanguageLanguage.PERSIAN:
            return persian()
        if self is S3AudioLanguageS3AudioLanguageLanguage.BOSNIAN:
            return bosnian()
        if self is S3AudioLanguageS3AudioLanguageLanguage.SINHALESE:
            return sinhalese()
        if self is S3AudioLanguageS3AudioLanguageLanguage.NORWEGIAN_N:
            return norwegian_n()
        if self is S3AudioLanguageS3AudioLanguageLanguage.PORTUGUESE_P:
            return portuguese_p()
        if self is S3AudioLanguageS3AudioLanguageLanguage.PORTUGUESE_B:
            return portuguese_b()
        if self is S3AudioLanguageS3AudioLanguageLanguage.XHOSA:
            return xhosa()
        if self is S3AudioLanguageS3AudioLanguageLanguage.ZULU:
            return zulu()
        if self is S3AudioLanguageS3AudioLanguageLanguage.GUARANI:
            return guarani()
        if self is S3AudioLanguageS3AudioLanguageLanguage.SESOTHO:
            return sesotho()
        if self is S3AudioLanguageS3AudioLanguageLanguage.TURKMEN:
            return turkmen()
        if self is S3AudioLanguageS3AudioLanguageLanguage.KYRGYZ:
            return kyrgyz()
        if self is S3AudioLanguageS3AudioLanguageLanguage.BRETON:
            return breton()
        if self is S3AudioLanguageS3AudioLanguageLanguage.TWI:
            return twi()
        if self is S3AudioLanguageS3AudioLanguageLanguage.YIDDISH:
            return yiddish()
        if self is S3AudioLanguageS3AudioLanguageLanguage.SERBO_CROATIAN:
            return serbo_croatian()
        if self is S3AudioLanguageS3AudioLanguageLanguage.SOMALI:
            return somali()
        if self is S3AudioLanguageS3AudioLanguageLanguage.UIGHUR:
            return uighur()
        if self is S3AudioLanguageS3AudioLanguageLanguage.KURDISH:
            return kurdish()
        if self is S3AudioLanguageS3AudioLanguageLanguage.MONGOLIAN:
            return mongolian()
        if self is S3AudioLanguageS3AudioLanguageLanguage.ARMENIAN:
            return armenian()
        if self is S3AudioLanguageS3AudioLanguageLanguage.LAOTHIAN:
            return laothian()
        if self is S3AudioLanguageS3AudioLanguageLanguage.SINDHI:
            return sindhi()
        if self is S3AudioLanguageS3AudioLanguageLanguage.RHAETO_ROMANCE:
            return rhaeto_romance()
        if self is S3AudioLanguageS3AudioLanguageLanguage.AFRIKAANS:
            return afrikaans()
        if self is S3AudioLanguageS3AudioLanguageLanguage.LUXEMBOURGISH:
            return luxembourgish()
        if self is S3AudioLanguageS3AudioLanguageLanguage.BURMESE:
            return burmese()
        if self is S3AudioLanguageS3AudioLanguageLanguage.KHMER:
            return khmer()
        if self is S3AudioLanguageS3AudioLanguageLanguage.TIBETAN:
            return tibetan()
        if self is S3AudioLanguageS3AudioLanguageLanguage.DHIVEHI:
            return dhivehi()
        if self is S3AudioLanguageS3AudioLanguageLanguage.CHEROKEE:
            return cherokee()
        if self is S3AudioLanguageS3AudioLanguageLanguage.SYRIAC:
            return syriac()
        if self is S3AudioLanguageS3AudioLanguageLanguage.LIMBU:
            return limbu()
        if self is S3AudioLanguageS3AudioLanguageLanguage.ORIYA:
            return oriya()
        if self is S3AudioLanguageS3AudioLanguageLanguage.ASSAMESE:
            return assamese()
        if self is S3AudioLanguageS3AudioLanguageLanguage.CORSICAN:
            return corsican()
        if self is S3AudioLanguageS3AudioLanguageLanguage.INTERLINGUE:
            return interlingue()
        if self is S3AudioLanguageS3AudioLanguageLanguage.KAZAKH:
            return kazakh()
        if self is S3AudioLanguageS3AudioLanguageLanguage.LINGALA:
            return lingala()
        if self is S3AudioLanguageS3AudioLanguageLanguage.MOLDAVIAN:
            return moldavian()
        if self is S3AudioLanguageS3AudioLanguageLanguage.PASHTO:
            return pashto()
        if self is S3AudioLanguageS3AudioLanguageLanguage.QUECHUA:
            return quechua()
        if self is S3AudioLanguageS3AudioLanguageLanguage.SHONA:
            return shona()
        if self is S3AudioLanguageS3AudioLanguageLanguage.TAJIK:
            return tajik()
        if self is S3AudioLanguageS3AudioLanguageLanguage.TATAR:
            return tatar()
        if self is S3AudioLanguageS3AudioLanguageLanguage.TONGA:
            return tonga()
        if self is S3AudioLanguageS3AudioLanguageLanguage.YORUBA:
            return yoruba()
        if self is S3AudioLanguageS3AudioLanguageLanguage.CREOLES_AND_PIDGINS_ENGLISH_BASED:
            return creoles_and_pidgins_english_based()
        if self is S3AudioLanguageS3AudioLanguageLanguage.CREOLES_AND_PIDGINS_FRENCH_BASED:
            return creoles_and_pidgins_french_based()
        if self is S3AudioLanguageS3AudioLanguageLanguage.CREOLES_AND_PIDGINS_PORTUGUESE_BASED:
            return creoles_and_pidgins_portuguese_based()
        if self is S3AudioLanguageS3AudioLanguageLanguage.CREOLES_AND_PIDGINS_OTHER:
            return creoles_and_pidgins_other()
        if self is S3AudioLanguageS3AudioLanguageLanguage.MAORI:
            return maori()
        if self is S3AudioLanguageS3AudioLanguageLanguage.WOLOF:
            return wolof()
        if self is S3AudioLanguageS3AudioLanguageLanguage.ABKHAZIAN:
            return abkhazian()
        if self is S3AudioLanguageS3AudioLanguageLanguage.AFAR:
            return afar()
        if self is S3AudioLanguageS3AudioLanguageLanguage.AYMARA:
            return aymara()
        if self is S3AudioLanguageS3AudioLanguageLanguage.BASHKIR:
            return bashkir()
        if self is S3AudioLanguageS3AudioLanguageLanguage.BISLAMA:
            return bislama()
        if self is S3AudioLanguageS3AudioLanguageLanguage.DZONGKHA:
            return dzongkha()
        if self is S3AudioLanguageS3AudioLanguageLanguage.FIJIAN:
            return fijian()
        if self is S3AudioLanguageS3AudioLanguageLanguage.GREENLANDIC:
            return greenlandic()
        if self is S3AudioLanguageS3AudioLanguageLanguage.HAUSA:
            return hausa()
        if self is S3AudioLanguageS3AudioLanguageLanguage.HAITIAN_CREOLE:
            return haitian_creole()
        if self is S3AudioLanguageS3AudioLanguageLanguage.INUPIAK:
            return inupiak()
        if self is S3AudioLanguageS3AudioLanguageLanguage.INUKTITUT:
            return inuktitut()
        if self is S3AudioLanguageS3AudioLanguageLanguage.KASHMIRI:
            return kashmiri()
        if self is S3AudioLanguageS3AudioLanguageLanguage.KINYARWANDA:
            return kinyarwanda()
        if self is S3AudioLanguageS3AudioLanguageLanguage.MALAGASY:
            return malagasy()
        if self is S3AudioLanguageS3AudioLanguageLanguage.NAURU:
            return nauru()
        if self is S3AudioLanguageS3AudioLanguageLanguage.OROMO:
            return oromo()
        if self is S3AudioLanguageS3AudioLanguageLanguage.RUNDI:
            return rundi()
        if self is S3AudioLanguageS3AudioLanguageLanguage.SAMOAN:
            return samoan()
        if self is S3AudioLanguageS3AudioLanguageLanguage.SANGO:
            return sango()
        if self is S3AudioLanguageS3AudioLanguageLanguage.SANSKRIT:
            return sanskrit()
        if self is S3AudioLanguageS3AudioLanguageLanguage.SISWANT:
            return siswant()
        if self is S3AudioLanguageS3AudioLanguageLanguage.TSONGA:
            return tsonga()
        if self is S3AudioLanguageS3AudioLanguageLanguage.TSWANA:
            return tswana()
        if self is S3AudioLanguageS3AudioLanguageLanguage.VOLAPUK:
            return volapuk()
        if self is S3AudioLanguageS3AudioLanguageLanguage.ZHUANG:
            return zhuang()
        if self is S3AudioLanguageS3AudioLanguageLanguage.KHASI:
            return khasi()
        if self is S3AudioLanguageS3AudioLanguageLanguage.SCOTS:
            return scots()
        if self is S3AudioLanguageS3AudioLanguageLanguage.GANDA:
            return ganda()
        if self is S3AudioLanguageS3AudioLanguageLanguage.MANX:
            return manx()
        if self is S3AudioLanguageS3AudioLanguageLanguage.MONTENEGRIN:
            return montenegrin()
        if self is S3AudioLanguageS3AudioLanguageLanguage.AKAN:
            return akan()
        if self is S3AudioLanguageS3AudioLanguageLanguage.IGBO:
            return igbo()
        if self is S3AudioLanguageS3AudioLanguageLanguage.MAURITIAN_CREOLE:
            return mauritian_creole()
        if self is S3AudioLanguageS3AudioLanguageLanguage.HAWAIIAN:
            return hawaiian()
        if self is S3AudioLanguageS3AudioLanguageLanguage.CEBUANO:
            return cebuano()
        if self is S3AudioLanguageS3AudioLanguageLanguage.EWE:
            return ewe()
        if self is S3AudioLanguageS3AudioLanguageLanguage.GA:
            return ga()
        if self is S3AudioLanguageS3AudioLanguageLanguage.HMONG:
            return hmong()
        if self is S3AudioLanguageS3AudioLanguageLanguage.KRIO:
            return krio()
        if self is S3AudioLanguageS3AudioLanguageLanguage.LOZI:
            return lozi()
        if self is S3AudioLanguageS3AudioLanguageLanguage.LUBA_LULUA:
            return luba_lulua()
        if self is S3AudioLanguageS3AudioLanguageLanguage.LUO_KENYA_AND_TANZANIA:
            return luo_kenya_and_tanzania()
        if self is S3AudioLanguageS3AudioLanguageLanguage.NEWARI:
            return newari()
        if self is S3AudioLanguageS3AudioLanguageLanguage.NYANJA:
            return nyanja()
        if self is S3AudioLanguageS3AudioLanguageLanguage.OSSETIAN:
            return ossetian()
        if self is S3AudioLanguageS3AudioLanguageLanguage.PAMPANGA:
            return pampanga()
        if self is S3AudioLanguageS3AudioLanguageLanguage.PEDI:
            return pedi()
        if self is S3AudioLanguageS3AudioLanguageLanguage.RAJASTHANI:
            return rajasthani()
        if self is S3AudioLanguageS3AudioLanguageLanguage.SESELWA_CREOLE_FRENCH:
            return seselwa_creole_french()
        if self is S3AudioLanguageS3AudioLanguageLanguage.TUMBUKA:
            return tumbuka()
        if self is S3AudioLanguageS3AudioLanguageLanguage.VENDA:
            return venda()
        if self is S3AudioLanguageS3AudioLanguageLanguage.WARAY_PHILIPPINES:
            return waray_philippines()
        if self is S3AudioLanguageS3AudioLanguageLanguage.NUM_LANGUAGES:
            return num_languages()

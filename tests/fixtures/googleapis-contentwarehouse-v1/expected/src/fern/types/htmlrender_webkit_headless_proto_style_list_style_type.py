

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HtmlrenderWebkitHeadlessProtoStyleListStyleType(enum.StrEnum):
    DEFAULT_DISC = "DEFAULT_DISC"
    CIRCLE = "CIRCLE"
    SQUARE = "SQUARE"
    DECIMAL_LIST_STYLE = "DECIMAL_LIST_STYLE"
    DECIMAL_LEADING_ZERO = "DECIMAL_LEADING_ZERO"
    ARABIC_INDIC = "ARABIC_INDIC"
    BINARY_LIST_STYLE = "BINARY_LIST_STYLE"
    BENGALI = "BENGALI"
    CAMBODIAN = "CAMBODIAN"
    KHMER = "KHMER"
    DEVANAGARI = "DEVANAGARI"
    GUJARATI = "GUJARATI"
    GURMUKHI = "GURMUKHI"
    KANNADA = "KANNADA"
    LOWER_HEXADECIMAL = "LOWER_HEXADECIMAL"
    LAO = "LAO"
    MALAYALAM = "MALAYALAM"
    MONGOLIAN = "MONGOLIAN"
    MYANMAR = "MYANMAR"
    OCTAL = "OCTAL"
    ORIYA = "ORIYA"
    PERSIAN = "PERSIAN"
    URDU = "URDU"
    TELUGU = "TELUGU"
    TIBETAN = "TIBETAN"
    THAI = "THAI"
    UPPER_HEXADECIMAL = "UPPER_HEXADECIMAL"
    LOWER_ROMAN = "LOWER_ROMAN"
    UPPER_ROMAN = "UPPER_ROMAN"
    LOWER_GREEK = "LOWER_GREEK"
    LOWER_ALPHA = "LOWER_ALPHA"
    LOWER_LATIN = "LOWER_LATIN"
    UPPER_ALPHA = "UPPER_ALPHA"
    UPPER_LATIN = "UPPER_LATIN"
    AFAR = "AFAR"
    ETHIOPIC_HALEHAME_AA_ET = "ETHIOPIC_HALEHAME_AA_ET"
    ETHIOPIC_HALEHAME_AA_ER = "ETHIOPIC_HALEHAME_AA_ER"
    AMHARIC = "AMHARIC"
    ETHIOPIC_HALEHAME_AM_ET = "ETHIOPIC_HALEHAME_AM_ET"
    AMHARIC_ABEGEDE = "AMHARIC_ABEGEDE"
    ETHIOPIC_ABEGEDE_AM_ET = "ETHIOPIC_ABEGEDE_AM_ET"
    CJK_EARTHLY_BRANCH = "CJK_EARTHLY_BRANCH"
    CJK_HEAVENLY_STEM = "CJK_HEAVENLY_STEM"
    ETHIOPIC = "ETHIOPIC"
    ETHIOPIC_HALEHAME_GEZ = "ETHIOPIC_HALEHAME_GEZ"
    ETHIOPIC_ABEGEDE = "ETHIOPIC_ABEGEDE"
    ETHIOPIC_ABEGEDE_GEZ = "ETHIOPIC_ABEGEDE_GEZ"
    HANGUL_CONSONANT = "HANGUL_CONSONANT"
    HANGUL = "HANGUL"
    LOWER_NORWEGIAN = "LOWER_NORWEGIAN"
    OROMO = "OROMO"
    ETHIOPIC_HALEHAME_OM_ET = "ETHIOPIC_HALEHAME_OM_ET"
    SIDAMA = "SIDAMA"
    ETHIOPIC_HALEHAME_SID_ET = "ETHIOPIC_HALEHAME_SID_ET"
    SOMALI = "SOMALI"
    ETHIOPIC_HALEHAME_SO_ET = "ETHIOPIC_HALEHAME_SO_ET"
    TIGRE = "TIGRE"
    ETHIOPIC_HALEHAME_TIG = "ETHIOPIC_HALEHAME_TIG"
    TIGRINYA_ER = "TIGRINYA_ER"
    ETHIOPIC_HALEHAME_TI_ER = "ETHIOPIC_HALEHAME_TI_ER"
    TIGRINYA_ER_ABEGEDE = "TIGRINYA_ER_ABEGEDE"
    ETHIOPIC_ABEGEDE_TI_ER = "ETHIOPIC_ABEGEDE_TI_ER"
    TIGRINYA_ET = "TIGRINYA_ET"
    ETHIOPIC_HALEHAME_TI_ET = "ETHIOPIC_HALEHAME_TI_ET"
    TIGRINYA_ET_ABEGEDE = "TIGRINYA_ET_ABEGEDE"
    ETHIOPIC_ABEGEDE_TI_ET = "ETHIOPIC_ABEGEDE_TI_ET"
    UPPER_GREEK = "UPPER_GREEK"
    UPPER_NORWEGIAN = "UPPER_NORWEGIAN"
    ASTERISKS = "ASTERISKS"
    FOOTNOTES = "FOOTNOTES"
    HEBREW = "HEBREW"
    ARMENIAN = "ARMENIAN"
    LOWER_ARMENIAN = "LOWER_ARMENIAN"
    UPPER_ARMENIAN = "UPPER_ARMENIAN"
    GEORGIAN = "GEORGIAN"
    CJK_IDEOGRAPHIC = "CJK_IDEOGRAPHIC"
    HIRAGANA = "HIRAGANA"
    KATAKANA = "KATAKANA"
    HIRAGANA_IROHA = "HIRAGANA_IROHA"
    KATAKANA_IROHA = "KATAKANA_IROHA"
    NONE_LIST_STYLE = "NONE_LIST_STYLE"

    def visit(
        self,
        default_disc: typing.Callable[[], T_Result],
        circle: typing.Callable[[], T_Result],
        square: typing.Callable[[], T_Result],
        decimal_list_style: typing.Callable[[], T_Result],
        decimal_leading_zero: typing.Callable[[], T_Result],
        arabic_indic: typing.Callable[[], T_Result],
        binary_list_style: typing.Callable[[], T_Result],
        bengali: typing.Callable[[], T_Result],
        cambodian: typing.Callable[[], T_Result],
        khmer: typing.Callable[[], T_Result],
        devanagari: typing.Callable[[], T_Result],
        gujarati: typing.Callable[[], T_Result],
        gurmukhi: typing.Callable[[], T_Result],
        kannada: typing.Callable[[], T_Result],
        lower_hexadecimal: typing.Callable[[], T_Result],
        lao: typing.Callable[[], T_Result],
        malayalam: typing.Callable[[], T_Result],
        mongolian: typing.Callable[[], T_Result],
        myanmar: typing.Callable[[], T_Result],
        octal: typing.Callable[[], T_Result],
        oriya: typing.Callable[[], T_Result],
        persian: typing.Callable[[], T_Result],
        urdu: typing.Callable[[], T_Result],
        telugu: typing.Callable[[], T_Result],
        tibetan: typing.Callable[[], T_Result],
        thai: typing.Callable[[], T_Result],
        upper_hexadecimal: typing.Callable[[], T_Result],
        lower_roman: typing.Callable[[], T_Result],
        upper_roman: typing.Callable[[], T_Result],
        lower_greek: typing.Callable[[], T_Result],
        lower_alpha: typing.Callable[[], T_Result],
        lower_latin: typing.Callable[[], T_Result],
        upper_alpha: typing.Callable[[], T_Result],
        upper_latin: typing.Callable[[], T_Result],
        afar: typing.Callable[[], T_Result],
        ethiopic_halehame_aa_et: typing.Callable[[], T_Result],
        ethiopic_halehame_aa_er: typing.Callable[[], T_Result],
        amharic: typing.Callable[[], T_Result],
        ethiopic_halehame_am_et: typing.Callable[[], T_Result],
        amharic_abegede: typing.Callable[[], T_Result],
        ethiopic_abegede_am_et: typing.Callable[[], T_Result],
        cjk_earthly_branch: typing.Callable[[], T_Result],
        cjk_heavenly_stem: typing.Callable[[], T_Result],
        ethiopic: typing.Callable[[], T_Result],
        ethiopic_halehame_gez: typing.Callable[[], T_Result],
        ethiopic_abegede: typing.Callable[[], T_Result],
        ethiopic_abegede_gez: typing.Callable[[], T_Result],
        hangul_consonant: typing.Callable[[], T_Result],
        hangul: typing.Callable[[], T_Result],
        lower_norwegian: typing.Callable[[], T_Result],
        oromo: typing.Callable[[], T_Result],
        ethiopic_halehame_om_et: typing.Callable[[], T_Result],
        sidama: typing.Callable[[], T_Result],
        ethiopic_halehame_sid_et: typing.Callable[[], T_Result],
        somali: typing.Callable[[], T_Result],
        ethiopic_halehame_so_et: typing.Callable[[], T_Result],
        tigre: typing.Callable[[], T_Result],
        ethiopic_halehame_tig: typing.Callable[[], T_Result],
        tigrinya_er: typing.Callable[[], T_Result],
        ethiopic_halehame_ti_er: typing.Callable[[], T_Result],
        tigrinya_er_abegede: typing.Callable[[], T_Result],
        ethiopic_abegede_ti_er: typing.Callable[[], T_Result],
        tigrinya_et: typing.Callable[[], T_Result],
        ethiopic_halehame_ti_et: typing.Callable[[], T_Result],
        tigrinya_et_abegede: typing.Callable[[], T_Result],
        ethiopic_abegede_ti_et: typing.Callable[[], T_Result],
        upper_greek: typing.Callable[[], T_Result],
        upper_norwegian: typing.Callable[[], T_Result],
        asterisks: typing.Callable[[], T_Result],
        footnotes: typing.Callable[[], T_Result],
        hebrew: typing.Callable[[], T_Result],
        armenian: typing.Callable[[], T_Result],
        lower_armenian: typing.Callable[[], T_Result],
        upper_armenian: typing.Callable[[], T_Result],
        georgian: typing.Callable[[], T_Result],
        cjk_ideographic: typing.Callable[[], T_Result],
        hiragana: typing.Callable[[], T_Result],
        katakana: typing.Callable[[], T_Result],
        hiragana_iroha: typing.Callable[[], T_Result],
        katakana_iroha: typing.Callable[[], T_Result],
        none_list_style: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.DEFAULT_DISC:
            return default_disc()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.CIRCLE:
            return circle()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.SQUARE:
            return square()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.DECIMAL_LIST_STYLE:
            return decimal_list_style()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.DECIMAL_LEADING_ZERO:
            return decimal_leading_zero()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.ARABIC_INDIC:
            return arabic_indic()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.BINARY_LIST_STYLE:
            return binary_list_style()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.BENGALI:
            return bengali()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.CAMBODIAN:
            return cambodian()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.KHMER:
            return khmer()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.DEVANAGARI:
            return devanagari()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.GUJARATI:
            return gujarati()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.GURMUKHI:
            return gurmukhi()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.KANNADA:
            return kannada()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.LOWER_HEXADECIMAL:
            return lower_hexadecimal()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.LAO:
            return lao()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.MALAYALAM:
            return malayalam()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.MONGOLIAN:
            return mongolian()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.MYANMAR:
            return myanmar()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.OCTAL:
            return octal()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.ORIYA:
            return oriya()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.PERSIAN:
            return persian()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.URDU:
            return urdu()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.TELUGU:
            return telugu()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.TIBETAN:
            return tibetan()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.THAI:
            return thai()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.UPPER_HEXADECIMAL:
            return upper_hexadecimal()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.LOWER_ROMAN:
            return lower_roman()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.UPPER_ROMAN:
            return upper_roman()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.LOWER_GREEK:
            return lower_greek()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.LOWER_ALPHA:
            return lower_alpha()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.LOWER_LATIN:
            return lower_latin()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.UPPER_ALPHA:
            return upper_alpha()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.UPPER_LATIN:
            return upper_latin()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.AFAR:
            return afar()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.ETHIOPIC_HALEHAME_AA_ET:
            return ethiopic_halehame_aa_et()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.ETHIOPIC_HALEHAME_AA_ER:
            return ethiopic_halehame_aa_er()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.AMHARIC:
            return amharic()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.ETHIOPIC_HALEHAME_AM_ET:
            return ethiopic_halehame_am_et()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.AMHARIC_ABEGEDE:
            return amharic_abegede()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.ETHIOPIC_ABEGEDE_AM_ET:
            return ethiopic_abegede_am_et()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.CJK_EARTHLY_BRANCH:
            return cjk_earthly_branch()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.CJK_HEAVENLY_STEM:
            return cjk_heavenly_stem()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.ETHIOPIC:
            return ethiopic()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.ETHIOPIC_HALEHAME_GEZ:
            return ethiopic_halehame_gez()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.ETHIOPIC_ABEGEDE:
            return ethiopic_abegede()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.ETHIOPIC_ABEGEDE_GEZ:
            return ethiopic_abegede_gez()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.HANGUL_CONSONANT:
            return hangul_consonant()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.HANGUL:
            return hangul()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.LOWER_NORWEGIAN:
            return lower_norwegian()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.OROMO:
            return oromo()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.ETHIOPIC_HALEHAME_OM_ET:
            return ethiopic_halehame_om_et()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.SIDAMA:
            return sidama()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.ETHIOPIC_HALEHAME_SID_ET:
            return ethiopic_halehame_sid_et()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.SOMALI:
            return somali()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.ETHIOPIC_HALEHAME_SO_ET:
            return ethiopic_halehame_so_et()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.TIGRE:
            return tigre()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.ETHIOPIC_HALEHAME_TIG:
            return ethiopic_halehame_tig()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.TIGRINYA_ER:
            return tigrinya_er()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.ETHIOPIC_HALEHAME_TI_ER:
            return ethiopic_halehame_ti_er()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.TIGRINYA_ER_ABEGEDE:
            return tigrinya_er_abegede()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.ETHIOPIC_ABEGEDE_TI_ER:
            return ethiopic_abegede_ti_er()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.TIGRINYA_ET:
            return tigrinya_et()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.ETHIOPIC_HALEHAME_TI_ET:
            return ethiopic_halehame_ti_et()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.TIGRINYA_ET_ABEGEDE:
            return tigrinya_et_abegede()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.ETHIOPIC_ABEGEDE_TI_ET:
            return ethiopic_abegede_ti_et()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.UPPER_GREEK:
            return upper_greek()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.UPPER_NORWEGIAN:
            return upper_norwegian()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.ASTERISKS:
            return asterisks()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.FOOTNOTES:
            return footnotes()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.HEBREW:
            return hebrew()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.ARMENIAN:
            return armenian()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.LOWER_ARMENIAN:
            return lower_armenian()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.UPPER_ARMENIAN:
            return upper_armenian()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.GEORGIAN:
            return georgian()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.CJK_IDEOGRAPHIC:
            return cjk_ideographic()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.HIRAGANA:
            return hiragana()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.KATAKANA:
            return katakana()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.HIRAGANA_IROHA:
            return hiragana_iroha()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.KATAKANA_IROHA:
            return katakana_iroha()
        if self is HtmlrenderWebkitHeadlessProtoStyleListStyleType.NONE_LIST_STYLE:
            return none_list_style()

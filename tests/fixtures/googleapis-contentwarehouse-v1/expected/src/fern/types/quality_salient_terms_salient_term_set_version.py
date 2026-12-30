

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class QualitySalientTermsSalientTermSetVersion(enum.StrEnum):
    """
    version is the Salient Terms version used to create the SalientTermSet. This is specific to web documents salient terms.
    """

    UNKNOWN = "UNKNOWN"
    V1 = "V1"
    V2 = "V2"
    V21 = "V2_1"
    V22 = "V2_2"
    V3 = "V3"
    V31 = "V3_1"
    V32 = "V3_2"
    V4 = "V4"
    V41 = "V4_1"
    V42 = "V4_2"
    V5 = "V5"
    V51 = "V5_1"
    V52 = "V5_2"
    V53 = "V5_3"
    V54 = "V5_4"
    V1BODYONLY = "V1_BODYONLY"
    V2BODYONLY = "V2_BODYONLY"
    RENAME_ME_TO_ADD_NEW_ENUM18 = "RENAME_ME_TO_ADD_NEW_ENUM_18"
    RENAME_ME_TO_ADD_NEW_ENUM19 = "RENAME_ME_TO_ADD_NEW_ENUM_19"
    RENAME_ME_TO_ADD_NEW_ENUM20 = "RENAME_ME_TO_ADD_NEW_ENUM_20"
    RENAME_ME_TO_ADD_NEW_ENUM21 = "RENAME_ME_TO_ADD_NEW_ENUM_21"
    RENAME_ME_TO_ADD_NEW_ENUM22 = "RENAME_ME_TO_ADD_NEW_ENUM_22"
    RENAME_ME_TO_ADD_NEW_ENUM23 = "RENAME_ME_TO_ADD_NEW_ENUM_23"
    RENAME_ME_TO_ADD_NEW_ENUM24 = "RENAME_ME_TO_ADD_NEW_ENUM_24"
    RENAME_ME_TO_ADD_NEW_ENUM25 = "RENAME_ME_TO_ADD_NEW_ENUM_25"
    RENAME_ME_TO_ADD_NEW_ENUM26 = "RENAME_ME_TO_ADD_NEW_ENUM_26"
    RENAME_ME_TO_ADD_NEW_ENUM27 = "RENAME_ME_TO_ADD_NEW_ENUM_27"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        v1: typing.Callable[[], T_Result],
        v2: typing.Callable[[], T_Result],
        v21: typing.Callable[[], T_Result],
        v22: typing.Callable[[], T_Result],
        v3: typing.Callable[[], T_Result],
        v31: typing.Callable[[], T_Result],
        v32: typing.Callable[[], T_Result],
        v4: typing.Callable[[], T_Result],
        v41: typing.Callable[[], T_Result],
        v42: typing.Callable[[], T_Result],
        v5: typing.Callable[[], T_Result],
        v51: typing.Callable[[], T_Result],
        v52: typing.Callable[[], T_Result],
        v53: typing.Callable[[], T_Result],
        v54: typing.Callable[[], T_Result],
        v1bodyonly: typing.Callable[[], T_Result],
        v2bodyonly: typing.Callable[[], T_Result],
        rename_me_to_add_new_enum18: typing.Callable[[], T_Result],
        rename_me_to_add_new_enum19: typing.Callable[[], T_Result],
        rename_me_to_add_new_enum20: typing.Callable[[], T_Result],
        rename_me_to_add_new_enum21: typing.Callable[[], T_Result],
        rename_me_to_add_new_enum22: typing.Callable[[], T_Result],
        rename_me_to_add_new_enum23: typing.Callable[[], T_Result],
        rename_me_to_add_new_enum24: typing.Callable[[], T_Result],
        rename_me_to_add_new_enum25: typing.Callable[[], T_Result],
        rename_me_to_add_new_enum26: typing.Callable[[], T_Result],
        rename_me_to_add_new_enum27: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is QualitySalientTermsSalientTermSetVersion.UNKNOWN:
            return unknown()
        if self is QualitySalientTermsSalientTermSetVersion.V1:
            return v1()
        if self is QualitySalientTermsSalientTermSetVersion.V2:
            return v2()
        if self is QualitySalientTermsSalientTermSetVersion.V21:
            return v21()
        if self is QualitySalientTermsSalientTermSetVersion.V22:
            return v22()
        if self is QualitySalientTermsSalientTermSetVersion.V3:
            return v3()
        if self is QualitySalientTermsSalientTermSetVersion.V31:
            return v31()
        if self is QualitySalientTermsSalientTermSetVersion.V32:
            return v32()
        if self is QualitySalientTermsSalientTermSetVersion.V4:
            return v4()
        if self is QualitySalientTermsSalientTermSetVersion.V41:
            return v41()
        if self is QualitySalientTermsSalientTermSetVersion.V42:
            return v42()
        if self is QualitySalientTermsSalientTermSetVersion.V5:
            return v5()
        if self is QualitySalientTermsSalientTermSetVersion.V51:
            return v51()
        if self is QualitySalientTermsSalientTermSetVersion.V52:
            return v52()
        if self is QualitySalientTermsSalientTermSetVersion.V53:
            return v53()
        if self is QualitySalientTermsSalientTermSetVersion.V54:
            return v54()
        if self is QualitySalientTermsSalientTermSetVersion.V1BODYONLY:
            return v1bodyonly()
        if self is QualitySalientTermsSalientTermSetVersion.V2BODYONLY:
            return v2bodyonly()
        if self is QualitySalientTermsSalientTermSetVersion.RENAME_ME_TO_ADD_NEW_ENUM18:
            return rename_me_to_add_new_enum18()
        if self is QualitySalientTermsSalientTermSetVersion.RENAME_ME_TO_ADD_NEW_ENUM19:
            return rename_me_to_add_new_enum19()
        if self is QualitySalientTermsSalientTermSetVersion.RENAME_ME_TO_ADD_NEW_ENUM20:
            return rename_me_to_add_new_enum20()
        if self is QualitySalientTermsSalientTermSetVersion.RENAME_ME_TO_ADD_NEW_ENUM21:
            return rename_me_to_add_new_enum21()
        if self is QualitySalientTermsSalientTermSetVersion.RENAME_ME_TO_ADD_NEW_ENUM22:
            return rename_me_to_add_new_enum22()
        if self is QualitySalientTermsSalientTermSetVersion.RENAME_ME_TO_ADD_NEW_ENUM23:
            return rename_me_to_add_new_enum23()
        if self is QualitySalientTermsSalientTermSetVersion.RENAME_ME_TO_ADD_NEW_ENUM24:
            return rename_me_to_add_new_enum24()
        if self is QualitySalientTermsSalientTermSetVersion.RENAME_ME_TO_ADD_NEW_ENUM25:
            return rename_me_to_add_new_enum25()
        if self is QualitySalientTermsSalientTermSetVersion.RENAME_ME_TO_ADD_NEW_ENUM26:
            return rename_me_to_add_new_enum26()
        if self is QualitySalientTermsSalientTermSetVersion.RENAME_ME_TO_ADD_NEW_ENUM27:
            return rename_me_to_add_new_enum27()

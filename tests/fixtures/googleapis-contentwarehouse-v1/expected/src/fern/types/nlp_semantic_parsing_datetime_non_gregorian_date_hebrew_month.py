

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingDatetimeNonGregorianDateHebrewMonth(enum.StrEnum):
    UNKNOWN_HEBREW_MONTH = "UNKNOWN_HEBREW_MONTH"
    TISHRI = "TISHRI"
    HESHVAN = "HESHVAN"
    KISLEV = "KISLEV"
    TEVET = "TEVET"
    SHEVAT = "SHEVAT"
    ADAR1 = "ADAR_1"
    ADAR = "ADAR"
    NISAN = "NISAN"
    IYAR = "IYAR"
    SIVAN = "SIVAN"
    TAMUZ = "TAMUZ"
    AV = "AV"
    ELUL = "ELUL"

    def visit(
        self,
        unknown_hebrew_month: typing.Callable[[], T_Result],
        tishri: typing.Callable[[], T_Result],
        heshvan: typing.Callable[[], T_Result],
        kislev: typing.Callable[[], T_Result],
        tevet: typing.Callable[[], T_Result],
        shevat: typing.Callable[[], T_Result],
        adar1: typing.Callable[[], T_Result],
        adar: typing.Callable[[], T_Result],
        nisan: typing.Callable[[], T_Result],
        iyar: typing.Callable[[], T_Result],
        sivan: typing.Callable[[], T_Result],
        tamuz: typing.Callable[[], T_Result],
        av: typing.Callable[[], T_Result],
        elul: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingDatetimeNonGregorianDateHebrewMonth.UNKNOWN_HEBREW_MONTH:
            return unknown_hebrew_month()
        if self is NlpSemanticParsingDatetimeNonGregorianDateHebrewMonth.TISHRI:
            return tishri()
        if self is NlpSemanticParsingDatetimeNonGregorianDateHebrewMonth.HESHVAN:
            return heshvan()
        if self is NlpSemanticParsingDatetimeNonGregorianDateHebrewMonth.KISLEV:
            return kislev()
        if self is NlpSemanticParsingDatetimeNonGregorianDateHebrewMonth.TEVET:
            return tevet()
        if self is NlpSemanticParsingDatetimeNonGregorianDateHebrewMonth.SHEVAT:
            return shevat()
        if self is NlpSemanticParsingDatetimeNonGregorianDateHebrewMonth.ADAR1:
            return adar1()
        if self is NlpSemanticParsingDatetimeNonGregorianDateHebrewMonth.ADAR:
            return adar()
        if self is NlpSemanticParsingDatetimeNonGregorianDateHebrewMonth.NISAN:
            return nisan()
        if self is NlpSemanticParsingDatetimeNonGregorianDateHebrewMonth.IYAR:
            return iyar()
        if self is NlpSemanticParsingDatetimeNonGregorianDateHebrewMonth.SIVAN:
            return sivan()
        if self is NlpSemanticParsingDatetimeNonGregorianDateHebrewMonth.TAMUZ:
            return tamuz()
        if self is NlpSemanticParsingDatetimeNonGregorianDateHebrewMonth.AV:
            return av()
        if self is NlpSemanticParsingDatetimeNonGregorianDateHebrewMonth.ELUL:
            return elul()

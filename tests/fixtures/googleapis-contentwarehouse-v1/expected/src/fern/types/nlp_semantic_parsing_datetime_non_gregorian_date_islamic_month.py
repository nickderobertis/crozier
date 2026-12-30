

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingDatetimeNonGregorianDateIslamicMonth(enum.StrEnum):
    UNKNOWN_ISLAMIC_MONTH = "UNKNOWN_ISLAMIC_MONTH"
    MUHARRAM = "MUHARRAM"
    SAFAR = "SAFAR"
    RABI_AL_AWWAL = "RABI_AL_AWWAL"
    RABI_AL_THANI = "RABI_AL_THANI"
    JUMADA_AL_AWWAL = "JUMADA_AL_AWWAL"
    JUMADA_AL_THANI = "JUMADA_AL_THANI"
    RAJAB = "RAJAB"
    SHABAN = "SHABAN"
    RAMADAN = "RAMADAN"
    SHAWWAL = "SHAWWAL"
    ZUL_QAADAH = "ZUL_QAADAH"
    ZUL_HIJJAH = "ZUL_HIJJAH"

    def visit(
        self,
        unknown_islamic_month: typing.Callable[[], T_Result],
        muharram: typing.Callable[[], T_Result],
        safar: typing.Callable[[], T_Result],
        rabi_al_awwal: typing.Callable[[], T_Result],
        rabi_al_thani: typing.Callable[[], T_Result],
        jumada_al_awwal: typing.Callable[[], T_Result],
        jumada_al_thani: typing.Callable[[], T_Result],
        rajab: typing.Callable[[], T_Result],
        shaban: typing.Callable[[], T_Result],
        ramadan: typing.Callable[[], T_Result],
        shawwal: typing.Callable[[], T_Result],
        zul_qaadah: typing.Callable[[], T_Result],
        zul_hijjah: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingDatetimeNonGregorianDateIslamicMonth.UNKNOWN_ISLAMIC_MONTH:
            return unknown_islamic_month()
        if self is NlpSemanticParsingDatetimeNonGregorianDateIslamicMonth.MUHARRAM:
            return muharram()
        if self is NlpSemanticParsingDatetimeNonGregorianDateIslamicMonth.SAFAR:
            return safar()
        if self is NlpSemanticParsingDatetimeNonGregorianDateIslamicMonth.RABI_AL_AWWAL:
            return rabi_al_awwal()
        if self is NlpSemanticParsingDatetimeNonGregorianDateIslamicMonth.RABI_AL_THANI:
            return rabi_al_thani()
        if self is NlpSemanticParsingDatetimeNonGregorianDateIslamicMonth.JUMADA_AL_AWWAL:
            return jumada_al_awwal()
        if self is NlpSemanticParsingDatetimeNonGregorianDateIslamicMonth.JUMADA_AL_THANI:
            return jumada_al_thani()
        if self is NlpSemanticParsingDatetimeNonGregorianDateIslamicMonth.RAJAB:
            return rajab()
        if self is NlpSemanticParsingDatetimeNonGregorianDateIslamicMonth.SHABAN:
            return shaban()
        if self is NlpSemanticParsingDatetimeNonGregorianDateIslamicMonth.RAMADAN:
            return ramadan()
        if self is NlpSemanticParsingDatetimeNonGregorianDateIslamicMonth.SHAWWAL:
            return shawwal()
        if self is NlpSemanticParsingDatetimeNonGregorianDateIslamicMonth.ZUL_QAADAH:
            return zul_qaadah()
        if self is NlpSemanticParsingDatetimeNonGregorianDateIslamicMonth.ZUL_HIJJAH:
            return zul_hijjah()

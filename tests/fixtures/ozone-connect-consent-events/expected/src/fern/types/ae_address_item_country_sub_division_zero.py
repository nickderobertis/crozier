

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeAddressItemCountrySubDivisionZero(enum.StrEnum):
    ABU_DHABI = "AbuDhabi"
    AJMAN = "Ajman"
    DUBAI = "Dubai"
    FUJAIRAH = "Fujairah"
    RAS_AL_KHAIMAH = "RasAlKhaimah"
    SHARJAH = "Sharjah"
    UMM_AL_QUWAIN = "UmmAlQuwain"

    def visit(
        self,
        abu_dhabi: typing.Callable[[], T_Result],
        ajman: typing.Callable[[], T_Result],
        dubai: typing.Callable[[], T_Result],
        fujairah: typing.Callable[[], T_Result],
        ras_al_khaimah: typing.Callable[[], T_Result],
        sharjah: typing.Callable[[], T_Result],
        umm_al_quwain: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AeAddressItemCountrySubDivisionZero.ABU_DHABI:
            return abu_dhabi()
        if self is AeAddressItemCountrySubDivisionZero.AJMAN:
            return ajman()
        if self is AeAddressItemCountrySubDivisionZero.DUBAI:
            return dubai()
        if self is AeAddressItemCountrySubDivisionZero.FUJAIRAH:
            return fujairah()
        if self is AeAddressItemCountrySubDivisionZero.RAS_AL_KHAIMAH:
            return ras_al_khaimah()
        if self is AeAddressItemCountrySubDivisionZero.SHARJAH:
            return sharjah()
        if self is AeAddressItemCountrySubDivisionZero.UMM_AL_QUWAIN:
            return umm_al_quwain()

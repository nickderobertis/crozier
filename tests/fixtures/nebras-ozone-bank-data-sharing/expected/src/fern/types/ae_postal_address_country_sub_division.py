

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AePostalAddressCountrySubDivision(enum.StrEnum):
    """
    Country subdivision, such as state or province. This is the Emirate where the address is registered.
    """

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
        if self is AePostalAddressCountrySubDivision.ABU_DHABI:
            return abu_dhabi()
        if self is AePostalAddressCountrySubDivision.AJMAN:
            return ajman()
        if self is AePostalAddressCountrySubDivision.DUBAI:
            return dubai()
        if self is AePostalAddressCountrySubDivision.FUJAIRAH:
            return fujairah()
        if self is AePostalAddressCountrySubDivision.RAS_AL_KHAIMAH:
            return ras_al_khaimah()
        if self is AePostalAddressCountrySubDivision.SHARJAH:
            return sharjah()
        if self is AePostalAddressCountrySubDivision.UMM_AL_QUWAIN:
            return umm_al_quwain()

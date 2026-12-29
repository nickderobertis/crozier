

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TrustedAuthoritiesQueryType(enum.StrEnum):
    """
    Type of trusted authority mechanism
    """

    AKI = "aki"
    ETSI_TL = "etsi_tl"
    OPENID_FEDERATION = "openid_federation"

    def visit(
        self,
        aki: typing.Callable[[], T_Result],
        etsi_tl: typing.Callable[[], T_Result],
        openid_federation: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TrustedAuthoritiesQueryType.AKI:
            return aki()
        if self is TrustedAuthoritiesQueryType.ETSI_TL:
            return etsi_tl()
        if self is TrustedAuthoritiesQueryType.OPENID_FEDERATION:
            return openid_federation()

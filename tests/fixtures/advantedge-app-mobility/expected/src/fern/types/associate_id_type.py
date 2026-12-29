

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssociateIdType(enum.StrEnum):
    """
    Numeric value (0-255) corresponding to specified type of identifier
    """

    UE_I_PV4ADDRESS = "UE_IPv4_ADDRESS"
    UE_IPV6ADDRESS = "UE_IPV6_ADDRESS"
    NATED_IP_ADDRESS = "NATED_IP_ADDRESS"
    GTP_TEID = "GTP_TEID"

    def visit(
        self,
        ue_i_pv4address: typing.Callable[[], T_Result],
        ue_ipv6address: typing.Callable[[], T_Result],
        nated_ip_address: typing.Callable[[], T_Result],
        gtp_teid: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssociateIdType.UE_I_PV4ADDRESS:
            return ue_i_pv4address()
        if self is AssociateIdType.UE_IPV6ADDRESS:
            return ue_ipv6address()
        if self is AssociateIdType.NATED_IP_ADDRESS:
            return nated_ip_address()
        if self is AssociateIdType.GTP_TEID:
            return gtp_teid()

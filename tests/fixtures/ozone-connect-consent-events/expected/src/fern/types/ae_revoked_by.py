

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeRevokedBy(enum.StrEnum):
    """
    Denotes the Identifier of the revocation.

    | Identifier| Description|
    |-----------|------------|
    | LFI | Revoked by LFI without User initiation|
    | TPP | Revoked by TPP without User initiation|
    | LFI.InitiatedByUser | Initiated by User via the LFI|
    | TPP.InitiatedByUser | Initiated by User via the TPP|
    """

    LFI = "LFI"
    TPP = "TPP"
    LFI_INITIATED_BY_USER = "LFI.InitiatedByUser"
    TPP_INITIATED_BY_USER = "TPP.InitiatedByUser"

    def visit(
        self,
        lfi: typing.Callable[[], T_Result],
        tpp: typing.Callable[[], T_Result],
        lfi_initiated_by_user: typing.Callable[[], T_Result],
        tpp_initiated_by_user: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AeRevokedBy.LFI:
            return lfi()
        if self is AeRevokedBy.TPP:
            return tpp()
        if self is AeRevokedBy.LFI_INITIATED_BY_USER:
            return lfi_initiated_by_user()
        if self is AeRevokedBy.TPP_INITIATED_BY_USER:
            return tpp_initiated_by_user()

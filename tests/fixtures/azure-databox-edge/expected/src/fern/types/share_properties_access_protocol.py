

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SharePropertiesAccessProtocol(enum.StrEnum):
    """
    Access protocol to be used by the share.
    """

    SMB = "SMB"
    NFS = "NFS"

    def visit(self, smb: typing.Callable[[], T_Result], nfs: typing.Callable[[], T_Result]) -> T_Result:
        if self is SharePropertiesAccessProtocol.SMB:
            return smb()
        if self is SharePropertiesAccessProtocol.NFS:
            return nfs()

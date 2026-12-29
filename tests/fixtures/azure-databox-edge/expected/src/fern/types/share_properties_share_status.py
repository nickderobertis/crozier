

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SharePropertiesShareStatus(enum.StrEnum):
    """
    Current status of the share.
    """

    ONLINE = "Online"
    OFFLINE = "Offline"

    def visit(self, online: typing.Callable[[], T_Result], offline: typing.Callable[[], T_Result]) -> T_Result:
        if self is SharePropertiesShareStatus.ONLINE:
            return online()
        if self is SharePropertiesShareStatus.OFFLINE:
            return offline()

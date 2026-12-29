

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Modes(enum.StrEnum):
    """
    Enum of interface mode. The modes 'client' and 'accesspoint' are only available for wireless interfaces. Changing
    between client and accessPoint leeds to deleting of the existing configuration.
    """

    WIRED = "wired"
    CLIENT = "client"
    ACCESS_POINT = "accessPoint"

    def visit(
        self,
        wired: typing.Callable[[], T_Result],
        client: typing.Callable[[], T_Result],
        access_point: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is Modes.WIRED:
            return wired()
        if self is Modes.CLIENT:
            return client()
        if self is Modes.ACCESS_POINT:
            return access_point()

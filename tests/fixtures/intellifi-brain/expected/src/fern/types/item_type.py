

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ItemType(enum.StrEnum):
    """
    Type of item.
    """

    BARCODE = "barcode"
    BLUETITAN = "bluetitan"
    GBTAG = "gbtag"
    RELAY = "relay"
    SMARTTAG = "smarttag"
    TAG = "tag"

    def visit(
        self,
        barcode: typing.Callable[[], T_Result],
        bluetitan: typing.Callable[[], T_Result],
        gbtag: typing.Callable[[], T_Result],
        relay: typing.Callable[[], T_Result],
        smarttag: typing.Callable[[], T_Result],
        tag: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ItemType.BARCODE:
            return barcode()
        if self is ItemType.BLUETITAN:
            return bluetitan()
        if self is ItemType.GBTAG:
            return gbtag()
        if self is ItemType.RELAY:
            return relay()
        if self is ItemType.SMARTTAG:
            return smarttag()
        if self is ItemType.TAG:
            return tag()

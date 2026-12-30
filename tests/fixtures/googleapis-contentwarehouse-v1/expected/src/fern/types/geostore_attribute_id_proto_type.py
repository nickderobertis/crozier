

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreAttributeIdProtoType(enum.StrEnum):
    ITEMCLASS = "ITEMCLASS"
    ATTRIBUTE = "ATTRIBUTE"
    VALUESPACE = "VALUESPACE"
    DATASTORE = "DATASTORE"

    def visit(
        self,
        itemclass: typing.Callable[[], T_Result],
        attribute: typing.Callable[[], T_Result],
        valuespace: typing.Callable[[], T_Result],
        datastore: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreAttributeIdProtoType.ITEMCLASS:
            return itemclass()
        if self is GeostoreAttributeIdProtoType.ATTRIBUTE:
            return attribute()
        if self is GeostoreAttributeIdProtoType.VALUESPACE:
            return valuespace()
        if self is GeostoreAttributeIdProtoType.DATASTORE:
            return datastore()



import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AttributeType(enum.StrEnum):
    DATA = "data"
    GROUP = "group"
    INFO = "info"
    META = "meta"
    CUSTOM = "custom"

    def visit(
        self,
        data: typing.Callable[[], T_Result],
        group: typing.Callable[[], T_Result],
        info: typing.Callable[[], T_Result],
        meta: typing.Callable[[], T_Result],
        custom: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AttributeType.DATA:
            return data()
        if self is AttributeType.GROUP:
            return group()
        if self is AttributeType.INFO:
            return info()
        if self is AttributeType.META:
            return meta()
        if self is AttributeType.CUSTOM:
            return custom()

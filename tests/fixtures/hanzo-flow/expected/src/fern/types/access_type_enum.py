

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AccessTypeEnum(enum.StrEnum):
    PRIVATE = "PRIVATE"
    PUBLIC = "PUBLIC"

    def visit(self, private: typing.Callable[[], T_Result], public: typing.Callable[[], T_Result]) -> T_Result:
        if self is AccessTypeEnum.PRIVATE:
            return private()
        if self is AccessTypeEnum.PUBLIC:
            return public()

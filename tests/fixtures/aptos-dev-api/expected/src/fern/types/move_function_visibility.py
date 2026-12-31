

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MoveFunctionVisibility(enum.StrEnum):
    PUBLIC = "public"
    SCRIPT = "script"
    FRIEND = "friend"

    def visit(
        self,
        public: typing.Callable[[], T_Result],
        script: typing.Callable[[], T_Result],
        friend: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is MoveFunctionVisibility.PUBLIC:
            return public()
        if self is MoveFunctionVisibility.SCRIPT:
            return script()
        if self is MoveFunctionVisibility.FRIEND:
            return friend()

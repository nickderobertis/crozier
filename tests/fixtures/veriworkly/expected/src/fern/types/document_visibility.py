

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DocumentVisibility(enum.StrEnum):
    PRIVATE = "PRIVATE"
    UNLISTED = "UNLISTED"
    PUBLIC = "PUBLIC"

    def visit(
        self,
        private: typing.Callable[[], T_Result],
        unlisted: typing.Callable[[], T_Result],
        public: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DocumentVisibility.PRIVATE:
            return private()
        if self is DocumentVisibility.UNLISTED:
            return unlisted()
        if self is DocumentVisibility.PUBLIC:
            return public()

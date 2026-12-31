

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class DocumentUpdateRequestVisibility(enum.StrEnum):
    PRIVATE = "PRIVATE"
    UNLISTED = "UNLISTED"
    PUBLIC = "PUBLIC"

    def visit(
        self,
        private: typing.Callable[[], T_Result],
        unlisted: typing.Callable[[], T_Result],
        public: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DocumentUpdateRequestVisibility.PRIVATE:
            return private()
        if self is DocumentUpdateRequestVisibility.UNLISTED:
            return unlisted()
        if self is DocumentUpdateRequestVisibility.PUBLIC:
            return public()

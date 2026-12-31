

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class DocumentCreateRequestVisibility(enum.StrEnum):
    PRIVATE = "PRIVATE"
    UNLISTED = "UNLISTED"
    PUBLIC = "PUBLIC"

    def visit(
        self,
        private: typing.Callable[[], T_Result],
        unlisted: typing.Callable[[], T_Result],
        public: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DocumentCreateRequestVisibility.PRIVATE:
            return private()
        if self is DocumentCreateRequestVisibility.UNLISTED:
            return unlisted()
        if self is DocumentCreateRequestVisibility.PUBLIC:
            return public()

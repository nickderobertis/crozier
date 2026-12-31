

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DocumentSearchResultVisibility(enum.StrEnum):
    OWNER_ONLY = "OWNER_ONLY"
    PRIVATE = "PRIVATE"
    API_LEVEL = "API_LEVEL"

    def visit(
        self,
        owner_only: typing.Callable[[], T_Result],
        private: typing.Callable[[], T_Result],
        api_level: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DocumentSearchResultVisibility.OWNER_ONLY:
            return owner_only()
        if self is DocumentSearchResultVisibility.PRIVATE:
            return private()
        if self is DocumentSearchResultVisibility.API_LEVEL:
            return api_level()

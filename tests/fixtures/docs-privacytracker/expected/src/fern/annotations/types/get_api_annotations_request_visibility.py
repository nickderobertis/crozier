

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetApiAnnotationsRequestVisibility(enum.StrEnum):
    EXPORT = "export"
    PRIVATE = "private"
    ALL = "all"

    def visit(
        self,
        export: typing.Callable[[], T_Result],
        private: typing.Callable[[], T_Result],
        all_: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetApiAnnotationsRequestVisibility.EXPORT:
            return export()
        if self is GetApiAnnotationsRequestVisibility.PRIVATE:
            return private()
        if self is GetApiAnnotationsRequestVisibility.ALL:
            return all_()

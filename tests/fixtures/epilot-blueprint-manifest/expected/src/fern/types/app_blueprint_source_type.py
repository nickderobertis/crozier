

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppBlueprintSourceType(enum.StrEnum):
    APP = "app"

    def visit(self, app: typing.Callable[[], T_Result]) -> T_Result:
        if self is AppBlueprintSourceType.APP:
            return app()



import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class IntegrationType(enum.StrEnum):
    GOOGLE = "google"

    def visit(self, google: typing.Callable[[], T_Result]) -> T_Result:
        if self is IntegrationType.GOOGLE:
            return google()

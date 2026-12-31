

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GetApiV1InfrastructureAiModelsRequestFormat(enum.StrEnum):
    PAGINATED = "paginated"

    def visit(self, paginated: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetApiV1InfrastructureAiModelsRequestFormat.PAGINATED:
            return paginated()

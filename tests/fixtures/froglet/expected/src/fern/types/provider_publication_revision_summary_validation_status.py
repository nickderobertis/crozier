

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProviderPublicationRevisionSummaryValidationStatus(enum.StrEnum):
    VALIDATED = "validated"

    def visit(self, validated: typing.Callable[[], T_Result]) -> T_Result:
        if self is ProviderPublicationRevisionSummaryValidationStatus.VALIDATED:
            return validated()

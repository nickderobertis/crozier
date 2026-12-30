

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiAssistantContinuedPresenceSupportPlateSupport(enum.StrEnum):
    """
    Indicates in what cases assistant continued presence can be shown as a plate. This field is white-listed as being PII-free. Please do not add PII here.
    """

    DEFAULT_NO_PLATE = "DEFAULT_NO_PLATE"
    SEARCH_ONLY = "SEARCH_ONLY"

    def visit(
        self, default_no_plate: typing.Callable[[], T_Result], search_only: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is AssistantApiAssistantContinuedPresenceSupportPlateSupport.DEFAULT_NO_PLATE:
            return default_no_plate()
        if self is AssistantApiAssistantContinuedPresenceSupportPlateSupport.SEARCH_ONLY:
            return search_only()

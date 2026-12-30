

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantDevicesPlatformProtoUnderstandingConfigNluLevel(enum.StrEnum):
    """
    Specifies the NLU level for the intent.
    """

    DEFAULT_SHALLOW_NLU = "DEFAULT_SHALLOW_NLU"
    NO_NLU = "NO_NLU"
    DEEP_NLU = "DEEP_NLU"

    def visit(
        self,
        default_shallow_nlu: typing.Callable[[], T_Result],
        no_nlu: typing.Callable[[], T_Result],
        deep_nlu: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantDevicesPlatformProtoUnderstandingConfigNluLevel.DEFAULT_SHALLOW_NLU:
            return default_shallow_nlu()
        if self is AssistantDevicesPlatformProtoUnderstandingConfigNluLevel.NO_NLU:
            return no_nlu()
        if self is AssistantDevicesPlatformProtoUnderstandingConfigNluLevel.DEEP_NLU:
            return deep_nlu()

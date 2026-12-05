

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RealtimeSessionCreateRequestModel(enum.StrEnum):
    """
    The Realtime model used for this session.
    """

    GPT4O_REALTIME_PREVIEW = "gpt-4o-realtime-preview"
    GPT4O_REALTIME_PREVIEW20241001 = "gpt-4o-realtime-preview-2024-10-01"
    GPT4O_REALTIME_PREVIEW20241217 = "gpt-4o-realtime-preview-2024-12-17"
    GPT4O_MINI_REALTIME_PREVIEW = "gpt-4o-mini-realtime-preview"
    GPT4O_MINI_REALTIME_PREVIEW20241217 = "gpt-4o-mini-realtime-preview-2024-12-17"

    def visit(
        self,
        gpt4o_realtime_preview: typing.Callable[[], T_Result],
        gpt4o_realtime_preview20241001: typing.Callable[[], T_Result],
        gpt4o_realtime_preview20241217: typing.Callable[[], T_Result],
        gpt4o_mini_realtime_preview: typing.Callable[[], T_Result],
        gpt4o_mini_realtime_preview20241217: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RealtimeSessionCreateRequestModel.GPT4O_REALTIME_PREVIEW:
            return gpt4o_realtime_preview()
        if self is RealtimeSessionCreateRequestModel.GPT4O_REALTIME_PREVIEW20241001:
            return gpt4o_realtime_preview20241001()
        if self is RealtimeSessionCreateRequestModel.GPT4O_REALTIME_PREVIEW20241217:
            return gpt4o_realtime_preview20241217()
        if self is RealtimeSessionCreateRequestModel.GPT4O_MINI_REALTIME_PREVIEW:
            return gpt4o_mini_realtime_preview()
        if self is RealtimeSessionCreateRequestModel.GPT4O_MINI_REALTIME_PREVIEW20241217:
            return gpt4o_mini_realtime_preview20241217()

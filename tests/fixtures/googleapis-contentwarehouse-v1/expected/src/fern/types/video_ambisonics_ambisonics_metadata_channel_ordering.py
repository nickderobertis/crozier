

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VideoAmbisonicsAmbisonicsMetadataChannelOrdering(enum.StrEnum):
    CHANNEL_ORDERING_UNKNOWN = "CHANNEL_ORDERING_UNKNOWN"
    CHANNEL_ORDERING_ACN = "CHANNEL_ORDERING_ACN"

    def visit(
        self,
        channel_ordering_unknown: typing.Callable[[], T_Result],
        channel_ordering_acn: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VideoAmbisonicsAmbisonicsMetadataChannelOrdering.CHANNEL_ORDERING_UNKNOWN:
            return channel_ordering_unknown()
        if self is VideoAmbisonicsAmbisonicsMetadataChannelOrdering.CHANNEL_ORDERING_ACN:
            return channel_ordering_acn()

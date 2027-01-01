

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BaseUrlEnum(enum.StrEnum):
    """
    * `https://api.segment.io/` - https://api.segment.io/
    * `https://events.eu1.segmentapis.com/` - https://events.eu1.segmentapis.com/
    """

    HTTPS_API_SEGMENT_IO = "https://api.segment.io/"
    HTTPS_EVENTS_EU1SEGMENTAPIS_COM = "https://events.eu1.segmentapis.com/"

    def visit(
        self,
        https_api_segment_io: typing.Callable[[], T_Result],
        https_events_eu1segmentapis_com: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is BaseUrlEnum.HTTPS_API_SEGMENT_IO:
            return https_api_segment_io()
        if self is BaseUrlEnum.HTTPS_EVENTS_EU1SEGMENTAPIS_COM:
            return https_events_eu1segmentapis_com()

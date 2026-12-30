

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class IndexingEmbeddedContentFetchUrlResponseMetadataCriticalResourceType(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    NON_CRITICAL = "NON_CRITICAL"
    CONTENT_BASED = "CONTENT_BASED"
    GEOMETRY_LAYOUT_BASED = "GEOMETRY_LAYOUT_BASED"
    THREE_WAY = "THREE_WAY"
    MANUAL = "MANUAL"
    TARGET_MAIN_FRAME = "TARGET_MAIN_FRAME"
    ROBOTED = "ROBOTED"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        non_critical: typing.Callable[[], T_Result],
        content_based: typing.Callable[[], T_Result],
        geometry_layout_based: typing.Callable[[], T_Result],
        three_way: typing.Callable[[], T_Result],
        manual: typing.Callable[[], T_Result],
        target_main_frame: typing.Callable[[], T_Result],
        roboted: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is IndexingEmbeddedContentFetchUrlResponseMetadataCriticalResourceType.UNKNOWN:
            return unknown()
        if self is IndexingEmbeddedContentFetchUrlResponseMetadataCriticalResourceType.NON_CRITICAL:
            return non_critical()
        if self is IndexingEmbeddedContentFetchUrlResponseMetadataCriticalResourceType.CONTENT_BASED:
            return content_based()
        if self is IndexingEmbeddedContentFetchUrlResponseMetadataCriticalResourceType.GEOMETRY_LAYOUT_BASED:
            return geometry_layout_based()
        if self is IndexingEmbeddedContentFetchUrlResponseMetadataCriticalResourceType.THREE_WAY:
            return three_way()
        if self is IndexingEmbeddedContentFetchUrlResponseMetadataCriticalResourceType.MANUAL:
            return manual()
        if self is IndexingEmbeddedContentFetchUrlResponseMetadataCriticalResourceType.TARGET_MAIN_FRAME:
            return target_main_frame()
        if self is IndexingEmbeddedContentFetchUrlResponseMetadataCriticalResourceType.ROBOTED:
            return roboted()

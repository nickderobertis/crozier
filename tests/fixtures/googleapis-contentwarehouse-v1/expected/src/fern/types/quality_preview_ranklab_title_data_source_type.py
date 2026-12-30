

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class QualityPreviewRanklabTitleDataSourceType(enum.StrEnum):
    """
    Title source type.
    """

    BODY = "BODY"
    BODY_SWAPPED = "BODY_SWAPPED"
    OPEN_GRAPH = "OPEN_GRAPH"
    OPEN_GRAPH_HYBRID = "OPEN_GRAPH_HYBRID"
    ALT = "ALT"
    SOURCEMETA = "SOURCEMETA"
    META = "META"
    BODY_HYBRID = "BODY_HYBRID"
    LEADING_TEXT = "LEADING_TEXT"
    CHIMERA = "CHIMERA"
    EXPERIMENTAL = "EXPERIMENTAL"
    DEPRECATED_LEARNED = "DEPRECATED_LEARNED"
    DEPRECATED_LOCAL = "DEPRECATED_LOCAL"
    NUM_TITLE_TYPES = "NUM_TITLE_TYPES"

    def visit(
        self,
        body: typing.Callable[[], T_Result],
        body_swapped: typing.Callable[[], T_Result],
        open_graph: typing.Callable[[], T_Result],
        open_graph_hybrid: typing.Callable[[], T_Result],
        alt: typing.Callable[[], T_Result],
        sourcemeta: typing.Callable[[], T_Result],
        meta: typing.Callable[[], T_Result],
        body_hybrid: typing.Callable[[], T_Result],
        leading_text: typing.Callable[[], T_Result],
        chimera: typing.Callable[[], T_Result],
        experimental: typing.Callable[[], T_Result],
        deprecated_learned: typing.Callable[[], T_Result],
        deprecated_local: typing.Callable[[], T_Result],
        num_title_types: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is QualityPreviewRanklabTitleDataSourceType.BODY:
            return body()
        if self is QualityPreviewRanklabTitleDataSourceType.BODY_SWAPPED:
            return body_swapped()
        if self is QualityPreviewRanklabTitleDataSourceType.OPEN_GRAPH:
            return open_graph()
        if self is QualityPreviewRanklabTitleDataSourceType.OPEN_GRAPH_HYBRID:
            return open_graph_hybrid()
        if self is QualityPreviewRanklabTitleDataSourceType.ALT:
            return alt()
        if self is QualityPreviewRanklabTitleDataSourceType.SOURCEMETA:
            return sourcemeta()
        if self is QualityPreviewRanklabTitleDataSourceType.META:
            return meta()
        if self is QualityPreviewRanklabTitleDataSourceType.BODY_HYBRID:
            return body_hybrid()
        if self is QualityPreviewRanklabTitleDataSourceType.LEADING_TEXT:
            return leading_text()
        if self is QualityPreviewRanklabTitleDataSourceType.CHIMERA:
            return chimera()
        if self is QualityPreviewRanklabTitleDataSourceType.EXPERIMENTAL:
            return experimental()
        if self is QualityPreviewRanklabTitleDataSourceType.DEPRECATED_LEARNED:
            return deprecated_learned()
        if self is QualityPreviewRanklabTitleDataSourceType.DEPRECATED_LOCAL:
            return deprecated_local()
        if self is QualityPreviewRanklabTitleDataSourceType.NUM_TITLE_TYPES:
            return num_title_types()

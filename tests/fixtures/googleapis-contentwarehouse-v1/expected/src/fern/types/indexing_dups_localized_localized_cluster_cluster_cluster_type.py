

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class IndexingDupsLocalizedLocalizedClusterClusterClusterType(enum.StrEnum):
    UNDEFINED_CLUSTER_TYPE = "UNDEFINED_CLUSTER_TYPE"
    COMPUTED_ORGMAP = "COMPUTED_ORGMAP"
    COMPUTED_URL_PATTERN = "COMPUTED_URL_PATTERN"
    HREFLANG_ANNOTATION = "HREFLANG_ANNOTATION"
    HREFLANG_ANNOTATION_OPTIMISTIC_GUESS = "HREFLANG_ANNOTATION_OPTIMISTIC_GUESS"
    HREFLANG_ANNOTATION_FROM_BODY = "HREFLANG_ANNOTATION_FROM_BODY"
    PAGE_OUTLINKS = "PAGE_OUTLINKS"
    NOT_USED4 = "NOT_USED_4"
    NOT_USED6 = "NOT_USED_6"
    NOT_USED8 = "NOT_USED_8"
    NOT_USED9 = "NOT_USED_9"

    def visit(
        self,
        undefined_cluster_type: typing.Callable[[], T_Result],
        computed_orgmap: typing.Callable[[], T_Result],
        computed_url_pattern: typing.Callable[[], T_Result],
        hreflang_annotation: typing.Callable[[], T_Result],
        hreflang_annotation_optimistic_guess: typing.Callable[[], T_Result],
        hreflang_annotation_from_body: typing.Callable[[], T_Result],
        page_outlinks: typing.Callable[[], T_Result],
        not_used4: typing.Callable[[], T_Result],
        not_used6: typing.Callable[[], T_Result],
        not_used8: typing.Callable[[], T_Result],
        not_used9: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is IndexingDupsLocalizedLocalizedClusterClusterClusterType.UNDEFINED_CLUSTER_TYPE:
            return undefined_cluster_type()
        if self is IndexingDupsLocalizedLocalizedClusterClusterClusterType.COMPUTED_ORGMAP:
            return computed_orgmap()
        if self is IndexingDupsLocalizedLocalizedClusterClusterClusterType.COMPUTED_URL_PATTERN:
            return computed_url_pattern()
        if self is IndexingDupsLocalizedLocalizedClusterClusterClusterType.HREFLANG_ANNOTATION:
            return hreflang_annotation()
        if self is IndexingDupsLocalizedLocalizedClusterClusterClusterType.HREFLANG_ANNOTATION_OPTIMISTIC_GUESS:
            return hreflang_annotation_optimistic_guess()
        if self is IndexingDupsLocalizedLocalizedClusterClusterClusterType.HREFLANG_ANNOTATION_FROM_BODY:
            return hreflang_annotation_from_body()
        if self is IndexingDupsLocalizedLocalizedClusterClusterClusterType.PAGE_OUTLINKS:
            return page_outlinks()
        if self is IndexingDupsLocalizedLocalizedClusterClusterClusterType.NOT_USED4:
            return not_used4()
        if self is IndexingDupsLocalizedLocalizedClusterClusterClusterType.NOT_USED6:
            return not_used6()
        if self is IndexingDupsLocalizedLocalizedClusterClusterClusterType.NOT_USED8:
            return not_used8()
        if self is IndexingDupsLocalizedLocalizedClusterClusterClusterType.NOT_USED9:
            return not_used9()

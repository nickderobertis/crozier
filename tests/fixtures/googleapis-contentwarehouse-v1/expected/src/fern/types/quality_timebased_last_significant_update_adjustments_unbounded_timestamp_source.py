

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class QualityTimebasedLastSignificantUpdateAdjustmentsUnboundedTimestampSource(enum.StrEnum):
    """
    The source that produced the unbounded timestamp.
    """

    UNSET = "UNSET"
    LSU_LOW_PRECISION = "LSU_LOW_PRECISION"
    LSU_HIGH_PRECISION_UPDATE_MARKUP_SUPPORTED_BY_CONTENTAGE = (
        "LSU_HIGH_PRECISION_UPDATE_MARKUP_SUPPORTED_BY_CONTENTAGE"
    )
    LSU_HIGH_PRECISION_UPDATE_MARKUP_SUPPORTED_BY_ANNOTATION = (
        "LSU_HIGH_PRECISION_UPDATE_MARKUP_SUPPORTED_BY_ANNOTATION"
    )
    LSU_HIGH_PRECISION_ANNOTATION_WITH_UPDATE_TAG = "LSU_HIGH_PRECISION_ANNOTATION_WITH_UPDATE_TAG"
    LSU_HIGH_PRECISION_PUBLICATION_MARKUP_SUPPORTED_BY_CONTENTAGE = (
        "LSU_HIGH_PRECISION_PUBLICATION_MARKUP_SUPPORTED_BY_CONTENTAGE"
    )
    LSU_HIGH_PRECISION_PUBLICATION_MARKUP_SUPPORTED_BY_ANNOTATION = (
        "LSU_HIGH_PRECISION_PUBLICATION_MARKUP_SUPPORTED_BY_ANNOTATION"
    )
    LSU_HIGH_PRECISION_ANNOTATION_WITH_PATTERN_BYLINE_TAG = "LSU_HIGH_PRECISION_ANNOTATION_WITH_PATTERN_BYLINE_TAG"
    LSU_HIGH_PRECISION_RELIABLE_CONTENT_AGE_SUPPORTED_BY_ANNOTATION = (
        "LSU_HIGH_PRECISION_RELIABLE_CONTENT_AGE_SUPPORTED_BY_ANNOTATION"
    )
    LSU_HIGH_PRECISION_CREATION_DATE_OF_UGC_PAGE = "LSU_HIGH_PRECISION_CREATION_DATE_OF_UGC_PAGE"
    LSU_MEDIUM_PRECISION_FRESH_SALIENT_ANNOTATION_LOW_SUPPORT = (
        "LSU_MEDIUM_PRECISION_FRESH_SALIENT_ANNOTATION_LOW_SUPPORT"
    )
    LSU_MEDIUM_PRECISION_FRESH_SALIENT_ANNOTATION_MEDIUM_SUPPORT = (
        "LSU_MEDIUM_PRECISION_FRESH_SALIENT_ANNOTATION_MEDIUM_SUPPORT"
    )
    LSU_MEDIUM_PRECISION_FRESH_SALIENT_ANNOTATION_HIGH_SUPPORT = (
        "LSU_MEDIUM_PRECISION_FRESH_SALIENT_ANNOTATION_HIGH_SUPPORT"
    )
    LSU_MEDIUM_PRECISION_FRESH_SALIENT_ANNOTATION_FULL_SUPPORT = (
        "LSU_MEDIUM_PRECISION_FRESH_SALIENT_ANNOTATION_FULL_SUPPORT"
    )
    LSU_V1 = "LSU_V1"
    LSU_V2UPDATE_MARKUP_SUPPORTED_BY_CONTENTAGE = "LSU_V2_UPDATE_MARKUP_SUPPORTED_BY_CONTENTAGE"
    LSU_V2UPDATE_MARKUP_SUPPORTED_BY_ANNOTATION = "LSU_V2_UPDATE_MARKUP_SUPPORTED_BY_ANNOTATION"
    LSU_V2ANNOTATION_WITH_UPDATE_TAG = "LSU_V2_ANNOTATION_WITH_UPDATE_TAG"
    LSU_V2PUBLICATION_MARKUP_SUPPORTED_BY_CONTENTAGE = "LSU_V2_PUBLICATION_MARKUP_SUPPORTED_BY_CONTENTAGE"
    LSU_V2PUBLICATION_MARKUP_SUPPORTED_BY_ANNOTATION = "LSU_V2_PUBLICATION_MARKUP_SUPPORTED_BY_ANNOTATION"
    LSU_V2ANNOTATION_WITH_PATTERN_BYLINE_TAG = "LSU_V2_ANNOTATION_WITH_PATTERN_BYLINE_TAG"
    LSU_V2RELIABLE_CONTENT_AGE_SUPPORTED_BY_ANNOTATION = "LSU_V2_RELIABLE_CONTENT_AGE_SUPPORTED_BY_ANNOTATION"

    def visit(
        self,
        unset: typing.Callable[[], T_Result],
        lsu_low_precision: typing.Callable[[], T_Result],
        lsu_high_precision_update_markup_supported_by_contentage: typing.Callable[[], T_Result],
        lsu_high_precision_update_markup_supported_by_annotation: typing.Callable[[], T_Result],
        lsu_high_precision_annotation_with_update_tag: typing.Callable[[], T_Result],
        lsu_high_precision_publication_markup_supported_by_contentage: typing.Callable[[], T_Result],
        lsu_high_precision_publication_markup_supported_by_annotation: typing.Callable[[], T_Result],
        lsu_high_precision_annotation_with_pattern_byline_tag: typing.Callable[[], T_Result],
        lsu_high_precision_reliable_content_age_supported_by_annotation: typing.Callable[[], T_Result],
        lsu_high_precision_creation_date_of_ugc_page: typing.Callable[[], T_Result],
        lsu_medium_precision_fresh_salient_annotation_low_support: typing.Callable[[], T_Result],
        lsu_medium_precision_fresh_salient_annotation_medium_support: typing.Callable[[], T_Result],
        lsu_medium_precision_fresh_salient_annotation_high_support: typing.Callable[[], T_Result],
        lsu_medium_precision_fresh_salient_annotation_full_support: typing.Callable[[], T_Result],
        lsu_v1: typing.Callable[[], T_Result],
        lsu_v2update_markup_supported_by_contentage: typing.Callable[[], T_Result],
        lsu_v2update_markup_supported_by_annotation: typing.Callable[[], T_Result],
        lsu_v2annotation_with_update_tag: typing.Callable[[], T_Result],
        lsu_v2publication_markup_supported_by_contentage: typing.Callable[[], T_Result],
        lsu_v2publication_markup_supported_by_annotation: typing.Callable[[], T_Result],
        lsu_v2annotation_with_pattern_byline_tag: typing.Callable[[], T_Result],
        lsu_v2reliable_content_age_supported_by_annotation: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is QualityTimebasedLastSignificantUpdateAdjustmentsUnboundedTimestampSource.UNSET:
            return unset()
        if self is QualityTimebasedLastSignificantUpdateAdjustmentsUnboundedTimestampSource.LSU_LOW_PRECISION:
            return lsu_low_precision()
        if (
            self
            is QualityTimebasedLastSignificantUpdateAdjustmentsUnboundedTimestampSource.LSU_HIGH_PRECISION_UPDATE_MARKUP_SUPPORTED_BY_CONTENTAGE
        ):
            return lsu_high_precision_update_markup_supported_by_contentage()
        if (
            self
            is QualityTimebasedLastSignificantUpdateAdjustmentsUnboundedTimestampSource.LSU_HIGH_PRECISION_UPDATE_MARKUP_SUPPORTED_BY_ANNOTATION
        ):
            return lsu_high_precision_update_markup_supported_by_annotation()
        if (
            self
            is QualityTimebasedLastSignificantUpdateAdjustmentsUnboundedTimestampSource.LSU_HIGH_PRECISION_ANNOTATION_WITH_UPDATE_TAG
        ):
            return lsu_high_precision_annotation_with_update_tag()
        if (
            self
            is QualityTimebasedLastSignificantUpdateAdjustmentsUnboundedTimestampSource.LSU_HIGH_PRECISION_PUBLICATION_MARKUP_SUPPORTED_BY_CONTENTAGE
        ):
            return lsu_high_precision_publication_markup_supported_by_contentage()
        if (
            self
            is QualityTimebasedLastSignificantUpdateAdjustmentsUnboundedTimestampSource.LSU_HIGH_PRECISION_PUBLICATION_MARKUP_SUPPORTED_BY_ANNOTATION
        ):
            return lsu_high_precision_publication_markup_supported_by_annotation()
        if (
            self
            is QualityTimebasedLastSignificantUpdateAdjustmentsUnboundedTimestampSource.LSU_HIGH_PRECISION_ANNOTATION_WITH_PATTERN_BYLINE_TAG
        ):
            return lsu_high_precision_annotation_with_pattern_byline_tag()
        if (
            self
            is QualityTimebasedLastSignificantUpdateAdjustmentsUnboundedTimestampSource.LSU_HIGH_PRECISION_RELIABLE_CONTENT_AGE_SUPPORTED_BY_ANNOTATION
        ):
            return lsu_high_precision_reliable_content_age_supported_by_annotation()
        if (
            self
            is QualityTimebasedLastSignificantUpdateAdjustmentsUnboundedTimestampSource.LSU_HIGH_PRECISION_CREATION_DATE_OF_UGC_PAGE
        ):
            return lsu_high_precision_creation_date_of_ugc_page()
        if (
            self
            is QualityTimebasedLastSignificantUpdateAdjustmentsUnboundedTimestampSource.LSU_MEDIUM_PRECISION_FRESH_SALIENT_ANNOTATION_LOW_SUPPORT
        ):
            return lsu_medium_precision_fresh_salient_annotation_low_support()
        if (
            self
            is QualityTimebasedLastSignificantUpdateAdjustmentsUnboundedTimestampSource.LSU_MEDIUM_PRECISION_FRESH_SALIENT_ANNOTATION_MEDIUM_SUPPORT
        ):
            return lsu_medium_precision_fresh_salient_annotation_medium_support()
        if (
            self
            is QualityTimebasedLastSignificantUpdateAdjustmentsUnboundedTimestampSource.LSU_MEDIUM_PRECISION_FRESH_SALIENT_ANNOTATION_HIGH_SUPPORT
        ):
            return lsu_medium_precision_fresh_salient_annotation_high_support()
        if (
            self
            is QualityTimebasedLastSignificantUpdateAdjustmentsUnboundedTimestampSource.LSU_MEDIUM_PRECISION_FRESH_SALIENT_ANNOTATION_FULL_SUPPORT
        ):
            return lsu_medium_precision_fresh_salient_annotation_full_support()
        if self is QualityTimebasedLastSignificantUpdateAdjustmentsUnboundedTimestampSource.LSU_V1:
            return lsu_v1()
        if (
            self
            is QualityTimebasedLastSignificantUpdateAdjustmentsUnboundedTimestampSource.LSU_V2UPDATE_MARKUP_SUPPORTED_BY_CONTENTAGE
        ):
            return lsu_v2update_markup_supported_by_contentage()
        if (
            self
            is QualityTimebasedLastSignificantUpdateAdjustmentsUnboundedTimestampSource.LSU_V2UPDATE_MARKUP_SUPPORTED_BY_ANNOTATION
        ):
            return lsu_v2update_markup_supported_by_annotation()
        if (
            self
            is QualityTimebasedLastSignificantUpdateAdjustmentsUnboundedTimestampSource.LSU_V2ANNOTATION_WITH_UPDATE_TAG
        ):
            return lsu_v2annotation_with_update_tag()
        if (
            self
            is QualityTimebasedLastSignificantUpdateAdjustmentsUnboundedTimestampSource.LSU_V2PUBLICATION_MARKUP_SUPPORTED_BY_CONTENTAGE
        ):
            return lsu_v2publication_markup_supported_by_contentage()
        if (
            self
            is QualityTimebasedLastSignificantUpdateAdjustmentsUnboundedTimestampSource.LSU_V2PUBLICATION_MARKUP_SUPPORTED_BY_ANNOTATION
        ):
            return lsu_v2publication_markup_supported_by_annotation()
        if (
            self
            is QualityTimebasedLastSignificantUpdateAdjustmentsUnboundedTimestampSource.LSU_V2ANNOTATION_WITH_PATTERN_BYLINE_TAG
        ):
            return lsu_v2annotation_with_pattern_byline_tag()
        if (
            self
            is QualityTimebasedLastSignificantUpdateAdjustmentsUnboundedTimestampSource.LSU_V2RELIABLE_CONTENT_AGE_SUPPORTED_BY_ANNOTATION
        ):
            return lsu_v2reliable_content_age_supported_by_annotation()



import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .quality_sitemap_breadcrumb_target import QualitySitemapBreadcrumbTarget
from .quality_sitemap_co_click_target import QualitySitemapCoClickTarget
from .quality_sitemap_scoring_signals import QualitySitemapScoringSignals
from .quality_sitemap_target import QualitySitemapTarget
from .quality_sitemap_top_url import QualitySitemapTopUrl
from .quality_sitemap_two_level_target import QualitySitemapTwoLevelTarget


class QualitySitemapTargetGroup(UniversalBaseModel):
    """
    Represents a set of targets. The group may have a label field to uniquely identify this target group among others - for instance, if these targets' titles were generated using an alternative title algorithm, the label can be "newtitles". See "Note on adding new fields".
    """

    deprecated_country: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="DEPRECATEDCountry"), pydantic.Field(alias="DEPRECATEDCountry")
    ] = None
    target: typing_extensions.Annotated[
        typing.Optional[typing.List[QualitySitemapTarget]],
        FieldMetadata(alias="Target"),
        pydantic.Field(alias="Target"),
    ] = None
    all_targets_named_anchors: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allTargetsNamedAnchors"),
        pydantic.Field(
            alias="allTargetsNamedAnchors",
            description="If all the targets in this group are named anchors on the source page.",
        ),
    ] = None
    """
    If all the targets in this group are named anchors on the source page.
    """

    all_targets_named_topictags_scrollto: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allTargetsNamedTopictagsScrollto"),
        pydantic.Field(
            alias="allTargetsNamedTopictagsScrollto",
            description="If all the targets in this group are named topictags_scrollto on the source page.",
        ),
    ] = None
    """
    If all the targets in this group are named topictags_scrollto on the source page.
    """

    breadcrumb_target: typing_extensions.Annotated[
        typing.Optional[QualitySitemapBreadcrumbTarget],
        FieldMetadata(alias="breadcrumbTarget"),
        pydantic.Field(alias="breadcrumbTarget"),
    ] = None
    co_click_target: typing_extensions.Annotated[
        typing.Optional[typing.List[QualitySitemapCoClickTarget]],
        FieldMetadata(alias="coClickTarget"),
        pydantic.Field(alias="coClickTarget"),
    ] = None
    country_code: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="countryCode"), pydantic.Field(alias="countryCode")
    ] = None
    label: typing.Optional[str] = None
    language: typing.Optional[int] = None
    modified_by_hostcard_handler: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="modifiedByHostcardHandler"),
        pydantic.Field(alias="modifiedByHostcardHandler"),
    ] = None
    scoring_signals: typing_extensions.Annotated[
        typing.Optional[QualitySitemapScoringSignals],
        FieldMetadata(alias="scoringSignals"),
        pydantic.Field(alias="scoringSignals"),
    ] = None
    top_url: typing_extensions.Annotated[
        typing.Optional[typing.List[QualitySitemapTopUrl]],
        FieldMetadata(alias="topUrl"),
        pydantic.Field(
            alias="topUrl", description="A list of top urls with highest two_level_score, i.e., chrome_trans_clicks."
        ),
    ] = None
    """
    A list of top urls with highest two_level_score, i.e., chrome_trans_clicks.
    """

    two_level_target: typing_extensions.Annotated[
        typing.Optional[typing.List[QualitySitemapTwoLevelTarget]],
        FieldMetadata(alias="twoLevelTarget"),
        pydantic.Field(alias="twoLevelTarget"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

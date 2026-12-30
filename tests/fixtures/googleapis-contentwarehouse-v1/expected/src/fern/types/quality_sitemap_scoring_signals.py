

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .quality_sitemap_scoring_signals_annotations_item import QualitySitemapScoringSignalsAnnotationsItem


class QualitySitemapScoringSignals(UniversalBaseModel):
    """
    Scoring signals for computing the sitelink score. This message is currently intended only for debugging. Accordingly, this is populated in CDoc but not in MDU. It is enforced by the [(exclude_from_mdu) = true] annotation of the corresponding fields in Target and TargetGroup.
    """

    annotations: typing.Optional[typing.List[QualitySitemapScoringSignalsAnnotationsItem]] = None
    chrome_trans_count: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="chromeTransCount"), pydantic.Field(alias="chromeTransCount")
    ] = None
    chrome_trans_prob: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="chromeTransProb"), pydantic.Field(alias="chromeTransProb")
    ] = None
    chrome_weight: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="chromeWeight"), pydantic.Field(alias="chromeWeight")
    ] = None
    country: typing.Optional[typing.List[str]] = None
    country_confidence: typing_extensions.Annotated[
        typing.Optional[typing.List[float]],
        FieldMetadata(alias="countryConfidence"),
        pydantic.Field(alias="countryConfidence"),
    ] = None
    impressions: typing.Optional[str] = None
    lang_confidence: typing_extensions.Annotated[
        typing.Optional[typing.List[float]],
        FieldMetadata(alias="langConfidence"),
        pydantic.Field(alias="langConfidence"),
    ] = None
    language: typing.Optional[typing.List[str]] = None
    local_country_identifier: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="localCountryIdentifier"),
        pydantic.Field(alias="localCountryIdentifier"),
    ] = None
    long_clicks: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="longClicks"), pydantic.Field(alias="longClicks")
    ] = None
    long_ctr: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="longCtr"), pydantic.Field(alias="longCtr")
    ] = None
    navboost_score: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="navboostScore"), pydantic.Field(alias="navboostScore")
    ] = None
    navmenu_score: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="navmenuScore"), pydantic.Field(alias="navmenuScore")
    ] = None
    pagerank: typing.Optional[int] = None
    recent_long_ctr: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="recentLongCtr"), pydantic.Field(alias="recentLongCtr")
    ] = None
    target_cdoc_languages: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="targetCdocLanguages"),
        pydantic.Field(alias="targetCdocLanguages"),
    ] = None
    title_score: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="titleScore"), pydantic.Field(alias="titleScore")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .classifier_porn_site_data_versioned_score import ClassifierPornSiteDataVersionedScore
from .classifier_porn_site_violence_stats import ClassifierPornSiteViolenceStats


class ClassifierPornSiteData(UniversalBaseModel):
    """
    Next ID: 53
    """

    avg_pedo_page_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="avgPedoPageScore"),
        pydantic.Field(alias="avgPedoPageScore", description="The average pedo page score for the site."),
    ] = None
    """
    The average pedo page score for the site.
    """

    final_pedo_site_score: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="finalPedoSiteScore"), pydantic.Field(alias="finalPedoSiteScore")
    ] = None
    number_of_pages: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="numberOfPages"),
        pydantic.Field(
            alias="numberOfPages", description="The number of pages that were used to compute the scores and ratios."
        ),
    ] = None
    """
    The number of pages that were used to compute the scores and ratios.
    """

    number_of_pedo_pages: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="numberOfPedoPages"),
        pydantic.Field(alias="numberOfPedoPages", description="The number of pages with pedo restrict."),
    ] = None
    """
    The number of pages with pedo restrict.
    """

    site: typing.Optional[str] = pydantic.Field(default=None)
    """
    Sitechunk used to compute the signals. The field is present only for data created after December 2022.
    """

    site_porn_ratio: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="sitePornRatio"),
        pydantic.Field(
            alias="sitePornRatio", description="The ratio of porn/softporn of the site this page belongs to."
        ),
    ] = None
    """
    The ratio of porn/softporn of the site this page belongs to.
    """

    site_softporn_ratio: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="siteSoftpornRatio"), pydantic.Field(alias="siteSoftpornRatio")
    ] = None
    versionedscore: typing.Optional[typing.List[ClassifierPornSiteDataVersionedScore]] = None
    violence_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="violenceScore"),
        pydantic.Field(
            alias="violenceScore", description="The cubic mean aggregation of violence page scores in the site."
        ),
    ] = None
    """
    The cubic mean aggregation of violence page scores in the site.
    """

    violence_stats: typing_extensions.Annotated[
        typing.Optional[ClassifierPornSiteViolenceStats],
        FieldMetadata(alias="violenceStats"),
        pydantic.Field(alias="violenceStats"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

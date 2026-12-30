

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class QualityTimebasedPetacatDateUnreliability(UniversalBaseModel):
    """
    Unreliable dates signals per Domain+Petacat. go/unreliable-dates-dd NOTE(tomwesolowski): As of now, we can safely keep up to 8 4-bytes fields in this proto due to Laelaps constraint of max. 50k bytes per single value. We keep all the petacats categories for a domain under the same key. The largest sites (Youtube, Wikipedia, Facebook) have up to 1.5k different petacat verticals. 1500 * 4 * 8 / 1024 bytes = 46.9k bytes
    """

    contentage_reliability: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="contentageReliability"),
        pydantic.Field(alias="contentageReliability"),
    ] = None
    date_exposure: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="dateExposure"), pydantic.Field(alias="dateExposure")
    ] = None
    date_exposure_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="dateExposureScore"),
        pydantic.Field(alias="dateExposureScore", description="This is date_exposure after sigmoid transformation."),
    ] = None
    """
    This is date_exposure after sigmoid transformation.
    """

    date_vs_contentage_distribution_skew: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="dateVsContentageDistributionSkew"),
        pydantic.Field(
            alias="dateVsContentageDistributionSkew",
            description="Auxiliary scores. The unreliable_dates_score is a product of these scores excl. date_exposure. The definition for each of the scores you can find at go/unreliable-dates-dd",
        ),
    ] = None
    """
    Auxiliary scores. The unreliable_dates_score is a product of these scores excl. date_exposure. The definition for each of the scores you can find at go/unreliable-dates-dd
    """

    is_forum_qna_social_media_probability: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="isForumQnaSocialMediaProbability"),
        pydantic.Field(alias="isForumQnaSocialMediaProbability"),
    ] = None
    petacat_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="petacatId"),
        pydantic.Field(alias="petacatId", description="go/verticals4"),
    ] = None
    """
    go/verticals4
    """

    unreliable_dates_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="unreliableDatesScore"),
        pydantic.Field(
            alias="unreliableDatesScore", description="This is a final score excl. date exposure component."
        ),
    ] = None
    """
    This is a final score excl. date exposure component.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

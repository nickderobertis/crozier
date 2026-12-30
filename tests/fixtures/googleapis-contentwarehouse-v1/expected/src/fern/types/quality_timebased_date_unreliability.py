

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .quality_timebased_petacat_date_unreliability import QualityTimebasedPetacatDateUnreliability


class QualityTimebasedDateUnreliability(UniversalBaseModel):
    """
    Unreliable dates signals per URL. go/unreliable-dates-dd
    """

    petacat_scores: typing_extensions.Annotated[
        typing.Optional[typing.List[QualityTimebasedPetacatDateUnreliability]],
        FieldMetadata(alias="petacatScores"),
        pydantic.Field(alias="petacatScores"),
    ] = None
    unreliable_dates_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="unreliableDatesScore"),
        pydantic.Field(
            alias="unreliableDatesScore",
            description="If scores are missing, the date is reliable by default. max(petacat.unreliable_dates_score)",
        ),
    ] = None
    """
    If scores are missing, the date is reliable by default. max(petacat.unreliable_dates_score)
    """

    unreliable_dates_score_exposure_adjusted: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="unreliableDatesScoreExposureAdjusted"),
        pydantic.Field(
            alias="unreliableDatesScoreExposureAdjusted",
            description="max(petacat.unreliable_dates_score * petacat.date_exposure_score)",
        ),
    ] = None
    """
    max(petacat.unreliable_dates_score * petacat.date_exposure_score)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

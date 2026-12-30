

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .quality_orbit_asteroid_belt_image_intent_scores_intents_item import (
    QualityOrbitAsteroidBeltImageIntentScoresIntentsItem,
)


class QualityOrbitAsteroidBeltImageIntentScores(UniversalBaseModel):
    """
    These scores are for image scores *in the context of a landing page*, which is now a discouraged path of building image classifications. See go/orbit-for-images-v2 for an alternative.
    """

    intents: typing.Optional[typing.List[QualityOrbitAsteroidBeltImageIntentScoresIntentsItem]] = pydantic.Field(
        default=None
    )
    """
    The unique identifier for an Asteroid Belt document intent is being reused here
    """

    scores: typing.Optional[typing.List[int]] = pydantic.Field(default=None)
    """
    The intent scores, scaled to integers between 0 and 100 for compactness.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

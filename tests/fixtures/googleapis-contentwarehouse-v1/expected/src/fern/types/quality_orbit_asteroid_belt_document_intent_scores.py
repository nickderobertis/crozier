

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .quality_orbit_asteroid_belt_document_intent_scores_below_threshold_intents_item import (
    QualityOrbitAsteroidBeltDocumentIntentScoresBelowThresholdIntentsItem,
)
from .quality_orbit_asteroid_belt_document_intent_scores_intents_item import (
    QualityOrbitAsteroidBeltDocumentIntentScoresIntentsItem,
)
from .quality_orbit_asteroid_belt_image_intent_scores import QualityOrbitAsteroidBeltImageIntentScores


class QualityOrbitAsteroidBeltDocumentIntentScores(UniversalBaseModel):
    """
    Next ID: 7
    """

    below_threshold_intents: typing_extensions.Annotated[
        typing.Optional[typing.List[QualityOrbitAsteroidBeltDocumentIntentScoresBelowThresholdIntentsItem]],
        FieldMetadata(alias="belowThresholdIntents"),
        pydantic.Field(
            alias="belowThresholdIntents",
            description="Same as above, but for intents below triggering threshold. It can be assumed that any intent in this list has trigger=false. Most intents do not have below-threshold annotations.",
        ),
    ] = None
    """
    Same as above, but for intents below triggering threshold. It can be assumed that any intent in this list has trigger=false. Most intents do not have below-threshold annotations.
    """

    below_threshold_scores: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="belowThresholdScores"),
        pydantic.Field(alias="belowThresholdScores"),
    ] = None
    image_intent_scores: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, QualityOrbitAsteroidBeltImageIntentScores]],
        FieldMetadata(alias="imageIntentScores"),
        pydantic.Field(
            alias="imageIntentScores",
            description="Map of imageid key to ImageIntentScores, for images on cdoc.doc_images",
        ),
    ] = None
    """
    Map of imageid key to ImageIntentScores, for images on cdoc.doc_images
    """

    intents: typing.Optional[typing.List[QualityOrbitAsteroidBeltDocumentIntentScoresIntentsItem]] = pydantic.Field(
        default=None
    )
    """
    The 'intents' and 'scores' fields are stored as parallel lists for compactness. The 'scores' field should not be accessed directly, but instead through the functions in document_intent_scores_utils.
    """

    scores: typing.Optional[typing.List[int]] = pydantic.Field(default=None)
    """
    The intent scores, scaled to integers between 0 and 100 for compactness.
    """

    version: typing.Optional[int] = pydantic.Field(default=None)
    """
    DEPRECATED. DO NOT USE IT FOR ANY REASON! contact orbit@ if necessary.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

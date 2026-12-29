

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .lens_discovery_style_person_attributes_person_visibility_scores_person_visibility_prediction_iconic_person_visibility_type import (
    LensDiscoveryStylePersonAttributesPersonVisibilityScoresPersonVisibilityPredictionIconicPersonVisibilityType,
)


class LensDiscoveryStylePersonAttributesPersonVisibilityScoresPersonVisibilityPrediction(UniversalBaseModel):
    discretized_iconic_person_visibility_confidence: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="discretizedIconicPersonVisibilityConfidence"),
        pydantic.Field(
            alias="discretizedIconicPersonVisibilityConfidence",
            description="Confidence score of the visibility type prediction discretized into range [0, 100].",
        ),
    ] = None
    """
    Confidence score of the visibility type prediction discretized into range [0, 100].
    """

    iconic_person_visibility_type: typing_extensions.Annotated[
        typing.Optional[
            LensDiscoveryStylePersonAttributesPersonVisibilityScoresPersonVisibilityPredictionIconicPersonVisibilityType
        ],
        FieldMetadata(alias="iconicPersonVisibilityType"),
        pydantic.Field(
            alias="iconicPersonVisibilityType",
            description="Classification of how much of the body of the most iconic person in the image is visible.",
        ),
    ] = None
    """
    Classification of how much of the body of the most iconic person in the image is visible.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

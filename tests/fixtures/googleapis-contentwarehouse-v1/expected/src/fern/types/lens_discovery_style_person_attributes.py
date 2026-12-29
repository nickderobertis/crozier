

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .lens_discovery_style_bounding_box import LensDiscoveryStyleBoundingBox
from .lens_discovery_style_person_attributes_person_visibility_scores import (
    LensDiscoveryStylePersonAttributesPersonVisibilityScores,
)
from .lens_discovery_style_person_attributes_predicted_age_bucket import (
    LensDiscoveryStylePersonAttributesPredictedAgeBucket,
)
from .lens_discovery_style_person_attributes_version import LensDiscoveryStylePersonAttributesVersion


class LensDiscoveryStylePersonAttributes(UniversalBaseModel):
    """
    This message holds person attributes from the Person Interpreter model (go/person-interpreter) and the Style AI Iconic Person Scorer (go/styleai-indexing-g3doc#iconic-person-scorer) for the most iconic person in a style image. Discretization of float values is recommended by CDS for cheaper and more efficient storage. Next ID: 11
    """

    discretized_face_visibility_score: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="discretizedFaceVisibilityScore"),
        pydantic.Field(
            alias="discretizedFaceVisibilityScore",
            description="The visibility of the face of the most iconic person in the image discretized into range [0, 100].",
        ),
    ] = None
    """
    The visibility of the face of the most iconic person in the image discretized into range [0, 100].
    """

    discretized_female_confidence: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="discretizedFemaleConfidence"),
        pydantic.Field(alias="discretizedFemaleConfidence"),
    ] = None
    discretized_male_confidence: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="discretizedMaleConfidence"),
        pydantic.Field(
            alias="discretizedMaleConfidence",
            description="Male and female confidence scores are discretized into the [0, 100] range.",
        ),
    ] = None
    """
    Male and female confidence scores are discretized into the [0, 100] range.
    """

    discretized_predicted_age: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="discretizedPredictedAge"),
        pydantic.Field(
            alias="discretizedPredictedAge",
            description="Age prediction is rounded to the first decimal place and multiplied by 10 (e.g. 12.3 -> 123). *** Not populated in Amarna for legal reasons. ***",
        ),
    ] = None
    """
    Age prediction is rounded to the first decimal place and multiplied by 10 (e.g. 12.3 -> 123). *** Not populated in Amarna for legal reasons. ***
    """

    discretized_visual_saliency_score: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="discretizedVisualSaliencyScore"),
        pydantic.Field(
            alias="discretizedVisualSaliencyScore",
            description="The area ratio of the most iconic person to the whole image discretized into range [0, 100].",
        ),
    ] = None
    """
    The area ratio of the most iconic person to the whole image discretized into range [0, 100].
    """

    person_bounding_box: typing_extensions.Annotated[
        typing.Optional[LensDiscoveryStyleBoundingBox],
        FieldMetadata(alias="personBoundingBox"),
        pydantic.Field(alias="personBoundingBox", description="Bounding box of the most iconic person in the image."),
    ] = None
    """
    Bounding box of the most iconic person in the image.
    """

    person_visibility_scores: typing_extensions.Annotated[
        typing.Optional[LensDiscoveryStylePersonAttributesPersonVisibilityScores],
        FieldMetadata(alias="personVisibilityScores"),
        pydantic.Field(alias="personVisibilityScores"),
    ] = None
    predicted_age_bucket: typing_extensions.Annotated[
        typing.Optional[LensDiscoveryStylePersonAttributesPredictedAgeBucket],
        FieldMetadata(alias="predictedAgeBucket"),
        pydantic.Field(alias="predictedAgeBucket", description="Bucketed version of the predicted age."),
    ] = None
    """
    Bucketed version of the predicted age.
    """

    version: typing.Optional[LensDiscoveryStylePersonAttributesVersion] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

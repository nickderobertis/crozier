

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .lens_discovery_style_person_attributes_person_visibility_scores_person_visibility_prediction import (
    LensDiscoveryStylePersonAttributesPersonVisibilityScoresPersonVisibilityPrediction,
)


class LensDiscoveryStylePersonAttributesPersonVisibilityScores(UniversalBaseModel):
    discretized_person_visibility_score: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="discretizedPersonVisibilityScore"),
        pydantic.Field(
            alias="discretizedPersonVisibilityScore",
            description="A measure of the visibility of the most iconic person between [0, 100], derived by combining all label predictions by the Person Visibility model according to go/person-visibility-formula. Higher values indicate greater visibility while lower values indicate lesser visibility.",
        ),
    ] = None
    """
    A measure of the visibility of the most iconic person between [0, 100], derived by combining all label predictions by the Person Visibility model according to go/person-visibility-formula. Higher values indicate greater visibility while lower values indicate lesser visibility.
    """

    person_visibility_predictions: typing_extensions.Annotated[
        typing.Optional[
            typing.List[LensDiscoveryStylePersonAttributesPersonVisibilityScoresPersonVisibilityPrediction]
        ],
        FieldMetadata(alias="personVisibilityPredictions"),
        pydantic.Field(alias="personVisibilityPredictions", description="Repeated for # of PersonVisibility types."),
    ] = None
    """
    Repeated for # of PersonVisibility types.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

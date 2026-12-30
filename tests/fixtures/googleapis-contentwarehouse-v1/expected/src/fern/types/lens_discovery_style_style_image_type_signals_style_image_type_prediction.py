

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .lens_discovery_style_style_image_type_signals_style_image_type_prediction_style_image_type import (
    LensDiscoveryStyleStyleImageTypeSignalsStyleImageTypePredictionStyleImageType,
)


class LensDiscoveryStyleStyleImageTypeSignalsStyleImageTypePrediction(UniversalBaseModel):
    discretized_style_image_type_confidence: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="discretizedStyleImageTypeConfidence"),
        pydantic.Field(
            alias="discretizedStyleImageTypeConfidence",
            description="Style image type confidence discretized into range [0, 100].",
        ),
    ] = None
    """
    Style image type confidence discretized into range [0, 100].
    """

    style_image_type: typing_extensions.Annotated[
        typing.Optional[LensDiscoveryStyleStyleImageTypeSignalsStyleImageTypePredictionStyleImageType],
        FieldMetadata(alias="styleImageType"),
        pydantic.Field(alias="styleImageType", description="Predicted style image type."),
    ] = None
    """
    Predicted style image type.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

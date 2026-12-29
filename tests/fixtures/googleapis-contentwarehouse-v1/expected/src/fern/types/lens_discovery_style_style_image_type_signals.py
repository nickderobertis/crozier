

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .lens_discovery_style_style_image_type_signals_style_image_type_prediction import (
    LensDiscoveryStyleStyleImageTypeSignalsStyleImageTypePrediction,
)
from .lens_discovery_style_style_image_type_signals_version import LensDiscoveryStyleStyleImageTypeSignalsVersion


class LensDiscoveryStyleStyleImageTypeSignals(UniversalBaseModel):
    """
    Prediction of a style image type: Stage, Stock, Street or Outfits. Check http://go/styleai-indexing-g3doc#style-image-type-classifier for more details about the Style AI Style Image Type Classifier.
    """

    style_image_type_predictions: typing_extensions.Annotated[
        typing.Optional[typing.List[LensDiscoveryStyleStyleImageTypeSignalsStyleImageTypePrediction]],
        FieldMetadata(alias="styleImageTypePredictions"),
        pydantic.Field(alias="styleImageTypePredictions", description="Repeated for # of StyleImageType types."),
    ] = None
    """
    Repeated for # of StyleImageType types.
    """

    version: typing.Optional[LensDiscoveryStyleStyleImageTypeSignalsVersion] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

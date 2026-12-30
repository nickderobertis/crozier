

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .photos_vision_objectrec_feature_vector import PhotosVisionObjectrecFeatureVector
from .photos_vision_objectrec_quantized_feature_vector import PhotosVisionObjectrecQuantizedFeatureVector


class PhotosVisionObjectrecGlobalFeature(UniversalBaseModel):
    """
    Global feature for the image.
    """

    additional_info: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="additionalInfo"),
        pydantic.Field(alias="additionalInfo", description="Optional info provided by the feature extractor."),
    ] = None
    """
    Optional info provided by the feature extractor.
    """

    feature_vector: typing_extensions.Annotated[
        typing.Optional[PhotosVisionObjectrecFeatureVector],
        FieldMetadata(alias="featureVector"),
        pydantic.Field(alias="featureVector"),
    ] = None
    quantized_feature_vector: typing_extensions.Annotated[
        typing.Optional[PhotosVisionObjectrecQuantizedFeatureVector],
        FieldMetadata(alias="quantizedFeatureVector"),
        pydantic.Field(alias="quantizedFeatureVector"),
    ] = None
    tag: typing.Optional[str] = pydantic.Field(default=None)
    """
    Tag for this global feature. E.g., "DELG", "SBv4" or "DELG_region1".
    """

    version: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

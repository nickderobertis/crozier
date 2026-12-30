

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .drishti_compressed_feature_feature_name import DrishtiCompressedFeatureFeatureName


class DrishtiCompressedFeature(UniversalBaseModel):
    """
    Protocol buffer for storing compressed feature.
    """

    feature_name: typing_extensions.Annotated[
        typing.Optional[DrishtiCompressedFeatureFeatureName],
        FieldMetadata(alias="featureName"),
        pydantic.Field(alias="featureName"),
    ] = None
    in_range_bitstream: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="inRangeBitstream"),
        pydantic.Field(
            alias="inRangeBitstream",
            description="in_range_bitstream is the string produced by range coder, while out_of_range_bitstream corresponds to the overflow stream, which is used whenever a quantized value is out of range. See https://cs.corp.google.com/piper///depot/google3/research/vision/piedpiper/brain/python/layers/entropy_models.py?l=225&cl=234825412",
        ),
    ] = None
    """
    in_range_bitstream is the string produced by range coder, while out_of_range_bitstream corresponds to the overflow stream, which is used whenever a quantized value is out of range. See https://cs.corp.google.com/piper///depot/google3/research/vision/piedpiper/brain/python/layers/entropy_models.py?l=225&cl=234825412
    """

    out_of_range_bitstream: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="outOfRangeBitstream"), pydantic.Field(alias="outOfRangeBitstream")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

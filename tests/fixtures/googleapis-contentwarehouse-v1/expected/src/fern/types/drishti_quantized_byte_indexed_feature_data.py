

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .drishti_feature_extra import DrishtiFeatureExtra


class DrishtiQuantizedByteIndexedFeatureData(UniversalBaseModel):
    """
    Proto message to store quantized indexed feature data.
    """

    extra: typing.Optional[typing.List[DrishtiFeatureExtra]] = pydantic.Field(default=None)
    """
    If extra is present it must be of the same length as value.
    """

    general_extra: typing_extensions.Annotated[
        typing.Optional[DrishtiFeatureExtra], FieldMetadata(alias="generalExtra"), pydantic.Field(alias="generalExtra")
    ] = None
    index: typing.Optional[typing.List[str]] = None
    value: typing.Optional[str] = pydantic.Field(default=None)
    """
    Quantized values for the feature.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

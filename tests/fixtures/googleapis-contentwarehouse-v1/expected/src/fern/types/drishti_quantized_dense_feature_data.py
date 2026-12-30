

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .drishti_feature_extra import DrishtiFeatureExtra


class DrishtiQuantizedDenseFeatureData(UniversalBaseModel):
    extra: typing.Optional[typing.List[DrishtiFeatureExtra]] = pydantic.Field(default=None)
    """
    If extra is present it must be of the same length as value.
    """

    general_extra: typing_extensions.Annotated[
        typing.Optional[DrishtiFeatureExtra], FieldMetadata(alias="generalExtra"), pydantic.Field(alias="generalExtra")
    ] = None
    value: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Quantized Dense data.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

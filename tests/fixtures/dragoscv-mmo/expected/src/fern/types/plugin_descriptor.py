

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .plugin_parameter import PluginParameter


class PluginDescriptor(UniversalBaseModel):
    path: str
    name: str
    manufacturer: str
    format: str
    is_instrument: typing_extensions.Annotated[
        bool, FieldMetadata(alias="isInstrument"), pydantic.Field(alias="isInstrument")
    ]
    is_effect: typing_extensions.Annotated[bool, FieldMetadata(alias="isEffect"), pydantic.Field(alias="isEffect")]
    parameters: typing.List[PluginParameter]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

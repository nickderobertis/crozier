

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class FunctionParameters(UniversalBaseModel):
    distance: typing.Optional[float] = None
    distance_active: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="distanceActive"), pydantic.Field(alias="distanceActive")
    ] = None
    emissivity: typing.Optional[float] = None
    emissivity_active: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="emissivityActive"), pydantic.Field(alias="emissivityActive")
    ] = None
    ambient: typing.Optional[float] = None
    ambient_active: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="ambientActive"), pydantic.Field(alias="ambientActive")
    ] = None
    show_on_trigger: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="showOnTrigger"), pydantic.Field(alias="showOnTrigger")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

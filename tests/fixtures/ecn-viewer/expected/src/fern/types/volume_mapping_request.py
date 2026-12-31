

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VolumeMappingRequest(UniversalBaseModel):
    id: typing.Optional[float] = None
    host_destination: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="hostDestination"), pydantic.Field(alias="hostDestination")
    ] = None
    container_destination: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="containerDestination"), pydantic.Field(alias="containerDestination")
    ] = None
    access_mode: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="accessMode"), pydantic.Field(alias="accessMode")
    ] = None
    type: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

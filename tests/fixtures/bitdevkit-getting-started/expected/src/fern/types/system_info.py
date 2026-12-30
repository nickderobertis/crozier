

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SystemInfo(UniversalBaseModel):
    request: typing.Optional[typing.Dict[str, typing.Any]] = None
    runtime: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    memory: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    configuration: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    custom_metadata: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Optional[str]]],
        FieldMetadata(alias="customMetadata"),
        pydantic.Field(alias="customMetadata"),
    ] = None
    uptime: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

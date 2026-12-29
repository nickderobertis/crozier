

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class PluginInfo(UniversalBaseModel):
    name: typing.Optional[str] = None
    description: typing.Optional[str] = None
    class_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="className"), pydantic.Field(alias="className")
    ] = None
    version: typing.Optional[str] = None
    tag: typing.Optional[str] = None
    id: typing.Optional[str] = None
    exception_message: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="exceptionMessage"), pydantic.Field(alias="exceptionMessage")
    ] = None
    archive_enabled: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="archiveEnabled"), pydantic.Field(alias="archiveEnabled")
    ] = None
    started: typing.Optional[bool] = None
    sender: typing.Optional[bool] = None
    interceptor: typing.Optional[bool] = None
    enabled: typing.Optional[bool] = None
    receiver: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

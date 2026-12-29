

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Client(UniversalBaseModel):
    id: typing.Optional[str] = None
    token: typing.Optional[str] = None
    type: typing.Optional[str] = None
    name: typing.Optional[str] = None
    description: typing.Optional[str] = None
    config_path: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="configPath"), pydantic.Field(alias="configPath")
    ] = None
    auto_update: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="autoUpdate"), pydantic.Field(alias="autoUpdate")
    ] = None
    enabled: typing.Optional[bool] = None
    last_updated: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="lastUpdated"), pydantic.Field(alias="lastUpdated")
    ] = None
    created_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")
    ] = None
    updated_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

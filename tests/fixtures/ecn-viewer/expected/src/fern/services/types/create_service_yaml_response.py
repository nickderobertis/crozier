

import datetime as dt
import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class CreateServiceYamlResponse(UniversalBaseModel):
    id: typing.Optional[float] = None
    name: typing.Optional[str] = None
    type: typing.Optional[str] = None
    resource: typing.Optional[str] = None
    target_port: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="targetPort"), pydantic.Field(alias="targetPort")
    ] = None
    default_bridge: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="defaultBridge"), pydantic.Field(alias="defaultBridge")
    ] = None
    bridge_port: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="bridgePort"), pydantic.Field(alias="bridgePort")
    ] = None
    updated_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt")
    ] = None
    created_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

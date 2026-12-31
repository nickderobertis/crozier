

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class EventRecord(UniversalBaseModel):
    id: int
    timestamp: int
    event_type: typing_extensions.Annotated[str, FieldMetadata(alias="eventType"), pydantic.Field(alias="eventType")]
    endpoint_type: typing_extensions.Annotated[
        str, FieldMetadata(alias="endpointType"), pydantic.Field(alias="endpointType")
    ]
    actor_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="actorId"), pydantic.Field(alias="actorId")
    ] = None
    method: typing.Optional[str] = None
    resource_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="resourceType"), pydantic.Field(alias="resourceType")
    ] = None
    resource_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="resourceId"), pydantic.Field(alias="resourceId")
    ] = None
    endpoint_path: typing_extensions.Annotated[
        str, FieldMetadata(alias="endpointPath"), pydantic.Field(alias="endpointPath")
    ]
    ip_address: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="ipAddress"), pydantic.Field(alias="ipAddress")
    ] = None
    status: str
    status_code: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="statusCode"), pydantic.Field(alias="statusCode")
    ] = None
    status_message: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="statusMessage"), pydantic.Field(alias="statusMessage")
    ] = None
    request_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="requestId"), pydantic.Field(alias="requestId")
    ] = None
    created_at: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")
    ]
    updated_at: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

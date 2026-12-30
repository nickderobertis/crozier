

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Message(UniversalBaseModel):
    interceptor_id: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="interceptorId"), pydantic.Field(alias="interceptorId")
    ] = None
    id: typing.Optional[int] = None
    timestamp: typing.Optional[dt.datetime] = None
    user_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="userId"), pydantic.Field(alias="userId")
    ] = None
    client_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="clientId"), pydantic.Field(alias="clientId")
    ] = None
    source_ip: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="sourceIP"), pydantic.Field(alias="sourceIP")
    ] = None
    server_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="serverName"), pydantic.Field(alias="serverName")
    ] = None
    session_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="sessionId"), pydantic.Field(alias="sessionId")
    ] = None
    message_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="messageId"), pydantic.Field(alias="messageId")
    ] = None
    payload_method: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="payloadMethod"), pydantic.Field(alias="payloadMethod")
    ] = None
    payload_tool_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="payloadToolName"), pydantic.Field(alias="payloadToolName")
    ] = None
    params: typing.Optional[typing.Dict[str, typing.Any]] = None
    result: typing.Optional[typing.Dict[str, typing.Any]] = None
    error: typing.Optional[typing.Dict[str, typing.Any]] = None
    request_action: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="requestAction"), pydantic.Field(alias="requestAction")
    ] = None
    raw_params: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Any]],
        FieldMetadata(alias="rawParams"),
        pydantic.Field(alias="rawParams"),
    ] = None
    response_action: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="responseAction"), pydantic.Field(alias="responseAction")
    ] = None
    raw_result: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Any]],
        FieldMetadata(alias="rawResult"),
        pydantic.Field(alias="rawResult"),
    ] = None
    created_at: typing.Optional[dt.datetime] = None
    updated_at: typing.Optional[dt.datetime] = None
    timestamp_result: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="timestampResult"),
        pydantic.Field(alias="timestampResult", description="Timestamp when the message received a response"),
    ] = None
    """
    Timestamp when the message received a response
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

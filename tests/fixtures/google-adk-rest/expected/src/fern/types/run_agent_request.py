

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .content import Content


class RunAgentRequest(UniversalBaseModel):
    app_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="appName"), pydantic.Field(alias="appName")
    ] = None
    user_id: typing_extensions.Annotated[str, FieldMetadata(alias="userId"), pydantic.Field(alias="userId")]
    session_id: typing_extensions.Annotated[str, FieldMetadata(alias="sessionId"), pydantic.Field(alias="sessionId")]
    new_message: typing_extensions.Annotated[
        typing.Optional[Content], FieldMetadata(alias="newMessage"), pydantic.Field(alias="newMessage")
    ] = None
    streaming: typing.Optional[bool] = None
    state_delta: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Any]],
        FieldMetadata(alias="stateDelta"),
        pydantic.Field(alias="stateDelta"),
    ] = None
    function_call_event_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="functionCallEventId"), pydantic.Field(alias="functionCallEventId")
    ] = None
    invocation_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="invocationId"), pydantic.Field(alias="invocationId")
    ] = None
    custom_metadata: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Any]],
        FieldMetadata(alias="customMetadata"),
        pydantic.Field(alias="customMetadata"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

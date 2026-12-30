

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_supported_protocol_version_message_version_pair import (
    AssistantApiSupportedProtocolVersionMessageVersionPair,
)


class AssistantApiSupportedProtocolVersion(UniversalBaseModel):
    """
    Contains versions of protocol buffer messages. This is the equivalence of a proto3 map, keyed by a protocol buffer message’s name, and the value is the version of this message. e.g. {"assistant.api.core_types.Timer": 2, "assistant.api.core_types.Alarm": 1} See go/assistant-protocol-versioning for more details.
    """

    message_version: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantApiSupportedProtocolVersionMessageVersionPair]],
        FieldMetadata(alias="messageVersion"),
        pydantic.Field(alias="messageVersion"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

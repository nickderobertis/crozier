

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantApiSupportedConversationVersion(UniversalBaseModel):
    """
    The overall Conversation Protocol version. As we make fundamental changes to Conversation protocol that are non-backwards compatible, we will increment the protocol version. By default, all clients will support version 0. All versions are documented at go/conversation-versions.
    """

    supports_conversation_protocol: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="supportsConversationProtocol"),
        pydantic.Field(
            alias="supportsConversationProtocol",
            description="Whether conversation protocol is supported explicitly. If true, SingleDeviceCapabilityChecker::SupportsConversationProtocol will always return true.",
        ),
    ] = None
    """
    Whether conversation protocol is supported explicitly. If true, SingleDeviceCapabilityChecker::SupportsConversationProtocol will always return true.
    """

    version: typing.Optional[int] = pydantic.Field(default=None)
    """
    The supported version number.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

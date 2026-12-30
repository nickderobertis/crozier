

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantApiClientOpPropertiesProviderOpenClientOpProperty(UniversalBaseModel):
    """
    The properties of the provider.OPEN ClientOp. This proto is stored in the SupportedClientOp proto with the key provider.OPEN.
    """

    keeps_conversation_alive_after_opening_app: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="keepsConversationAliveAfterOpeningApp"),
        pydantic.Field(
            alias="keepsConversationAliveAfterOpeningApp",
            description="Whether conversation is kept alive after opening the app. See go/keep-opa-conversation-alive for details.",
        ),
    ] = None
    """
    Whether conversation is kept alive after opening the app. See go/keep-opa-conversation-alive for details.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

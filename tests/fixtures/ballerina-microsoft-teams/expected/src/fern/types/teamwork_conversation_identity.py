

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .teamwork_conversation_identity_conversation_identity_type import (
    TeamworkConversationIdentityConversationIdentityType,
)


class TeamworkConversationIdentity(UniversalBaseModel):
    conversation_identity_type: typing_extensions.Annotated[
        typing.Optional[TeamworkConversationIdentityConversationIdentityType],
        FieldMetadata(alias="conversationIdentityType"),
        pydantic.Field(
            alias="conversationIdentityType",
            description="Type of conversation. The possible values are: team, channel, chat, and unknownFutureValue",
        ),
    ] = None
    """
    Type of conversation. The possible values are: team, channel, chat, and unknownFutureValue
    """

    odata_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="@odata.type"), pydantic.Field(alias="@odata.type")
    ] = None
    display_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="displayName"),
        pydantic.Field(
            alias="displayName",
            description="The display name of the identity.For drive items, the display name might not always be available or up to date. For example, if a user changes their display name the API might show the new value in a future response, but the items associated with the user don't show up as changed when using delta",
        ),
    ] = None
    """
    The display name of the identity.For drive items, the display name might not always be available or up to date. For example, if a user changes their display name the API might show the new value in a future response, but the items associated with the user don't show up as changed when using delta
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique identifier for the identity or actor. For example, in the access reviews decisions API, this property might record the id of the principal, that is, the group, user, or application that's subject to review
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

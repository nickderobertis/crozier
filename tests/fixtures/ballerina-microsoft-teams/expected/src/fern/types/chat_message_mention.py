

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .chat_message_mention_mentioned import ChatMessageMentionMentioned


class ChatMessageMention(UniversalBaseModel):
    mention_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="mentionText"),
        pydantic.Field(
            alias="mentionText",
            description="String used to represent the mention. For example, a user's display name, a team name",
        ),
    ] = None
    """
    String used to represent the mention. For example, a user's display name, a team name
    """

    odata_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="@odata.type"), pydantic.Field(alias="@odata.type")
    ] = None
    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    Index of an entity being mentioned in the specified chatMessage. Matches the {index} value in the corresponding <at id='{index}'> tag in the message body
    """

    mentioned: typing.Optional[ChatMessageMentionMentioned] = pydantic.Field(default=None)
    """
    The entity (user, application, team, channel, or chat) that was @mentioned
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

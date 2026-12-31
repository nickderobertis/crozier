

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .chat_message_reaction_identity_set import ChatMessageReactionIdentitySet


class ChatMessageReaction(UniversalBaseModel):
    reaction_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="reactionType"),
        pydantic.Field(
            alias="reactionType",
            description="The reaction type. Supported values include Unicode characters, custom, and some backward-compatible reaction types, such as like, angry, sad, laugh, heart, and surprised",
        ),
    ] = None
    """
    The reaction type. Supported values include Unicode characters, custom, and some backward-compatible reaction types, such as like, angry, sad, laugh, heart, and surprised
    """

    display_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="displayName"),
        pydantic.Field(alias="displayName", description="The name of the reaction"),
    ] = None
    """
    The name of the reaction
    """

    reaction_content_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="reactionContentUrl"),
        pydantic.Field(alias="reactionContentUrl", description="The hosted content URL for the custom reaction type"),
    ] = None
    """
    The hosted content URL for the custom reaction type
    """

    odata_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="@odata.type"), pydantic.Field(alias="@odata.type")
    ] = None
    created_date_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="createdDateTime"),
        pydantic.Field(
            alias="createdDateTime",
            description="The timestamp type represents date and time information using ISO 8601 format and is always in UTC. For example, midnight UTC on Jan 1, 2014 is 2014-01-01T00:00:00Z",
        ),
    ] = None
    """
    The timestamp type represents date and time information using ISO 8601 format and is always in UTC. For example, midnight UTC on Jan 1, 2014 is 2014-01-01T00:00:00Z
    """

    user: typing.Optional[ChatMessageReactionIdentitySet] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

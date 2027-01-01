

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ConversationMember(UniversalBaseModel):
    display_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="displayName"),
        pydantic.Field(alias="displayName", description="The display name of the user"),
    ] = None
    """
    The display name of the user
    """

    odata_type: typing_extensions.Annotated[
        str, FieldMetadata(alias="@odata.type"), pydantic.Field(alias="@odata.type")
    ]
    roles: typing.Optional[typing.List[typing.Optional[str]]] = pydantic.Field(default=None)
    """
    The roles for that user. This property contains more qualifiers only when relevant - for example, if the member has owner privileges, the roles property contains owner as one of the values. Similarly, if the member is an in-tenant guest, the roles property contains guest as one of the values. A basic member shouldn't have any values specified in the roles property. An Out-of-tenant external member is assigned the owner role
    """

    visible_history_start_date_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="visibleHistoryStartDateTime"),
        pydantic.Field(
            alias="visibleHistoryStartDateTime",
            description="The timestamp denoting how far back a conversation's history is shared with the conversation member. This property is settable only for members of a chat",
        ),
    ] = None
    """
    The timestamp denoting how far back a conversation's history is shared with the conversation member. This property is settable only for members of a chat
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The unique identifier for an entity. Read-only
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

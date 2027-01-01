

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .chat_message_actions import ChatMessageActions
from .chat_message_history_item_reaction import ChatMessageHistoryItemReaction


class ChatMessageHistoryItem(UniversalBaseModel):
    reaction: typing.Optional[ChatMessageHistoryItemReaction] = pydantic.Field(default=None)
    """
    The reaction in the modified message
    """

    odata_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="@odata.type"), pydantic.Field(alias="@odata.type")
    ] = None
    modified_date_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="modifiedDateTime"),
        pydantic.Field(alias="modifiedDateTime", description="The date and time when the message was modified"),
    ] = None
    """
    The date and time when the message was modified
    """

    actions: typing.Optional[ChatMessageActions] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

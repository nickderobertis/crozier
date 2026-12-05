

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .realtime_conversation_item_with_reference_content_item import RealtimeConversationItemWithReferenceContentItem
from .realtime_conversation_item_with_reference_object import RealtimeConversationItemWithReferenceObject
from .realtime_conversation_item_with_reference_role import RealtimeConversationItemWithReferenceRole
from .realtime_conversation_item_with_reference_status import RealtimeConversationItemWithReferenceStatus
from .realtime_conversation_item_with_reference_type import RealtimeConversationItemWithReferenceType


class RealtimeConversationItemWithReference(UniversalBaseModel):
    """
    The item to add to the conversation.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    For an item of type (`message` | `function_call` | `function_call_output`)
    this field allows the client to assign the unique ID of the item. It is
    not required because the server will generate one if not provided.
    
    For an item of type `item_reference`, this field is required and is a
    reference to any item that has previously existed in the conversation.
    """

    type: typing.Optional[RealtimeConversationItemWithReferenceType] = pydantic.Field(default=None)
    """
    The type of the item (`message`, `function_call`, `function_call_output`, `item_reference`).
    """

    object: typing.Optional[RealtimeConversationItemWithReferenceObject] = pydantic.Field(default=None)
    """
    Identifier for the API object being returned - always `realtime.item`.
    """

    status: typing.Optional[RealtimeConversationItemWithReferenceStatus] = pydantic.Field(default=None)
    """
    The status of the item (`completed`, `incomplete`). These have no effect 
    on the conversation, but are accepted for consistency with the 
    `conversation.item.created` event.
    """

    role: typing.Optional[RealtimeConversationItemWithReferenceRole] = pydantic.Field(default=None)
    """
    The role of the message sender (`user`, `assistant`, `system`), only 
    applicable for `message` items.
    """

    content: typing.Optional[typing.List[RealtimeConversationItemWithReferenceContentItem]] = pydantic.Field(
        default=None
    )
    """
    The content of the message, applicable for `message` items. 
    - Message items of role `system` support only `input_text` content
    - Message items of role `user` support `input_text` and `input_audio` 
      content
    - Message items of role `assistant` support `text` content.
    """

    call_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The ID of the function call (for `function_call` and 
    `function_call_output` items). If passed on a `function_call_output` 
    item, the server will check that a `function_call` item with the same 
    ID exists in the conversation history.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the function being called (for `function_call` items).
    """

    arguments: typing.Optional[str] = pydantic.Field(default=None)
    """
    The arguments of the function call (for `function_call` items).
    """

    output: typing.Optional[str] = pydantic.Field(default=None)
    """
    The output of the function call (for `function_call_output` items).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

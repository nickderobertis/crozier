

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .chat_message_out_role import ChatMessageOutRole
from .chunk_out import ChunkOut
from .message_feedback_out import MessageFeedbackOut


class ChatMessageOut(UniversalBaseModel):
    id: str
    role: ChatMessageOutRole
    content: str
    citations: typing.Optional[typing.List[ChunkOut]] = None
    parts: typing.Optional[typing.List[typing.Dict[str, typing.Any]]] = pydantic.Field(default=None)
    """
    The turn as the browser drew it -- a `MessagePart[]`, the shape in UI/src/lib/chat/types.ts. `content` is the same turn flattened for the model and stays the authority for replay; this is what lets a restored conversation show the table that was attached to a question rather than a bracketed note about it. Typed as `dict` on purpose: the part union belongs to the renderer, and mirroring five variants here would be a second definition to keep in step. A row written before this field existed comes back with a single text part rebuilt from `content`.
    """

    created_at: dt.datetime
    feedback: typing.Optional[MessageFeedbackOut] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

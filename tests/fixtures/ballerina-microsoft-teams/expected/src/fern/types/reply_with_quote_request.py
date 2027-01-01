

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .reply_with_quote_request_reply_message import ReplyWithQuoteRequestReplyMessage


class ReplyWithQuoteRequest(UniversalBaseModel):
    reply_message: typing_extensions.Annotated[
        typing.Optional[ReplyWithQuoteRequestReplyMessage],
        FieldMetadata(alias="replyMessage"),
        pydantic.Field(alias="replyMessage"),
    ] = None
    message_ids: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="messageIds"), pydantic.Field(alias="messageIds")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

from .chat_message import ChatMessage

ReplyWithQuoteRequestReplyMessage = typing.Union[ChatMessage, typing.Optional[typing.Dict[str, typing.Any]]]

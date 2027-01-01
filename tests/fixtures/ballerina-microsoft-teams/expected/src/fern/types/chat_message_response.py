

import typing

from .chat_message import ChatMessage
from .empty_response import EmptyResponse

ChatMessageResponse = typing.Union[ChatMessage, typing.Optional[EmptyResponse]]

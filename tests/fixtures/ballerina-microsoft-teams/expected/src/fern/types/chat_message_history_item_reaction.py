

import typing

from .chat_message_reaction import ChatMessageReaction

ChatMessageHistoryItemReaction = typing.Union[ChatMessageReaction, typing.Optional[typing.Dict[str, typing.Any]]]

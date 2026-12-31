

import typing

from .chat_message_from_identity_set import ChatMessageFromIdentitySet

ChatMessageFrom = typing.Union[ChatMessageFromIdentitySet, typing.Optional[typing.Dict[str, typing.Any]]]

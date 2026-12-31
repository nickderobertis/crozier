

import typing

from .chat_message_mentioned_identity_set import ChatMessageMentionedIdentitySet

ChatMessageMentionMentioned = typing.Union[
    ChatMessageMentionedIdentitySet, typing.Optional[typing.Dict[str, typing.Any]]
]

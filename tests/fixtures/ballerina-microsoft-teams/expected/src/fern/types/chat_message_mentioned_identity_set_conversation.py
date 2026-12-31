

import typing

from .teamwork_conversation_identity import TeamworkConversationIdentity

ChatMessageMentionedIdentitySetConversation = typing.Union[
    TeamworkConversationIdentity, typing.Optional[typing.Dict[str, typing.Any]]
]

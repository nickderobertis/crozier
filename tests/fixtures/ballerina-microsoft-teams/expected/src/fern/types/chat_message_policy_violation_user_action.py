

import typing

from .chat_message_policy_violation_user_action_types import ChatMessagePolicyViolationUserActionTypes

ChatMessagePolicyViolationUserAction = typing.Union[
    ChatMessagePolicyViolationUserActionTypes, typing.Optional[typing.Dict[str, typing.Any]]
]

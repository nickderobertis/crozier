

import typing

from .chat_message_policy_violation_dlp_action_types import ChatMessagePolicyViolationDlpActionTypes

ChatMessagePolicyViolationDlpAction = typing.Union[
    ChatMessagePolicyViolationDlpActionTypes, typing.Optional[typing.Dict[str, typing.Any]]
]

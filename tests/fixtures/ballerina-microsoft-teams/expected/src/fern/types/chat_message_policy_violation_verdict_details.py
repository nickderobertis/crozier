

import typing

from .chat_message_policy_violation_verdict_details_types import ChatMessagePolicyViolationVerdictDetailsTypes

ChatMessagePolicyViolationVerdictDetails = typing.Union[
    ChatMessagePolicyViolationVerdictDetailsTypes, typing.Optional[typing.Dict[str, typing.Any]]
]

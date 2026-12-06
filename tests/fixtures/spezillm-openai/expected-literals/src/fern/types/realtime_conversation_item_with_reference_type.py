

import typing

RealtimeConversationItemWithReferenceType = typing.Union[
    typing.Literal["message", "function_call", "function_call_output"], typing.Any
]

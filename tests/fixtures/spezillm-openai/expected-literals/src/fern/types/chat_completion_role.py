

import typing

ChatCompletionRole = typing.Union[
    typing.Literal["developer", "system", "user", "assistant", "tool", "function"], typing.Any
]

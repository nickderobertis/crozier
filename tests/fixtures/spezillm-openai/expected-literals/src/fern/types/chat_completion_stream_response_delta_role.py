

import typing

ChatCompletionStreamResponseDeltaRole = typing.Union[
    typing.Literal["developer", "system", "user", "assistant", "tool"], typing.Any
]

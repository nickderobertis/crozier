

import typing

BatchCompletionsJobStatus = typing.Union[
    typing.Literal["queued", "running", "completed", "failed", "cancelled", "unknown"], typing.Any
]

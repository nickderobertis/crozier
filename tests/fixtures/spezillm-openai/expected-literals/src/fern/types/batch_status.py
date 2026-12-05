

import typing

BatchStatus = typing.Union[
    typing.Literal[
        "validating", "failed", "in_progress", "finalizing", "completed", "expired", "cancelling", "cancelled"
    ],
    typing.Any,
]

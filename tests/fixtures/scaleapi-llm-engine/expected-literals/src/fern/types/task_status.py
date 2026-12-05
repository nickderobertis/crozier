

import typing

TaskStatus = typing.Union[
    typing.Literal["PENDING", "STARTED", "SUCCESS", "FAILURE", "TIMEOUT", "UNDEFINED"], typing.Any
]

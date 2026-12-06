

import typing

BatchJobStatus = typing.Union[
    typing.Literal["PENDING", "RUNNING", "SUCCESS", "FAILURE", "CANCELLED", "UNDEFINED", "TIMEOUT"], typing.Any
]



import typing

ModelEndpointStatus = typing.Union[
    typing.Literal["READY", "UPDATE_PENDING", "UPDATE_IN_PROGRESS", "UPDATE_FAILED", "DELETE_IN_PROGRESS"], typing.Any
]

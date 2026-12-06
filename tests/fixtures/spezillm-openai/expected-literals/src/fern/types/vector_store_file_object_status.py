

import typing

VectorStoreFileObjectStatus = typing.Union[
    typing.Literal["in_progress", "completed", "cancelled", "failed"], typing.Any
]

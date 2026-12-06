

import typing

VectorStoreFileBatchObjectStatus = typing.Union[
    typing.Literal["in_progress", "completed", "cancelled", "failed"], typing.Any
]

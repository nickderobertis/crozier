

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .worker_file_entry_kind import WorkerFileEntryKind


class WorkerFileEntry(UniversalBaseModel):
    kind: WorkerFileEntryKind
    modified_unix_ms: int
    relative_path: str
    size: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

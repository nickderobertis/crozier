

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .worker_file_entry import WorkerFileEntry
from .worker_file_list_data_root import WorkerFileListDataRoot


class WorkerFileListData(UniversalBaseModel):
    entries: typing.List[WorkerFileEntry]
    path: str
    root: WorkerFileListDataRoot
    truncated: bool

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

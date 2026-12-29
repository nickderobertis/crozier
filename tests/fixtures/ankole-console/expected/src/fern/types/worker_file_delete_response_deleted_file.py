

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .worker_file_delete_response_deleted_file_root import WorkerFileDeleteResponseDeletedFileRoot


class WorkerFileDeleteResponseDeletedFile(UniversalBaseModel):
    deleted: bool
    relative_path: str
    root: WorkerFileDeleteResponseDeletedFileRoot

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

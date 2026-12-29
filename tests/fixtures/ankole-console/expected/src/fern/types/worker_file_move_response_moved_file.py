

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .worker_file_move_response_moved_file_root import WorkerFileMoveResponseMovedFileRoot


class WorkerFileMoveResponseMovedFile(UniversalBaseModel):
    from_relative_path: str
    moved: bool
    root: WorkerFileMoveResponseMovedFileRoot
    to_relative_path: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

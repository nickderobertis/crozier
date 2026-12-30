

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .worker_file_move_response_moved_file import WorkerFileMoveResponseMovedFile


class WorkerFileMoveResponse(UniversalBaseModel):
    moved_file: WorkerFileMoveResponseMovedFile

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

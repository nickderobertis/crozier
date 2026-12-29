

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .snapshot_file_diff_status import SnapshotFileDiffStatus


class SnapshotFileDiff(UniversalBaseModel):
    file: str
    patch: str
    additions: float
    deletions: float
    status: typing.Optional[SnapshotFileDiffStatus] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

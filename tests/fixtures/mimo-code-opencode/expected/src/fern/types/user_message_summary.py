

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .snapshot_file_diff import SnapshotFileDiff


class UserMessageSummary(UniversalBaseModel):
    title: typing.Optional[str] = None
    body: typing.Optional[str] = None
    diffs: typing.List[SnapshotFileDiff]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

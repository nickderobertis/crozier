

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .vcs_file_diff_status import VcsFileDiffStatus


class VcsFileDiff(UniversalBaseModel):
    file: str
    patch: str
    additions: float
    deletions: float
    status: typing.Optional[VcsFileDiffStatus] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

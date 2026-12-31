

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .vcs_provider_enum import VcsProviderEnum


class CodeReferenceDetail(UniversalBaseModel):
    file_path: str
    line_number: int
    scanned_at: dt.datetime
    vcs_provider: VcsProviderEnum
    repository_url: str
    revision: str
    permalink: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

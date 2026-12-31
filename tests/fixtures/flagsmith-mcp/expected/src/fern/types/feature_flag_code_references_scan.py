

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .code_reference_submit import CodeReferenceSubmit


class FeatureFlagCodeReferencesScan(UniversalBaseModel):
    created_at: typing.Optional[dt.datetime] = None
    repository_url: str
    project: typing.Optional[int] = None
    revision: str
    code_references: typing.List[CodeReferenceSubmit]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

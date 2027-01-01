

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PatchedReleasePipeline(UniversalBaseModel):
    id: typing.Optional[int] = None
    name: typing.Optional[str] = None
    project: typing.Optional[int] = None
    description: typing.Optional[str] = None
    stages_count: typing.Optional[int] = None
    published_at: typing.Optional[dt.datetime] = None
    published_by: typing.Optional[int] = None
    features: typing.Optional[typing.List[int]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

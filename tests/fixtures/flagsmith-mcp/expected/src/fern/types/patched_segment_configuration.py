

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .base_url_enum import BaseUrlEnum


class PatchedSegmentConfiguration(UniversalBaseModel):
    id: typing.Optional[int] = None
    api_key: typing.Optional[str] = None
    base_url: typing.Optional[BaseUrlEnum] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

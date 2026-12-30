

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AnalyzeOptionsMetaFields(UniversalBaseModel):
    tags: typing.Optional[bool] = None
    artwork: typing.Optional[bool] = None
    lyrics: typing.Optional[bool] = None
    bpm: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

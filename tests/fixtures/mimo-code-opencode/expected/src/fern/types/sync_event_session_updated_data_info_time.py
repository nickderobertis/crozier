

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SyncEventSessionUpdatedDataInfoTime(UniversalBaseModel):
    created: typing.Optional[float] = None
    updated: typing.Optional[float] = None
    compacting: typing.Optional[float] = None
    archived: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

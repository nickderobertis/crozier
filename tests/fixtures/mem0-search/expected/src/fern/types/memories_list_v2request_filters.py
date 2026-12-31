

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class MemoriesListV2RequestFilters(UniversalBaseModel):
    user_id: typing.Optional[str] = None
    agent_id: typing.Optional[str] = None
    app_id: typing.Optional[str] = None
    run_id: typing.Optional[str] = None
    created_at: typing.Optional[dt.datetime] = None
    updated_at: typing.Optional[dt.datetime] = None
    categories: typing.Optional[typing.List[str]] = None
    metadata: typing.Optional[typing.Dict[str, typing.Any]] = None
    keywords: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

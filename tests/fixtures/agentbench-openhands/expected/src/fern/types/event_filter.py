

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class EventFilter(UniversalBaseModel):
    exclude_hidden: typing.Optional[bool] = None
    query: typing.Optional[str] = None
    include_types: typing.Optional[typing.List[typing.Any]] = None
    exclude_types: typing.Optional[typing.List[typing.Any]] = None
    source: typing.Optional[str] = None
    start_date: typing.Optional[str] = None
    end_date: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

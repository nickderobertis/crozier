

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .aggregate_response_data_item import AggregateResponseDataItem
from .aggregate_response_query import AggregateResponseQuery


class AggregateResponse(UniversalBaseModel):
    data: typing.Optional[typing.List[AggregateResponseDataItem]] = None
    query: typing.Optional[AggregateResponseQuery] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

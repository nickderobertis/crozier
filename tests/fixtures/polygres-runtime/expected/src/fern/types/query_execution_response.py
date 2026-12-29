

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .query_execution_result import QueryExecutionResult
from .ranked_collection import RankedCollection


class QueryExecutionResponse(UniversalBaseModel):
    collection: RankedCollection
    request_id: str
    results: typing.List[QueryExecutionResult]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

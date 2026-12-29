

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .query_explain_row import QueryExplainRow
from .ranked_collection import RankedCollection


class QueryExplainResponse(UniversalBaseModel):
    collection: RankedCollection
    request_id: str
    rows: typing.List[QueryExplainRow]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

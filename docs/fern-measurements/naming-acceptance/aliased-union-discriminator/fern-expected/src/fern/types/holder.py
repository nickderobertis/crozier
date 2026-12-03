

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .box import Box
from .query_response import QueryResponse


class Holder(UniversalBaseModel):
    shape: QueryResponse
    shapes: typing.List[QueryResponse]
    catalog: typing.Dict[str, QueryResponse]
    spare: typing.Optional[QueryResponse] = None
    box: Box

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

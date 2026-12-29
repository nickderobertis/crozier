

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class IndexMemoryEstimateRow(UniversalBaseModel):
    access_method: str
    dimensions: int
    estimated_rows: int
    index_name: str
    index_schema: str
    link_bytes: int
    status: str
    table_name: str
    table_schema: str
    total_bytes: int
    vector_bytes: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PgContextVectorMetadata(UniversalBaseModel):
    collection_name: str
    dimensions: int
    hnsw_options: typing.Dict[str, typing.Any]
    metric: str
    quantization_options: typing.Dict[str, typing.Any]
    status: str
    table_name: str
    table_schema: str
    vector_column: str
    vector_name: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

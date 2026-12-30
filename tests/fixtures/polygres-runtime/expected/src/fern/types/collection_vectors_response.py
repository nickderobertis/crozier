

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .pg_context_vector_metadata import PgContextVectorMetadata


class CollectionVectorsResponse(UniversalBaseModel):
    collection_name: str
    request_id: str
    vectors: typing.List[PgContextVectorMetadata]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

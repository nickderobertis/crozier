

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .hash import Hash
from .query_hash_query_type import QueryHashQueryType


class QueryHash(UniversalBaseModel):
    query_type: typing_extensions.Annotated[
        typing.Optional[QueryHashQueryType], FieldMetadata(alias="queryType"), pydantic.Field(alias="queryType")
    ] = None
    hash: typing.Optional[Hash] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

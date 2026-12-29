

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .query_delegate_query_type import QueryDelegateQueryType
from .url import Url


class QueryDelegate(UniversalBaseModel):
    query_type: typing_extensions.Annotated[
        QueryDelegateQueryType, FieldMetadata(alias="queryType"), pydantic.Field(alias="queryType")
    ]
    delegate: typing.Optional[Url] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

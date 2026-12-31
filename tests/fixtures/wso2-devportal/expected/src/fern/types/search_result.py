

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .search_result_type import SearchResultType


class SearchResult(UniversalBaseModel):
    id: typing.Optional[str] = None
    name: str
    type: typing.Optional[SearchResultType] = None
    transport_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="transportType"),
        pydantic.Field(alias="transportType", description="Accepted values are HTTP, WS, SOAPTOREST, GRAPHQL"),
    ] = None
    """
    Accepted values are HTTP, WS, SOAPTOREST, GRAPHQL
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

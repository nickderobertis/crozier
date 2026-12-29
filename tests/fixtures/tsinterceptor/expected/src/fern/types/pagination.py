

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .pagination_sort import PaginationSort


class Pagination(UniversalBaseModel):
    total: typing.Optional[int] = None
    remaining: typing.Optional[int] = None
    has_more: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="hasMore"), pydantic.Field(alias="hasMore")
    ] = None
    next_cursor: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="nextCursor"), pydantic.Field(alias="nextCursor")
    ] = None
    limit: typing.Optional[int] = None
    sort: typing.Optional[PaginationSort] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .get_all_companies_dto_schema import GetAllCompaniesDtoSchema


class PaginationResponseSchema(UniversalBaseModel):
    data: typing.Optional[typing.List[GetAllCompaniesDtoSchema]] = None
    current_page: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="currentPage"), pydantic.Field(alias="currentPage")
    ] = None
    total_pages: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="totalPages"), pydantic.Field(alias="totalPages")
    ] = None
    total_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="totalCount"), pydantic.Field(alias="totalCount")
    ] = None
    page_size: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="pageSize"), pydantic.Field(alias="pageSize")
    ] = None
    has_previous_page: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="hasPreviousPage"), pydantic.Field(alias="hasPreviousPage")
    ] = None
    has_next_page: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="hasNextPage"), pydantic.Field(alias="hasNextPage")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

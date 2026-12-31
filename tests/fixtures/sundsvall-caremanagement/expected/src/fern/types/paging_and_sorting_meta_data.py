

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .direction import Direction


class PagingAndSortingMetaData(UniversalBaseModel):
    """
    PagingAndSortingMetaData model
    """

    page: typing.Optional[int] = pydantic.Field(default=None)
    """
    Current page
    """

    limit: typing.Optional[int] = pydantic.Field(default=None)
    """
    Displayed objects per page
    """

    count: typing.Optional[int] = pydantic.Field(default=None)
    """
    Displayed objects on current page
    """

    total_records: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="totalRecords"),
        pydantic.Field(alias="totalRecords", description="Total amount of hits based on provided search parameters"),
    ] = None
    """
    Total amount of hits based on provided search parameters
    """

    total_pages: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="totalPages"),
        pydantic.Field(alias="totalPages", description="Total amount of pages based on provided search parameters"),
    ] = None
    """
    Total amount of pages based on provided search parameters
    """

    sort_by: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="sortBy"), pydantic.Field(alias="sortBy")
    ] = None
    sort_direction: typing_extensions.Annotated[
        typing.Optional[Direction],
        FieldMetadata(alias="sortDirection"),
        pydantic.Field(alias="sortDirection", description="The sort order direction"),
    ] = None
    """
    The sort order direction
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

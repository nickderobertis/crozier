

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class ClientsListResponseDataPagination(UniversalBaseModel):
    """
    Pagination metadata
    """

    page: float = pydantic.Field()
    """
    Current page number
    """

    limit: float = pydantic.Field()
    """
    Number of items per page
    """

    total: float = pydantic.Field()
    """
    Total number of items
    """

    total_pages: typing_extensions.Annotated[
        float,
        FieldMetadata(alias="totalPages"),
        pydantic.Field(alias="totalPages", description="Total number of pages"),
    ]
    """
    Total number of pages
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

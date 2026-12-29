

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PaginationMeta(UniversalBaseModel):
    """
    Pagination metadata.
    """

    page: int = pydantic.Field()
    """
    Current page number
    """

    limit: int = pydantic.Field()
    """
    Items per page
    """

    total: int = pydantic.Field()
    """
    Total number of items
    """

    total_pages: int = pydantic.Field()
    """
    Total number of pages
    """

    has_next: bool = pydantic.Field()
    """
    Whether there is a next page
    """

    has_prev: bool = pydantic.Field()
    """
    Whether there is a previous page
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

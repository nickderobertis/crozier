

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .seek_pagination_dir import SeekPaginationDir


class SeekPagination(UniversalBaseModel):
    """
    Cursor-based pagination metadata for list responses.
    """

    order_by: typing.Optional[str] = pydantic.Field(default=None)
    """
    The field being sorted on.
    """

    dir: typing.Optional[SeekPaginationDir] = pydantic.Field(default=None)
    """
    Sort direction.
    """

    limit: typing.Optional[int] = pydantic.Field(default=None)
    """
    Page size limit.
    """

    next: typing.Optional[str] = pydantic.Field(default=None)
    """
    Cursor for the next page of results. Null if no more results.
    """

    prev: typing.Optional[str] = pydantic.Field(default=None)
    """
    Cursor for the previous page of results. Null if on first page.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

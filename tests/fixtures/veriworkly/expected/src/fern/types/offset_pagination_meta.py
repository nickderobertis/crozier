

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .offset_pagination_meta_pagination import OffsetPaginationMetaPagination


class OffsetPaginationMeta(UniversalBaseModel):
    """
    Offset-pagination metadata returned alongside `items` by every paginated list endpoint.
    Requests may use either `page`/`pageSize` or `limit`/`offset`; the response always echoes both
    views of the same window.
    """

    total: int = pydantic.Field()
    """
    Total number of matching records, ignoring the current window.
    """

    limit: int
    offset: int
    page: int = pydantic.Field()
    """
    1-based page index for the current window.
    """

    page_size: typing_extensions.Annotated[
        int, FieldMetadata(alias="pageSize"), pydantic.Field(alias="pageSize", description="Always equal to `limit`.")
    ]
    """
    Always equal to `limit`.
    """

    total_pages: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="totalPages"),
        pydantic.Field(alias="totalPages", description="At least 1, even when `total` is 0."),
    ]
    """
    At least 1, even when `total` is 0.
    """

    has_more: typing_extensions.Annotated[bool, FieldMetadata(alias="hasMore"), pydantic.Field(alias="hasMore")]
    pagination: OffsetPaginationMetaPagination

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

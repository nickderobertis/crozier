

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Pagination(UniversalBaseModel):
    """
    Standard pagination header information returned by paginated API endpoints.
    """

    limit: int = pydantic.Field()
    """
    The number of items per page.
    """

    current_page: int = pydantic.Field()
    """
    The current page number.
    """

    total_pages: int = pydantic.Field()
    """
    The total number of pages available.
    """

    total_count: int = pydantic.Field()
    """
    The total number of items available across all pages.
    """

    link: str = pydantic.Field()
    """
    A string containing link relations for pagination, conforming to RFC 5988 (Web Linking). Typically includes links for "first", "last", "prev", and "next" pages.
    """

    total_ips_expected: typing.Optional[int] = pydantic.Field(default=None)
    """
    (Optional) The total number of individual IP addresses expected within the scope of the query, if applicable (e.g., for CIDR expansion).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .page_items_item import PageItemsItem


class Page(UniversalBaseModel):
    """
    Represents a page with results returned by query operation. Check [pagination](https://developers.callfire.com/docs.html#pagination) page for more information about pagination in CallFire API.
    """

    items: typing.Optional[typing.List[PageItemsItem]] = pydantic.Field(default=None)
    """
    A list of returned items
    """

    limit: typing.Optional[int] = pydantic.Field(default=None)
    """
    A maximum number of returned items. If items.size() < limit assume no more items
    """

    offset: typing.Optional[int] = pydantic.Field(default=None)
    """
    An offset from a start of paging source
    """

    total_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="totalCount"),
        pydantic.Field(alias="totalCount", description="Total count of available results. -1 if unknown"),
    ] = None
    """
    Total count of available results. -1 if unknown
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

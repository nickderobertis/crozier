

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .batch_item_detail import BatchItemDetail


class BatchItemListResponse(UniversalBaseModel):
    """
    Paginated response containing batch job item details.
    """

    items: typing.Optional[typing.List[BatchItemDetail]] = pydantic.Field(default=None)
    """
    List of item details
    """

    next_page_token: typing.Optional[str] = pydantic.Field(default=None)
    """
    A token, which can be sent as page_token to retrieve the next page. If this field is omitted, there are no subsequent pages.
    """

    total_size: typing.Optional[int] = pydantic.Field(default=None)
    """
    The total number of items available. This is only populated when specifically requested. The value may be an estimate and can be used for display purposes only.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

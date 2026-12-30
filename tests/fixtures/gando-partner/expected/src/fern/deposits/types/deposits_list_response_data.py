

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .deposits_list_response_data_counts import DepositsListResponseDataCounts
from .deposits_list_response_data_items_item import DepositsListResponseDataItemsItem


class DepositsListResponseData(UniversalBaseModel):
    items: typing.List[DepositsListResponseDataItemsItem] = pydantic.Field()
    """
    Deposits for the current page
    """

    total: int = pydantic.Field()
    """
    Total deposits matching filters
    """

    counts: typing.Optional[DepositsListResponseDataCounts] = pydantic.Field(default=None)
    """
    Present only when `include_counts=true` and `account_id` is set
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

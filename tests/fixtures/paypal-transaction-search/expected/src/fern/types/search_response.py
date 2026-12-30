

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .date_time import DateTime
from .link_description_list import LinkDescriptionList
from .transaction_detail_list import TransactionDetailList


class SearchResponse(UniversalBaseModel):
    """
    The search response information.
    """

    transaction_details: typing.Optional[TransactionDetailList] = None
    account_number: typing.Optional[str] = pydantic.Field(default=None)
    """
    The merchant account number.
    """

    start_date: typing.Optional[DateTime] = pydantic.Field(default=None)
    """
    The start date and time, in [Internet date and time format](https://tools.ietf.org/html/rfc3339#section-5.6).
    """

    end_date: typing.Optional[DateTime] = pydantic.Field(default=None)
    """
    The end date and time or the last date when the data can be served, in [Internet date and time format](https://tools.ietf.org/html/rfc3339#section-5.6).
    """

    last_refreshed_datetime: typing.Optional[DateTime] = pydantic.Field(default=None)
    """
    The date and time when the data was last refreshed, in [Internet date and time format](https://tools.ietf.org/html/rfc3339#section-5.6).
    """

    page: typing.Optional[int] = pydantic.Field(default=None)
    """
    A zero-relative index of transactions.
    """

    total_items: typing.Optional[int] = pydantic.Field(default=None)
    """
    The total number of transactions as an integer beginning with the specified `page` in the full result and not just in this response.
    """

    total_pages: typing.Optional[int] = pydantic.Field(default=None)
    """
    The total number of pages, as an `integer`, when the `total_items` is divided into pages of the specified `page_size`.
    """

    links: typing.Optional[LinkDescriptionList] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

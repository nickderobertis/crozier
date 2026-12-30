

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .product_usage_product_name import ProductUsageProductName


class ProductUsage(UniversalBaseModel):
    allocation_term_in_months: typing.Optional[int] = pydantic.Field(default=None)
    """
    The current allocation term length in months. The allocation term is the time between the `start_time` and the `end_time`. For example the `usage` for an account with an `allocation_term_in_months` of 6 has started accumulating on the `start_time` and will reset to 0 at `end_time` (6 months later)
    """

    end_time: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The end date of the current allocation term period. For monthly paying accounts, the current allocation term period means the current billing month
    """

    last_update_time: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The last time that the `unit_of_measurement` count was updated
    """

    overage_cents_per_visitor: typing.Optional[float] = pydantic.Field(default=None)
    """
    (optional) The cost in cents for every visitor when the number of `unit_of_measurement` has exceeded the `usage_allowance`. This value is only set for accounts with a limited `usage_allowance`
    """

    product_name: typing.Optional[ProductUsageProductName] = pydantic.Field(default=None)
    """
    The product name
    """

    projects: typing.Optional[typing.Dict[str, int]] = pydantic.Field(default=None)
    """
    Key-value map of `usage` per project under this account and this product. Keys are project IDs, values are `usage` numbers. Only available for the Impressions metrics, otherwise omitted.
    """

    start_time: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The start date of the current allocation term period. For monthly paying accounts, the current allocation term period means the current billing month
    """

    usage: typing.Optional[int] = pydantic.Field(default=None)
    """
    The total `usage` in the `unit_of_measurement` within the current allocation term
    """

    usage_allowance: typing.Optional[int] = pydantic.Field(default=None)
    """
    (optional) The total `usage` allowed in the `unit_of_measurement` for the current allocation term. This value is only set for accounts with a limited `usage_allowance`
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

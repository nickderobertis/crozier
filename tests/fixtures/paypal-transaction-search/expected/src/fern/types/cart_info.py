

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .item_detail_list import ItemDetailList


class CartInfo(UniversalBaseModel):
    """
    The cart information.
    """

    item_details: typing.Optional[ItemDetailList] = None
    tax_inclusive: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Indicates whether the item amount or the shipping amount already includes tax.
    """

    paypal_invoice_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The ID of the invoice. Appears for only PayPal-generated invoices.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

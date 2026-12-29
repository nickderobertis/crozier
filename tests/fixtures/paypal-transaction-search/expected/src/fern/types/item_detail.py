

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .checkout_option_list import CheckoutOptionList
from .item_detail_tax_amount_list import ItemDetailTaxAmountList
from .money import Money
from .percentage import Percentage


class ItemDetail(UniversalBaseModel):
    """
    The item details.
    """

    item_code: typing.Optional[str] = pydantic.Field(default=None)
    """
    An item code that identifies a merchant's goods or service.
    """

    item_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The item name.
    """

    item_description: typing.Optional[str] = pydantic.Field(default=None)
    """
    The item description.
    """

    item_options: typing.Optional[str] = pydantic.Field(default=None)
    """
    The item options. Describes option choices on the purchase of the item in some detail.
    """

    item_quantity: typing.Optional[str] = pydantic.Field(default=None)
    """
    The number of purchased units of goods or a service.
    """

    item_unit_price: typing.Optional[Money] = pydantic.Field(default=None)
    """
    The cost for each instance of goods or a service.
    """

    item_amount: typing.Optional[Money] = pydantic.Field(default=None)
    """
    The amount of the payment for the item.
    """

    discount_amount: typing.Optional[Money] = pydantic.Field(default=None)
    """
    The reduction in price associated with goods or a service.
    """

    adjustment_amount: typing.Optional[Money] = pydantic.Field(default=None)
    """
    An increment or decrement to a purchase amount.
    """

    gift_wrap_amount: typing.Optional[Money] = pydantic.Field(default=None)
    """
    The amount of money charged for gift wrapping an item.
    """

    tax_percentage: typing.Optional[Percentage] = pydantic.Field(default=None)
    """
    A rate, expressed in hundreds, that is used to calculate a levy for the purchase of goods or services.
    """

    tax_amounts: typing.Optional[ItemDetailTaxAmountList] = None
    basic_shipping_amount: typing.Optional[Money] = pydantic.Field(default=None)
    """
    The delivery cost.
    """

    extra_shipping_amount: typing.Optional[Money] = pydantic.Field(default=None)
    """
    The cost for expedited delivery of the goods.
    """

    handling_amount: typing.Optional[Money] = pydantic.Field(default=None)
    """
    A charge for processing the purchase of goods or services.
    """

    insurance_amount: typing.Optional[Money] = pydantic.Field(default=None)
    """
    A charge for guaranteeing the quality of a product or delivery of a product.
    """

    total_item_amount: typing.Optional[Money] = pydantic.Field(default=None)
    """
    The sum of all factors, item cost, discounts, tax, shipping, and so on, that goes into the cost of an item.
    """

    invoice_number: typing.Optional[str] = pydantic.Field(default=None)
    """
    The invoice number. An alphanumeric string that identifies a billing for a merchant.
    """

    checkout_options: typing.Optional[CheckoutOptionList] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

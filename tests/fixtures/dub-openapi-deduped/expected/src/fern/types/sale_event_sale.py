

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .sale_event_sale_payment_processor import SaleEventSalePaymentProcessor


class SaleEventSale(UniversalBaseModel):
    amount: int = pydantic.Field()
    """
    The amount of the sale. Should be passed in cents.
    """

    invoice_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="invoiceId"),
        pydantic.Field(alias="invoiceId", description="The invoice ID of the sale."),
    ] = None
    """
    The invoice ID of the sale.
    """

    payment_processor: typing_extensions.Annotated[
        SaleEventSalePaymentProcessor,
        FieldMetadata(alias="paymentProcessor"),
        pydantic.Field(alias="paymentProcessor", description="The payment processor via which the sale was made."),
    ]
    """
    The payment processor via which the sale was made.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

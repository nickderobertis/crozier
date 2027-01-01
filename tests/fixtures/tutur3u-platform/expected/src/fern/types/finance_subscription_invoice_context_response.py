

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .finance_subscription_invoice_context_response_latest_invoices_item import (
    FinanceSubscriptionInvoiceContextResponseLatestInvoicesItem,
)


class FinanceSubscriptionInvoiceContextResponse(UniversalBaseModel):
    attendance: typing.List[typing.Dict[str, typing.Any]]
    latest_invoices: typing_extensions.Annotated[
        typing.List[FinanceSubscriptionInvoiceContextResponseLatestInvoicesItem],
        FieldMetadata(alias="latestInvoices"),
        pydantic.Field(alias="latestInvoices"),
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

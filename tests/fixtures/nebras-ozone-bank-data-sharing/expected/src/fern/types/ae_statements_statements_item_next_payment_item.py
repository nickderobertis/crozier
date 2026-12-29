

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_active_or_historic_currency_and_amount0 import AeActiveOrHistoricCurrencyAndAmount0
from .ae_statements_statements_item_next_payment_item_type import AeStatementsStatementsItemNextPaymentItemType


class AeStatementsStatementsItemNextPaymentItem(UniversalBaseModel):
    date: typing_extensions.Annotated[
        dt.date, FieldMetadata(alias="Date"), pydantic.Field(alias="Date", description="Payment due date")
    ]
    """
    Payment due date
    """

    amount: typing_extensions.Annotated[
        AeActiveOrHistoricCurrencyAndAmount0, FieldMetadata(alias="Amount"), pydantic.Field(alias="Amount")
    ]
    type: typing_extensions.Annotated[
        typing.Optional[AeStatementsStatementsItemNextPaymentItemType],
        FieldMetadata(alias="Type"),
        pydantic.Field(alias="Type", description="Type of payment - minimum, scheduled, estimated, or other"),
    ] = None
    """
    Type of payment - minimum, scheduled, estimated, or other
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

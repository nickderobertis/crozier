

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_amount_and_currency import AeAmountAndCurrency
from .ae_requested_execution_date import AeRequestedExecutionDate


class AeServiceInitiationFutureDatedPayment(UniversalBaseModel):
    """
    A single payment consent that MUST be used for a single payment executed by the LFI on a future date. This payment consent will be authorized by the User during the payment journey, and the payment will be executed by the TPP immediately.
    **Support for Single Future-Dated Payments warehoused at the LFI is removed at v2.1 of the standards.** **This property is therefore deprecated, and the Schema Object is retained to provide compatibility with** **existing consent resources.**
    """

    amount: typing_extensions.Annotated[
        AeAmountAndCurrency, FieldMetadata(alias="Amount"), pydantic.Field(alias="Amount")
    ]
    requested_execution_date: typing_extensions.Annotated[
        AeRequestedExecutionDate,
        FieldMetadata(alias="RequestedExecutionDate"),
        pydantic.Field(alias="RequestedExecutionDate"),
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

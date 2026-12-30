

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_amount_and_currency import AeAmountAndCurrency
from .ae_requested_execution_date import AeRequestedExecutionDate


class AeServiceInitiationSinglePayment_SingleInstantPayment(UniversalBaseModel):
    """
    A Consent definition for defining Single Payments
    """

    type: typing_extensions.Annotated[
        typing.Literal["SingleInstantPayment"], FieldMetadata(alias="Type"), pydantic.Field(alias="Type")
    ] = "SingleInstantPayment"
    amount: typing_extensions.Annotated[
        AeAmountAndCurrency, FieldMetadata(alias="Amount"), pydantic.Field(alias="Amount")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class AeServiceInitiationSinglePayment_SingleFutureDatedPayment(UniversalBaseModel):
    """
    A Consent definition for defining Single Payments
    """

    type: typing_extensions.Annotated[
        typing.Literal["SingleFutureDatedPayment"], FieldMetadata(alias="Type"), pydantic.Field(alias="Type")
    ] = "SingleFutureDatedPayment"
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


AeServiceInitiationSinglePayment = typing_extensions.Annotated[
    typing.Union[
        AeServiceInitiationSinglePayment_SingleInstantPayment, AeServiceInitiationSinglePayment_SingleFutureDatedPayment
    ],
    pydantic.Field(discriminator="type"),
]

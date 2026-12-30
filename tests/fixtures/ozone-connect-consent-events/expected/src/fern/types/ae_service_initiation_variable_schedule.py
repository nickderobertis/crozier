

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_amount_and_currency import AeAmountAndCurrency


class AeServiceInitiationVariableSchedule(UniversalBaseModel):
    payment_execution_date: typing_extensions.Annotated[
        dt.date,
        FieldMetadata(alias="PaymentExecutionDate"),
        pydantic.Field(
            alias="PaymentExecutionDate",
            description="Used to specify the expected payment execution date/time. All dates in the JSON payloads are represented in ISO 8601 date format. An example is: 2023-04-05",
        ),
    ]
    """
    Used to specify the expected payment execution date/time. All dates in the JSON payloads are represented in ISO 8601 date format. An example is: 2023-04-05
    """

    maximum_individual_amount: typing_extensions.Annotated[
        AeAmountAndCurrency,
        FieldMetadata(alias="MaximumIndividualAmount"),
        pydantic.Field(
            alias="MaximumIndividualAmount",
            description="This is the Maximum amount a variable payment can take per period.",
        ),
    ]
    """
    This is the Maximum amount a variable payment can take per period.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

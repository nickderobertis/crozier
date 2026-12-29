

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_amount_and_currency import AeAmountAndCurrency
from .ae_period_start_date import AePeriodStartDate
from .ae_period_type import AePeriodType


class AeServiceInitiationVariablePeriodicSchedule(UniversalBaseModel):
    """
    Payment Controls that apply to all payment instructions in a given period under this payment consent. The payments for this consent must be executed only on the PeriodStartDate, and dates recurring based on the PeriodType.
    """

    period_type: typing_extensions.Annotated[
        AePeriodType, FieldMetadata(alias="PeriodType"), pydantic.Field(alias="PeriodType")
    ]
    period_start_date: typing_extensions.Annotated[
        AePeriodStartDate, FieldMetadata(alias="PeriodStartDate"), pydantic.Field(alias="PeriodStartDate")
    ]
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

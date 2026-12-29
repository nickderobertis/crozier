

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_amount_and_currency import AeAmountAndCurrency


class AeServiceInitiationVariableOnDemandControls(UniversalBaseModel):
    maximum_individual_amount: typing_extensions.Annotated[
        typing.Optional[AeAmountAndCurrency],
        FieldMetadata(alias="MaximumIndividualAmount"),
        pydantic.Field(
            alias="MaximumIndividualAmount",
            description="This is the Maximum amount a variable payment can take per period.",
        ),
    ] = None
    """
    This is the Maximum amount a variable payment can take per period.
    """

    maximum_cumulative_value_of_payments_per_period: typing_extensions.Annotated[
        typing.Optional[AeAmountAndCurrency],
        FieldMetadata(alias="MaximumCumulativeValueOfPaymentsPerPeriod"),
        pydantic.Field(
            alias="MaximumCumulativeValueOfPaymentsPerPeriod",
            description="The maximum cumulative payment value of all payment initiations per Period Type.",
        ),
    ] = None
    """
    The maximum cumulative payment value of all payment initiations per Period Type.
    """

    maximum_cumulative_number_of_payments_per_period: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="MaximumCumulativeNumberOfPaymentsPerPeriod"),
        pydantic.Field(
            alias="MaximumCumulativeNumberOfPaymentsPerPeriod",
            description="The maximum frequency of payment initiations per Period Type.",
        ),
    ] = None
    """
    The maximum frequency of payment initiations per Period Type.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

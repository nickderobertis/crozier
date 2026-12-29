

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_amount_and_currency import AeAmountAndCurrency
from .ae_period_start_date import AePeriodStartDate
from .ae_period_type import AePeriodType
from .ae_service_initiation_fixed_on_demand_controls import AeServiceInitiationFixedOnDemandControls
from .ae_service_initiation_fixed_schedule import AeServiceInitiationFixedSchedule
from .ae_service_initiation_variable_on_demand_controls import AeServiceInitiationVariableOnDemandControls
from .ae_service_initiation_variable_schedule import AeServiceInitiationVariableSchedule


class AeServiceInitiationLongLivedPaymentConsentPeriodicSchedule_FixedDefinedSchedule(UniversalBaseModel):
    """
    The definition for a schedule
    """

    type: typing_extensions.Annotated[
        typing.Literal["FixedDefinedSchedule"], FieldMetadata(alias="Type"), pydantic.Field(alias="Type")
    ] = "FixedDefinedSchedule"
    schedule: typing_extensions.Annotated[
        typing.List[AeServiceInitiationFixedSchedule], FieldMetadata(alias="Schedule"), pydantic.Field(alias="Schedule")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class AeServiceInitiationLongLivedPaymentConsentPeriodicSchedule_VariableDefinedSchedule(UniversalBaseModel):
    """
    The definition for a schedule
    """

    type: typing_extensions.Annotated[
        typing.Literal["VariableDefinedSchedule"], FieldMetadata(alias="Type"), pydantic.Field(alias="Type")
    ] = "VariableDefinedSchedule"
    schedule: typing_extensions.Annotated[
        typing.List[AeServiceInitiationVariableSchedule],
        FieldMetadata(alias="Schedule"),
        pydantic.Field(alias="Schedule"),
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class AeServiceInitiationLongLivedPaymentConsentPeriodicSchedule_FixedPeriodicSchedule(UniversalBaseModel):
    """
    The definition for a schedule
    """

    type: typing_extensions.Annotated[
        typing.Literal["FixedPeriodicSchedule"], FieldMetadata(alias="Type"), pydantic.Field(alias="Type")
    ] = "FixedPeriodicSchedule"
    period_type: typing_extensions.Annotated[
        AePeriodType, FieldMetadata(alias="PeriodType"), pydantic.Field(alias="PeriodType")
    ]
    period_start_date: typing_extensions.Annotated[
        AePeriodStartDate, FieldMetadata(alias="PeriodStartDate"), pydantic.Field(alias="PeriodStartDate")
    ]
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


class AeServiceInitiationLongLivedPaymentConsentPeriodicSchedule_VariablePeriodicSchedule(UniversalBaseModel):
    """
    The definition for a schedule
    """

    type: typing_extensions.Annotated[
        typing.Literal["VariablePeriodicSchedule"], FieldMetadata(alias="Type"), pydantic.Field(alias="Type")
    ] = "VariablePeriodicSchedule"
    period_type: typing_extensions.Annotated[
        AePeriodType, FieldMetadata(alias="PeriodType"), pydantic.Field(alias="PeriodType")
    ]
    period_start_date: typing_extensions.Annotated[
        AePeriodStartDate, FieldMetadata(alias="PeriodStartDate"), pydantic.Field(alias="PeriodStartDate")
    ]
    maximum_individual_amount: typing_extensions.Annotated[
        AeAmountAndCurrency,
        FieldMetadata(alias="MaximumIndividualAmount"),
        pydantic.Field(alias="MaximumIndividualAmount"),
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class AeServiceInitiationLongLivedPaymentConsentPeriodicSchedule_FixedOnDemand(UniversalBaseModel):
    """
    The definition for a schedule
    """

    type: typing_extensions.Annotated[
        typing.Literal["FixedOnDemand"], FieldMetadata(alias="Type"), pydantic.Field(alias="Type")
    ] = "FixedOnDemand"
    period_type: typing_extensions.Annotated[
        AePeriodType, FieldMetadata(alias="PeriodType"), pydantic.Field(alias="PeriodType")
    ]
    period_start_date: typing_extensions.Annotated[
        AePeriodStartDate, FieldMetadata(alias="PeriodStartDate"), pydantic.Field(alias="PeriodStartDate")
    ]
    amount: typing_extensions.Annotated[
        AeAmountAndCurrency, FieldMetadata(alias="Amount"), pydantic.Field(alias="Amount")
    ]
    controls: typing_extensions.Annotated[
        AeServiceInitiationFixedOnDemandControls, FieldMetadata(alias="Controls"), pydantic.Field(alias="Controls")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class AeServiceInitiationLongLivedPaymentConsentPeriodicSchedule_VariableOnDemand(UniversalBaseModel):
    """
    The definition for a schedule
    """

    type: typing_extensions.Annotated[
        typing.Literal["VariableOnDemand"], FieldMetadata(alias="Type"), pydantic.Field(alias="Type")
    ] = "VariableOnDemand"
    period_type: typing_extensions.Annotated[
        AePeriodType, FieldMetadata(alias="PeriodType"), pydantic.Field(alias="PeriodType")
    ]
    period_start_date: typing_extensions.Annotated[
        AePeriodStartDate, FieldMetadata(alias="PeriodStartDate"), pydantic.Field(alias="PeriodStartDate")
    ]
    controls: typing_extensions.Annotated[
        AeServiceInitiationVariableOnDemandControls, FieldMetadata(alias="Controls"), pydantic.Field(alias="Controls")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


AeServiceInitiationLongLivedPaymentConsentPeriodicSchedule = typing_extensions.Annotated[
    typing.Union[
        AeServiceInitiationLongLivedPaymentConsentPeriodicSchedule_FixedDefinedSchedule,
        AeServiceInitiationLongLivedPaymentConsentPeriodicSchedule_VariableDefinedSchedule,
        AeServiceInitiationLongLivedPaymentConsentPeriodicSchedule_FixedPeriodicSchedule,
        AeServiceInitiationLongLivedPaymentConsentPeriodicSchedule_VariablePeriodicSchedule,
        AeServiceInitiationLongLivedPaymentConsentPeriodicSchedule_FixedOnDemand,
        AeServiceInitiationLongLivedPaymentConsentPeriodicSchedule_VariableOnDemand,
    ],
    pydantic.Field(discriminator="type"),
]

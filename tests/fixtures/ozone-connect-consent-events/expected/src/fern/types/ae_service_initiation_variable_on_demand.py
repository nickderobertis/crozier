

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_period_start_date import AePeriodStartDate
from .ae_period_type import AePeriodType
from .ae_service_initiation_variable_on_demand_controls import AeServiceInitiationVariableOnDemandControls


class AeServiceInitiationVariableOnDemand(UniversalBaseModel):
    """
    Payment Controls that apply to all payment instructions in a given period under this payment consent. The payments for this consent may be executed on any date, as long as they are within the Controls for a PeriodType
    """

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



import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .compensation_calculation import CompensationCalculation
from .compensation_compensation_type import CompensationCompensationType
from .compensation_recurrence import CompensationRecurrence
from .compensation_unit import CompensationUnit


class Compensation(UniversalBaseModel):
    id: typing.Optional[int] = None
    contract_version_id: typing.Optional[int] = None
    description: typing.Optional[str] = None
    compensation_type: typing.Optional[CompensationCompensationType] = None
    amount: typing.Optional[int] = None
    recurrence: typing.Optional[CompensationRecurrence] = None
    first_payment_on: typing.Optional[str] = None
    sync_with_supplements: typing.Optional[bool] = None
    contracts_taxonomy_id: typing.Optional[int] = None
    payroll_policy_id: typing.Optional[int] = None
    recurrence_count: typing.Optional[int] = None
    starts_on: typing.Optional[str] = None
    unit: typing.Optional[CompensationUnit] = None
    calculation: typing.Optional[CompensationCalculation] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

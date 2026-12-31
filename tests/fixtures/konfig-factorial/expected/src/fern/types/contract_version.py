

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ContractVersion(UniversalBaseModel):
    id: typing.Optional[int] = None
    employee_id: typing.Optional[int] = None
    country: typing.Optional[str] = None
    job_title: typing.Optional[str] = None
    role: typing.Optional[str] = None
    level: typing.Optional[str] = None
    effective_on: typing.Optional[str] = None
    starts_on: typing.Optional[str] = None
    ends_on: typing.Optional[str] = None
    has_payroll: typing.Optional[bool] = None
    salary_amount: typing.Optional[int] = None
    salary_frequency: typing.Optional[str] = None
    working_week_days: typing.Optional[str] = None
    working_hours: typing.Optional[int] = None
    working_hours_frequency: typing.Optional[str] = None
    es_has_teleworking_contract: typing.Optional[bool] = None
    es_cotization_group: typing.Optional[int] = None
    es_contract_observations: typing.Optional[str] = None
    es_job_description: typing.Optional[str] = None
    es_trial_period_ends_on: typing.Optional[str] = None
    es_contract_type_id: typing.Optional[int] = None
    es_working_day_type_id: typing.Optional[int] = None
    es_education_level_id: typing.Optional[int] = None
    es_professional_category_id: typing.Optional[int] = None
    fr_employee_type: typing.Optional[str] = None
    fr_forfait_jours: typing.Optional[bool] = None
    fr_jours_par_an: typing.Optional[int] = None
    fr_coefficient: typing.Optional[int] = None
    fr_contract_type_id: typing.Optional[int] = None
    fr_level_id: typing.Optional[int] = None
    fr_step_id: typing.Optional[int] = None
    fr_mutual_id: typing.Optional[int] = None
    fr_professional_category_id: typing.Optional[int] = None
    fr_work_type_id: typing.Optional[int] = None
    compensation_ids: typing.Optional[typing.List[int]] = None
    created_at: typing.Optional[str] = None
    updated_at: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

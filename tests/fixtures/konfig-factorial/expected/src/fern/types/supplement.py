

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Supplement(UniversalBaseModel):
    id: typing.Optional[int] = None
    employee_id: typing.Optional[int] = None
    contracts_compensation_id: typing.Optional[int] = None
    contracts_taxonomy_id: typing.Optional[int] = None
    amount_in_cents: typing.Optional[int] = None
    unit: typing.Optional[str] = None
    effective_on: typing.Optional[str] = None
    updated_at: typing.Optional[str] = None
    description_entity: typing.Optional[str] = None
    created_by_access_id: typing.Optional[int] = None
    payroll_policy_period_id: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

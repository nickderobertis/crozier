

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .employee_hiring_base_compensation_type import EmployeeHiringBaseCompensationType


class EmployeeHiring(UniversalBaseModel):
    base_compensation_amount_in_cents: typing.Optional[int] = None
    base_compensation_type: typing.Optional[EmployeeHiringBaseCompensationType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

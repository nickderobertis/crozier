

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.employee_leave import EmployeeLeave


class PostLeaveIdApproveResponse(UniversalBaseModel):
    status: typing.Optional[str] = None
    message: typing.Optional[str] = None
    leave: typing.Optional[EmployeeLeave] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

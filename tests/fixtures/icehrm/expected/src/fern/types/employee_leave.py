

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .employee_leave_status import EmployeeLeaveStatus


class EmployeeLeave(UniversalBaseModel):
    id: typing.Optional[int] = None
    employee: typing.Optional[str] = pydantic.Field(default=None)
    """
    Employee name (first_name + last_name)
    """

    leave_type: typing.Optional[str] = pydantic.Field(default=None)
    """
    Leave type name
    """

    leave_period: typing.Optional[str] = pydantic.Field(default=None)
    """
    Leave period name
    """

    date_start: typing.Optional[dt.date] = None
    date_end: typing.Optional[dt.date] = None
    details: typing.Optional[str] = None
    status: typing.Optional[EmployeeLeaveStatus] = None
    attachment: typing.Optional[str] = None
    created: typing.Optional[dt.datetime] = None
    updated: typing.Optional[dt.datetime] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

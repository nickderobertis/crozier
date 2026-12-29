

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .employee_gender import EmployeeGender
from .employee_status import EmployeeStatus


class Employee(UniversalBaseModel):
    id: typing.Optional[int] = None
    employee_id: typing.Optional[str] = None
    first_name: typing.Optional[str] = None
    middle_name: typing.Optional[str] = None
    last_name: typing.Optional[str] = None
    nationality: typing.Optional[str] = None
    birthday: typing.Optional[dt.date] = None
    gender: typing.Optional[EmployeeGender] = None
    marital_status: typing.Optional[str] = None
    ssn_num: typing.Optional[str] = None
    nic_num: typing.Optional[str] = None
    other_id: typing.Optional[str] = None
    driving_license: typing.Optional[str] = None
    employment_status: typing.Optional[int] = None
    job_title: typing.Optional[int] = None
    pay_grade: typing.Optional[int] = None
    work_station_id: typing.Optional[str] = None
    address1: typing.Optional[str] = None
    address2: typing.Optional[str] = None
    city: typing.Optional[str] = None
    country: typing.Optional[str] = None
    province: typing.Optional[int] = None
    postal_code: typing.Optional[str] = None
    home_phone: typing.Optional[str] = None
    mobile_phone: typing.Optional[str] = None
    work_phone: typing.Optional[str] = None
    work_email: typing.Optional[str] = None
    private_email: typing.Optional[str] = None
    joined_date: typing.Optional[dt.date] = None
    confirmation_date: typing.Optional[dt.date] = None
    supervisor: typing.Optional[int] = None
    indirect_supervisors: typing.Optional[str] = None
    department: typing.Optional[int] = None
    termination_date: typing.Optional[dt.date] = None
    status: typing.Optional[EmployeeStatus] = None
    approver1: typing.Optional[int] = None
    approver2: typing.Optional[int] = None
    approver3: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

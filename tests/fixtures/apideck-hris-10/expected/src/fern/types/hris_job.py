

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .custom_mappings import CustomMappings
from .employment_status import EmploymentStatus
from .hris_job_location import HrisJobLocation
from .id_or_null import IdOrNull
from .title import Title


class HrisJob(UniversalBaseModel):
    custom_mappings: typing.Optional[CustomMappings] = None
    department: typing.Optional[str] = pydantic.Field(default=None)
    """
    Department name
    """

    employee_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Id of the employee
    """

    employment_status: typing.Optional[EmploymentStatus] = None
    end_date: typing.Optional[dt.date] = None
    id: typing.Optional[IdOrNull] = None
    is_primary: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Indicates whether this the employee's primary job.
    """

    location: typing.Optional[HrisJobLocation] = None
    start_date: typing.Optional[dt.date] = None
    title: typing.Optional[Title] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

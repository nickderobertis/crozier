

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .timesheet_days_item import TimesheetDaysItem
from .timesheet_status import TimesheetStatus


class Timesheet(UniversalBaseModel):
    """
    Employee timesheet for tracking work hours over a period (typically a week)
    """

    id: typing.Optional[int] = None
    employee: typing.Optional[int] = pydantic.Field(default=None)
    """
    Employee ID
    """

    date_start: typing.Optional[dt.date] = pydantic.Field(default=None)
    """
    Start date of the timesheet period
    """

    date_end: typing.Optional[dt.date] = pydantic.Field(default=None)
    """
    End date of the timesheet period
    """

    status: typing.Optional[TimesheetStatus] = pydantic.Field(default=None)
    """
    Current status of the timesheet
    """

    total_time: typing.Optional[str] = pydantic.Field(default=None)
    """
    Total time worked (HH:MM format)
    """

    total_minutes: typing.Optional[int] = pydantic.Field(default=None)
    """
    Total time worked in minutes
    """

    days: typing.Optional[typing.List[TimesheetDaysItem]] = pydantic.Field(default=None)
    """
    List of days in the timesheet period
    """

    employee_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Employee full name (included when listing subordinates' timesheets)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .time_entry_project import TimeEntryProject
from .time_entry_status import TimeEntryStatus


class TimeEntry(UniversalBaseModel):
    """
    Individual time entry within a timesheet
    """

    id: typing.Optional[int] = None
    employee: typing.Optional[int] = pydantic.Field(default=None)
    """
    Employee ID
    """

    timesheet: typing.Optional[int] = pydantic.Field(default=None)
    """
    Parent timesheet ID
    """

    project: typing.Optional[TimeEntryProject] = pydantic.Field(default=None)
    """
    Project ID or object with project details
    """

    date: typing.Optional[dt.date] = pydantic.Field(default=None)
    """
    Date of the time entry (for creating/updating)
    """

    start_time: typing.Optional[str] = pydantic.Field(default=None)
    """
    Start time (HH:MM:SS format)
    """

    end_time: typing.Optional[str] = pydantic.Field(default=None)
    """
    End time (HH:MM:SS format)
    """

    date_start: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Full start datetime
    """

    date_end: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Full end datetime
    """

    details: typing.Optional[str] = pydantic.Field(default=None)
    """
    Description of work performed
    """

    duration_minutes: typing.Optional[int] = pydantic.Field(default=None)
    """
    Duration in minutes
    """

    duration_hours: typing.Optional[float] = pydantic.Field(default=None)
    """
    Duration in hours
    """

    status: typing.Optional[TimeEntryStatus] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

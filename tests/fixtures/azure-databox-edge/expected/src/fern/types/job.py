

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .job_error_details import JobErrorDetails
from .job_properties import JobProperties
from .job_status import JobStatus


class Job(UniversalBaseModel):
    """
    A device job.
    """

    end_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="endTime"),
        pydantic.Field(alias="endTime", description="The UTC date and time at which the job completed."),
    ] = None
    """
    The UTC date and time at which the job completed.
    """

    error: typing.Optional[JobErrorDetails] = None
    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The path ID that uniquely identifies the object.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the object.
    """

    percent_complete: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="percentComplete"),
        pydantic.Field(alias="percentComplete", description="The percentage of the job that is complete."),
    ] = None
    """
    The percentage of the job that is complete.
    """

    properties: typing.Optional[JobProperties] = None
    start_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="startTime"),
        pydantic.Field(alias="startTime", description="The UTC date and time at which the job started."),
    ] = None
    """
    The UTC date and time at which the job started.
    """

    status: typing.Optional[JobStatus] = pydantic.Field(default=None)
    """
    The current status of the job.
    """

    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    The hierarchical type of the object.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

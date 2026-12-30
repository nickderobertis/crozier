

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class RefreshDetails(UniversalBaseModel):
    """
    Fields for tracking refresh job on the share.
    """

    error_manifest_file: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="errorManifestFile"),
        pydantic.Field(
            alias="errorManifestFile",
            description="Indicates the relative path of the error xml for the last refresh job on this particular share, if any. This could be a failed job or a successful job.",
        ),
    ] = None
    """
    Indicates the relative path of the error xml for the last refresh job on this particular share, if any. This could be a failed job or a successful job.
    """

    in_progress_refresh_job_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="inProgressRefreshJobId"),
        pydantic.Field(
            alias="inProgressRefreshJobId",
            description="If a refresh share job is currently in progress on this share, this field indicates the ARM resource ID of that job. The field is empty if no job is in progress.",
        ),
    ] = None
    """
    If a refresh share job is currently in progress on this share, this field indicates the ARM resource ID of that job. The field is empty if no job is in progress.
    """

    last_completed_refresh_job_time_in_utc: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="lastCompletedRefreshJobTimeInUTC"),
        pydantic.Field(
            alias="lastCompletedRefreshJobTimeInUTC",
            description="Indicates the completed time for the last refresh job on this particular share, if any.This could be a failed job or a successful job.",
        ),
    ] = None
    """
    Indicates the completed time for the last refresh job on this particular share, if any.This could be a failed job or a successful job.
    """

    last_job: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lastJob"),
        pydantic.Field(
            alias="lastJob",
            description="Indicates the id of the last refresh job on this particular share,if any. This could be a failed job or a successful job.",
        ),
    ] = None
    """
    Indicates the id of the last refresh job on this particular share,if any. This could be a failed job or a successful job.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

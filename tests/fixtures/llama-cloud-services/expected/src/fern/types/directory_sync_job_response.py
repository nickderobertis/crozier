

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .apply_status_details import ApplyStatusDetails
from .diffing_status_details import DiffingStatusDetails
from .listing_status_details import ListingStatusDetails


class DirectorySyncJobResponse(UniversalBaseModel):
    """
    Schema for a directory sync job.
    """

    id: str = pydantic.Field()
    """
    Unique identifier for the directory sync job
    """

    created_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Creation datetime
    """

    updated_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Update datetime
    """

    project_id: str = pydantic.Field()
    """
    Project this job belongs to
    """

    directory_id: str = pydantic.Field()
    """
    Directory being processed
    """

    listing_status_details: ListingStatusDetails = pydantic.Field()
    """
    Status of the listing process
    """

    diffing_status_details: DiffingStatusDetails = pydantic.Field()
    """
    Status of the diffing process
    """

    apply_status_details: ApplyStatusDetails = pydantic.Field()
    """
    Status of the apply process (file updates and deletions)
    """

    started_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Timestamp when job processing started
    """

    completed_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Timestamp when job completed
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

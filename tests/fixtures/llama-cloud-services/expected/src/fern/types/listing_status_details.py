

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .listing_status_details_status import ListingStatusDetailsStatus


class ListingStatusDetails(UniversalBaseModel):
    status: typing.Optional[ListingStatusDetailsStatus] = pydantic.Field(default=None)
    """
    Status of the listing process
    """

    effective_at: typing.Optional[dt.datetime] = None
    job_record_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The job record ID associated with this status, if any.
    """

    error_message: typing.Optional[str] = pydantic.Field(default=None)
    """
    Error message for the latest job attempt, if any.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

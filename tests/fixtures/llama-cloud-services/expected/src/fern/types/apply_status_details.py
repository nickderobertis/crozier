

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .apply_status_details_status import ApplyStatusDetailsStatus


class ApplyStatusDetails(UniversalBaseModel):
    status: typing.Optional[ApplyStatusDetailsStatus] = pydantic.Field(default=None)
    """
    Status of the apply process (file updates and deletions)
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

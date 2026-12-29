

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .subject_access_request_update_status import SubjectAccessRequestUpdateStatus


class SubjectAccessRequestUpdate(UniversalBaseModel):
    completed_at_time: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Time when the request was completed
    """

    export_location: typing.Optional[str] = pydantic.Field(default=None)
    """
    s3 path to the Subject Access Request's ZIP file in the optimizely-sar-prod bucket
    """

    processing_started_time: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Time when the processing of the request started
    """

    status: SubjectAccessRequestUpdateStatus = pydantic.Field()
    """
    Status of the Subject Access Request
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

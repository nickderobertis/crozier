

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .subject_access_request_internal_data_source import SubjectAccessRequestInternalDataSource
from .subject_access_request_internal_data_type import SubjectAccessRequestInternalDataType
from .subject_access_request_internal_identifier_type import SubjectAccessRequestInternalIdentifierType
from .subject_access_request_internal_request_type import SubjectAccessRequestInternalRequestType
from .subject_access_request_internal_status import SubjectAccessRequestInternalStatus


class SubjectAccessRequestInternal(UniversalBaseModel):
    account_id: typing.Optional[int] = pydantic.Field(default=None)
    """
    Admin account id
    """

    completed_at_time: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Time when the request was completed
    """

    data_source: SubjectAccessRequestInternalDataSource = pydantic.Field()
    """
    Subject Access Request Data Source
    """

    data_type: SubjectAccessRequestInternalDataType = pydantic.Field()
    """
    Subject Access Request Data Type
    """

    expired_at_time: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Time when the url expires (7 days from the completed_at_time)
    """

    export_location: typing.Optional[str] = pydantic.Field(default=None)
    """
    The location to which the data will be exported.
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    Subject Access Request ID
    """

    identifier: str = pydantic.Field()
    """
    Subject Access Request Identifier
    """

    identifier_type: SubjectAccessRequestInternalIdentifierType = pydantic.Field()
    """
    Subject Access Request Identifier Type
    """

    parent_request_id: typing.Optional[int] = pydantic.Field(default=None)
    """
    Parent Subject Access Request id
    """

    processing_started_time: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Time when the processing of the request started
    """

    request_type: SubjectAccessRequestInternalRequestType = pydantic.Field()
    """
    Subject Access Request Request Type
    """

    requested_at_time: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Time when the request was submitted
    """

    sla_deadline_time: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Time by which the request must be deleted
    """

    status: typing.Optional[SubjectAccessRequestInternalStatus] = pydantic.Field(default=None)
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

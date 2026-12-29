

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .file_upload_info_waiting_status_status import FileUploadInfoWaitingStatusStatus


class FileUploadInfoWaitingStatus(UniversalBaseModel):
    status: typing.Optional[FileUploadInfoWaitingStatusStatus] = pydantic.Field(default=None)
    """
    The system is preparing to handle the request.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

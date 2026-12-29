

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .file_upload_info_error_status_status import FileUploadInfoErrorStatusStatus


class FileUploadInfoErrorStatus(UniversalBaseModel):
    status: typing.Optional[FileUploadInfoErrorStatusStatus] = pydantic.Field(default=None)
    """
    The system failed to fetch and/or upload the file.
    """

    error: typing.Optional[str] = pydantic.Field(default=None)
    """
    Human readable description of the issue with the fetch/upload task.
    """

    error_code: typing.Optional[str] = pydantic.Field(default=None)
    """
    Machine readable error code.
    
    Note: See the [Errors > FromURL upload errors](#tag/Errors) section of this
    page for a full list of all possible error codes.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

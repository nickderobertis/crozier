

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .file_upload_info_progress_status_status import FileUploadInfoProgressStatusStatus


class FileUploadInfoProgressStatus(UniversalBaseModel):
    status: typing.Optional[FileUploadInfoProgressStatusStatus] = pydantic.Field(default=None)
    """
    The system is fetching/uploading the file.
    """

    total: typing.Optional[float] = pydantic.Field(default=None)
    """
    The expected size of the fetched file (in bytes).
    
    **Note:** the value can be missing if the server we are fetching the file from
    does not provide the information or if the server is returning the file in, for
    example, [compressed form](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Content-Encoding).
    """

    done: typing.Optional[float] = pydantic.Field(default=None)
    """
    How many bytes of the file have been fetched so far.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .file_upload_info import FileUploadInfo
from .file_upload_info_success_status_status import FileUploadInfoSuccessStatusStatus


class FileUploadInfoSuccessStatus(FileUploadInfo):
    status: typing.Optional[FileUploadInfoSuccessStatusStatus] = pydantic.Field(default=None)
    """
    The file has been fetched/uploaded successfully.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

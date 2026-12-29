

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .file_upload_info_unknown_status_status import FileUploadInfoUnknownStatusStatus


class FileUploadInfoUnknownStatus(UniversalBaseModel):
    status: typing.Optional[FileUploadInfoUnknownStatusStatus] = pydantic.Field(default=None)
    """
    The system does not have information about the task.
    
    Note: Uploadcare stores information about the `/from_url/` tasks for a limited
    period of time only. The endpoint can return the status `unknown` for the tasks
    that are tool old (or that have not been created at all).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

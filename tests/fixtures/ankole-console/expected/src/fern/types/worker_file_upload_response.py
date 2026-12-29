

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .worker_file_upload_response_uploaded_file import WorkerFileUploadResponseUploadedFile


class WorkerFileUploadResponse(UniversalBaseModel):
    uploaded_file: WorkerFileUploadResponseUploadedFile

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

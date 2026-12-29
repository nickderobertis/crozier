

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .worker_file_upload_response_uploaded_file_root import WorkerFileUploadResponseUploadedFileRoot


class WorkerFileUploadResponseUploadedFile(UniversalBaseModel):
    relative_path: str
    root: WorkerFileUploadResponseUploadedFileRoot
    size: int
    xxh3128: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="xxh3_128"), pydantic.Field(alias="xxh3_128")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

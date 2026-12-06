

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .upload_file_object import UploadFileObject
from .upload_file_purpose import UploadFilePurpose


class UploadFile(UniversalBaseModel):
    """
    The ready File object after the Upload is completed.
    """

    id: str = pydantic.Field()
    """
    The file identifier, which can be referenced in the API endpoints.
    """

    bytes: int = pydantic.Field()
    """
    The size of the file, in bytes.
    """

    created_at: int = pydantic.Field()
    """
    The Unix timestamp (in seconds) for when the file was created.
    """

    filename: str = pydantic.Field()
    """
    The name of the file.
    """

    object: UploadFileObject = pydantic.Field()
    """
    The object type, which is always `file`.
    """

    purpose: UploadFilePurpose = pydantic.Field()
    """
    The intended purpose of the file. Supported values are `assistants`, `assistants_output`, `batch`, `batch_output`, `fine-tune`, `fine-tune-results` and `vision`.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

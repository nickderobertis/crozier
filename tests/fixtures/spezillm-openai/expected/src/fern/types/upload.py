

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .upload_file import UploadFile
from .upload_object import UploadObject
from .upload_status import UploadStatus


class Upload(UniversalBaseModel):
    """
    The Upload object can accept byte chunks in the form of Parts.
    """

    id: str = pydantic.Field()
    """
    The Upload unique identifier, which can be referenced in API endpoints.
    """

    created_at: int = pydantic.Field()
    """
    The Unix timestamp (in seconds) for when the Upload was created.
    """

    filename: str = pydantic.Field()
    """
    The name of the file to be uploaded.
    """

    bytes: int = pydantic.Field()
    """
    The intended number of bytes to be uploaded.
    """

    purpose: str = pydantic.Field()
    """
    The intended purpose of the file. [Please refer here](/docs/api-reference/files/object#files/object-purpose) for acceptable values.
    """

    status: UploadStatus = pydantic.Field()
    """
    The status of the Upload.
    """

    expires_at: int = pydantic.Field()
    """
    The Unix timestamp (in seconds) for when the Upload was created.
    """

    object: typing.Optional[UploadObject] = pydantic.Field(default=None)
    """
    The object type, which is always "upload".
    """

    file: typing.Optional[UploadFile] = pydantic.Field(default=None)
    """
    The ready File object after the Upload is completed.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

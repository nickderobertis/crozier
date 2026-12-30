

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .file_upload_data import FileUploadData


class ClientFileUploadData(UniversalBaseModel):
    file_id: str = pydantic.Field()
    """
    The file resource id
    """

    upload_schema: FileUploadData = pydantic.Field()
    """
    Schema for uploading file
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

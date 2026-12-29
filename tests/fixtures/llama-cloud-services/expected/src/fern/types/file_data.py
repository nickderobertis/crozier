

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class FileData(UniversalBaseModel):
    """
    Schema for file data with base64 content and MIME type.
    """

    data: str = pydantic.Field()
    """
    The file content as base64-encoded string
    """

    mime_type: str = pydantic.Field()
    """
    The MIME type of the file (e.g., 'application/pdf', 'text/plain')
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class FileAttributeContentData(UniversalBaseModel):
    content: str = pydantic.Field()
    """
    File content
    """

    file_name: typing_extensions.Annotated[
        str, FieldMetadata(alias="fileName"), pydantic.Field(alias="fileName", description="Name of the file")
    ]
    """
    Name of the file
    """

    mime_type: typing_extensions.Annotated[
        str, FieldMetadata(alias="mimeType"), pydantic.Field(alias="mimeType", description="Type of the file uploaded")
    ]
    """
    Type of the file uploaded
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

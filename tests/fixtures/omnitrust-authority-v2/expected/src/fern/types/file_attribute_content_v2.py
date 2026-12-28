

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .file_attribute_content_data import FileAttributeContentData


class FileAttributeContentV2(UniversalBaseModel):
    """
    File attribute content for storing encoded file content with additional info
    """

    reference: typing.Optional[str] = pydantic.Field(default=None)
    """
    ContentV2 Reference
    """

    data: FileAttributeContentData = pydantic.Field()
    """
    File attribute content data
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

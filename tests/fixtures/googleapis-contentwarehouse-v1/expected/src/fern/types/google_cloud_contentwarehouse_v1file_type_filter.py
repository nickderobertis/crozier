

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_cloud_contentwarehouse_v1file_type_filter_file_type import (
    GoogleCloudContentwarehouseV1FileTypeFilterFileType,
)


class GoogleCloudContentwarehouseV1FileTypeFilter(UniversalBaseModel):
    """
    Filter for the specific types of documents returned.
    """

    file_type: typing_extensions.Annotated[
        typing.Optional[GoogleCloudContentwarehouseV1FileTypeFilterFileType],
        FieldMetadata(alias="fileType"),
        pydantic.Field(alias="fileType", description="The type of files to return."),
    ] = None
    """
    The type of files to return.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

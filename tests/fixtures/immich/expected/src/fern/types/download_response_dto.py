

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .download_archive_info import DownloadArchiveInfo


class DownloadResponseDto(UniversalBaseModel):
    archives: typing.List[DownloadArchiveInfo] = pydantic.Field()
    """
    Archive information
    """

    total_size: typing_extensions.Annotated[
        int, FieldMetadata(alias="totalSize"), pydantic.Field(alias="totalSize", description="Total size in bytes")
    ]
    """
    Total size in bytes
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .trawler_fetch_body_data_compression import TrawlerFetchBodyDataCompression


class TrawlerFetchBodyData(UniversalBaseModel):
    compression: typing.Optional[TrawlerFetchBodyDataCompression] = None
    content: typing.Optional[str] = None
    uncompressed_size: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="uncompressedSize"),
        pydantic.Field(alias="uncompressedSize", description="Size hint. Set if compression != NO_COMPRESSION"),
    ] = None
    """
    Size hint. Set if compression != NO_COMPRESSION
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

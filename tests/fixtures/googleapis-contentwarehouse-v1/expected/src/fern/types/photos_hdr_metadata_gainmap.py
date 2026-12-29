

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class PhotosHdrMetadataGainmap(UniversalBaseModel):
    """
    Details about gainmap-based HDR formats (e.g. go/ghdr). Notably, images can adhere to multiple gainmap specifications concurrently.
    """

    adobe_hdr: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="adobeHdr"),
        pydantic.Field(
            alias="adobeHdr",
            description="Indicates that this image can be processed as an Adobe HDR (FlexDR) image by reading the MPF segments.",
        ),
    ] = None
    """
    Indicates that this image can be processed as an Adobe HDR (FlexDR) image by reading the MPF segments.
    """

    apple_hdr: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="appleHdr"),
        pydantic.Field(
            alias="appleHdr",
            description="Indicates that this image can be processed as an Apple HDR image by reading the MPF segments (if JPEG) or HEIF segments (if HEIC).",
        ),
    ] = None
    """
    Indicates that this image can be processed as an Apple HDR image by reading the MPF segments (if JPEG) or HEIF segments (if HEIC).
    """

    google_hdr: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="googleHdr"),
        pydantic.Field(
            alias="googleHdr",
            description="Indicates that this image can be processed as a go/ghdr (UltraHDR) image by reading the GContainer in the primary XMP block.",
        ),
    ] = None
    """
    Indicates that this image can be processed as a go/ghdr (UltraHDR) image by reading the GContainer in the primary XMP block.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

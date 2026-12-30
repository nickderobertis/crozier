

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VideoVideoStreamInfoMetadataLutAttachmentsLut3D(UniversalBaseModel):
    """
    Description and encoding of a 3d lut.
    """

    data: typing.Optional[str] = pydantic.Field(default=None)
    """
    Lut data, sanitized and encoded in google's binary coded form of 3D look-up tables.
    """

    file_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="fileName"),
        pydantic.Field(alias="fileName", description="Original file name of the lut (present in the original file)"),
    ] = None
    """
    Original file name of the lut (present in the original file)
    """

    size: typing.Optional[int] = pydantic.Field(default=None)
    """
    The size (in each dimension) of the lut. For a 3D cube of size NxNxN, this will be N. If the value is -1, then the file was determined to be invalid. This is useful for logging files where the input could not be parsed, and is useful for to indicate info of the 3D lut without having to decode/inspect the binary data.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

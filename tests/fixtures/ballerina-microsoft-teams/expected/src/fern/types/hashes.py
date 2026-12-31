

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Hashes(UniversalBaseModel):
    sha256hash: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="sha256Hash"),
        pydantic.Field(alias="sha256Hash", description="This property isn't supported. Don't use"),
    ] = None
    """
    This property isn't supported. Don't use
    """

    quick_xor_hash: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="quickXorHash"),
        pydantic.Field(
            alias="quickXorHash",
            description="A proprietary hash of the file that can be used to determine if the contents of the file change (if available). Read-only",
        ),
    ] = None
    """
    A proprietary hash of the file that can be used to determine if the contents of the file change (if available). Read-only
    """

    odata_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="@odata.type"), pydantic.Field(alias="@odata.type")
    ] = None
    sha1hash: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="sha1Hash"),
        pydantic.Field(
            alias="sha1Hash", description="SHA1 hash for the contents of the file (if available). Read-only"
        ),
    ] = None
    """
    SHA1 hash for the contents of the file (if available). Read-only
    """

    crc32hash: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="crc32Hash"),
        pydantic.Field(alias="crc32Hash", description="The CRC32 value of the file (if available). Read-only"),
    ] = None
    """
    The CRC32 value of the file (if available). Read-only
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

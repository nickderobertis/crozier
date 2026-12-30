

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class UserFile(UniversalBaseModel):
    """
    Represents a file stored on the client side
    """

    filename: str = pydantic.Field()
    """
    File name
    """

    filesize: int = pydantic.Field()
    """
    File size in bytes
    """

    sha256checksum: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="sha256_checksum"),
        pydantic.Field(alias="sha256_checksum", description="SHA256 checksum"),
    ]
    """
    SHA256 checksum
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

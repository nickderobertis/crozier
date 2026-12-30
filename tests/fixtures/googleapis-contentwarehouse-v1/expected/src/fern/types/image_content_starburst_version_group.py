

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .image_content_starburst_version_group_enum_version import ImageContentStarburstVersionGroupEnumVersion
from .image_content_starburst_version_group_minor_version import ImageContentStarburstVersionGroupMinorVersion


class ImageContentStarburstVersionGroup(UniversalBaseModel):
    descriptor_float: typing_extensions.Annotated[
        typing.Optional[typing.List[float]],
        FieldMetadata(alias="descriptorFloat"),
        pydantic.Field(alias="descriptorFloat", description="Raw dense float feature vector."),
    ] = None
    """
    Raw dense float feature vector.
    """

    descriptor_short: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="descriptorShort"),
        pydantic.Field(
            alias="descriptorShort",
            description="Short descriptor for image content features, e.g. compressed bytes. This is the compressed version of descriptor_float below. It can be can be decompressed to descriptor_float with a tiny bit of compression error (in most cases it should be totally fine).",
        ),
    ] = None
    """
    Short descriptor for image content features, e.g. compressed bytes. This is the compressed version of descriptor_float below. It can be can be decompressed to descriptor_float with a tiny bit of compression error (in most cases it should be totally fine).
    """

    enum_version: typing_extensions.Annotated[
        typing.Optional[ImageContentStarburstVersionGroupEnumVersion],
        FieldMetadata(alias="enumVersion"),
        pydantic.Field(alias="enumVersion"),
    ] = None
    minor_version: typing_extensions.Annotated[
        typing.Optional[ImageContentStarburstVersionGroupMinorVersion],
        FieldMetadata(alias="minorVersion"),
        pydantic.Field(alias="minorVersion"),
    ] = None
    starburst_tokens: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="starburstTokens"),
        pydantic.Field(alias="starburstTokens", description="Starburst tokens."),
    ] = None
    """
    Starburst tokens.
    """

    version: typing.Optional[int] = pydantic.Field(default=None)
    """
    The following integers are currently used: Starburst V1: 1 Starburst V2: 2 Starburst V3: 3 Starburst V4: 4 Starburst Visual V4: 1004 This field is deprecated. Please try to use the 'enum_version' in future.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

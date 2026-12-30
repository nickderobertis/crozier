

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ServerAboutResponseDto(UniversalBaseModel):
    build: typing.Optional[str] = pydantic.Field(default=None)
    """
    Build identifier
    """

    build_image: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="buildImage"),
        pydantic.Field(alias="buildImage", description="Build image name"),
    ] = None
    """
    Build image name
    """

    build_image_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="buildImageUrl"),
        pydantic.Field(alias="buildImageUrl", description="Build image URL"),
    ] = None
    """
    Build image URL
    """

    build_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="buildUrl"), pydantic.Field(alias="buildUrl", description="Build URL")
    ] = None
    """
    Build URL
    """

    exiftool: typing.Optional[str] = pydantic.Field(default=None)
    """
    ExifTool version
    """

    ffmpeg: typing.Optional[str] = pydantic.Field(default=None)
    """
    FFmpeg version
    """

    imagemagick: typing.Optional[str] = pydantic.Field(default=None)
    """
    ImageMagick version
    """

    libvips: typing.Optional[str] = pydantic.Field(default=None)
    """
    libvips version
    """

    licensed: bool = pydantic.Field()
    """
    Whether the server is licensed
    """

    nodejs: typing.Optional[str] = pydantic.Field(default=None)
    """
    Node.js version
    """

    repository: typing.Optional[str] = pydantic.Field(default=None)
    """
    Repository name
    """

    repository_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="repositoryUrl"),
        pydantic.Field(alias="repositoryUrl", description="Repository URL"),
    ] = None
    """
    Repository URL
    """

    source_commit: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="sourceCommit"),
        pydantic.Field(alias="sourceCommit", description="Source commit hash"),
    ] = None
    """
    Source commit hash
    """

    source_ref: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="sourceRef"),
        pydantic.Field(alias="sourceRef", description="Source reference (branch/tag)"),
    ] = None
    """
    Source reference (branch/tag)
    """

    source_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="sourceUrl"),
        pydantic.Field(alias="sourceUrl", description="Source URL"),
    ] = None
    """
    Source URL
    """

    third_party_bug_feature_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="thirdPartyBugFeatureUrl"),
        pydantic.Field(alias="thirdPartyBugFeatureUrl", description="Third-party bug/feature URL"),
    ] = None
    """
    Third-party bug/feature URL
    """

    third_party_documentation_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="thirdPartyDocumentationUrl"),
        pydantic.Field(alias="thirdPartyDocumentationUrl", description="Third-party documentation URL"),
    ] = None
    """
    Third-party documentation URL
    """

    third_party_source_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="thirdPartySourceUrl"),
        pydantic.Field(alias="thirdPartySourceUrl", description="Third-party source URL"),
    ] = None
    """
    Third-party source URL
    """

    third_party_support_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="thirdPartySupportUrl"),
        pydantic.Field(alias="thirdPartySupportUrl", description="Third-party support URL"),
    ] = None
    """
    Third-party support URL
    """

    version: str = pydantic.Field()
    """
    Server version
    """

    version_url: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="versionUrl"),
        pydantic.Field(alias="versionUrl", description="URL to version information"),
    ]
    """
    URL to version information
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

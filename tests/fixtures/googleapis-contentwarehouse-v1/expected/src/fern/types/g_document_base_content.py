

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GDocumentBaseContent(UniversalBaseModel):
    """
    Main content section
    """

    auth_method: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="AuthMethod"), pydantic.Field(alias="AuthMethod")
    ] = None
    content_length: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="ContentLength"),
        pydantic.Field(
            alias="ContentLength",
            description="The actual length of the content: If Representation is compressed, this equals to Content.UncompressedLength; otherwise it is the length of the representation string.",
        ),
    ] = None
    """
    The actual length of the content: If Representation is compressed, this equals to Content.UncompressedLength; otherwise it is the length of the representation string.
    """

    content_type: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="ContentType"),
        pydantic.Field(
            alias="ContentType", description="See enum ContentType in //depot/google3/webutil/http/content-type.proto."
        ),
    ] = None
    """
    See enum ContentType in //depot/google3/webutil/http/content-type.proto.
    """

    crawl_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="CrawlTime"),
        pydantic.Field(alias="CrawlTime", description="Seconds since Unix epoch."),
    ] = None
    """
    Seconds since Unix epoch.
    """

    encoding: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="Encoding"),
        pydantic.Field(
            alias="Encoding",
            description="See //depot/google3/i18n/encodings/public/encodings.h Encoding of representation",
        ),
    ] = None
    """
    See //depot/google3/i18n/encodings/public/encodings.h Encoding of representation
    """

    has_http_header: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="HasHttpHeader"),
        pydantic.Field(
            alias="HasHttpHeader", description="Set to false if Representation does not contain HTTP headers."
        ),
    ] = None
    """
    Set to false if Representation does not contain HTTP headers.
    """

    language: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="Language"),
        pydantic.Field(alias="Language", description="A Language enum value. See: go/language-enum Default is english"),
    ] = None
    """
    A Language enum value. See: go/language-enum Default is english
    """

    original_encoding: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="OriginalEncoding"),
        pydantic.Field(
            alias="OriginalEncoding",
            description="If OriginalEncoding is present, the body part of the Representation was converted to UTF-8, Encoding was set to UTF8, and OriginalEncoding was set to the original encoding before conversion. However, the HTTP headers part of the content might not be valid UTF-8. -1=an invalid value",
        ),
    ] = None
    """
    If OriginalEncoding is present, the body part of the Representation was converted to UTF-8, Encoding was set to UTF8, and OriginalEncoding was set to the original encoding before conversion. However, the HTTP headers part of the content might not be valid UTF-8. -1=an invalid value
    """

    representation: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="Representation"),
        pydantic.Field(
            alias="Representation",
            description="Possibly compressed for old documents. It is not compressed for docjoins produced by Raffia after ~2012.",
        ),
    ] = None
    """
    Possibly compressed for old documents. It is not compressed for docjoins produced by Raffia after ~2012.
    """

    uncompressed_length: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="UncompressedLength"),
        pydantic.Field(alias="UncompressedLength", description="Historically present if Representation is compressed."),
    ] = None
    """
    Historically present if Representation is compressed.
    """

    visual_type: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="VisualType"),
        pydantic.Field(
            alias="VisualType",
            description="Whether the content was visual right-to-left, and if so, what type of visual document it is. Must be one of the values in enum VisualType from google3/repository/rtl/visualtype.h Default is NOT_VISUAL_DOCUMENT. See http://wiki/Main/RtlLanguages for background.",
        ),
    ] = None
    """
    Whether the content was visual right-to-left, and if so, what type of visual document it is. Must be one of the values in enum VisualType from google3/repository/rtl/visualtype.h Default is NOT_VISUAL_DOCUMENT. See http://wiki/Main/RtlLanguages for background.
    """

    crawled_file_size: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="crawledFileSize"),
        pydantic.Field(alias="crawledFileSize", description="Crawled file size of the original document."),
    ] = None
    """
    Crawled file size of the original document.
    """

    encoded_geometry_annotations: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="encodedGeometryAnnotations"),
        pydantic.Field(
            alias="encodedGeometryAnnotations",
            description="GeometryAnnotations, encoded with GeometryUtil::DeltaEncode() to reduce disk space usage. Use GeometryUtil::DeltaDecode() to decode this field.",
        ),
    ] = None
    """
    GeometryAnnotations, encoded with GeometryUtil::DeltaEncode() to reduce disk space usage. Use GeometryUtil::DeltaDecode() to decode this field.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

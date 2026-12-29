

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .indexing_converter_robots_info_convert_to_roboted_reason import IndexingConverterRobotsInfoConvertToRobotedReason
from .indexing_converter_robots_info_max_image_preview import IndexingConverterRobotsInfoMaxImagePreview


class IndexingConverterRobotsInfo(UniversalBaseModel):
    """
    Robots Info encapsulates all robots.txt or related information that we know about the Document collected from multiple sources such as HTTP headers, meta robots tags etc.
    """

    content_expiry: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="contentExpiry"),
        pydantic.Field(
            alias="contentExpiry",
            description="time in unix time format after which this content should not be shown in the results. This in inferred from the X-Robots-Tag HTTP header with unavailable_after: Do not use this field directly. There is a column called content_expiration in Alexandria that includes this and other signals.",
        ),
    ] = None
    """
    time in unix time format after which this content should not be shown in the results. This in inferred from the X-Robots-Tag HTTP header with unavailable_after: Do not use this field directly. There is a column called content_expiration in Alexandria that includes this and other signals.
    """

    convert_to_roboted_reason: typing_extensions.Annotated[
        typing.Optional[IndexingConverterRobotsInfoConvertToRobotedReason],
        FieldMetadata(alias="convertToRobotedReason"),
        pydantic.Field(alias="convertToRobotedReason"),
    ] = None
    disallowed_reason: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="disallowedReason"), pydantic.Field(alias="disallowedReason")
    ] = None
    indexifembedded_reason: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="indexifembeddedReason"),
        pydantic.Field(
            alias="indexifembeddedReason",
            description="IMPORTANT: if you add a new field here, update the MergeRobotsInfo() function to merge the new field.",
        ),
    ] = None
    """
    IMPORTANT: if you add a new field here, update the MergeRobotsInfo() function to merge the new field.
    """

    max_image_preview: typing_extensions.Annotated[
        typing.Optional[IndexingConverterRobotsInfoMaxImagePreview],
        FieldMetadata(alias="maxImagePreview"),
        pydantic.Field(
            alias="maxImagePreview",
            description="Max image preview restriction applied to this data. A value of THUMBNAIL_UNSPECIFIED can be treated as though there is no restriction.",
        ),
    ] = None
    """
    Max image preview restriction applied to this data. A value of THUMBNAIL_UNSPECIFIED can be treated as though there is no restriction.
    """

    max_snippet_length: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="maxSnippetLength"),
        pydantic.Field(
            alias="maxSnippetLength",
            description="Max snippet preview restriction applied to this data. If this field is zero, it indicates that no snippet data can be displayed, therefore this field should be checked using has_max_snippet_length to determine if it was set.",
        ),
    ] = None
    """
    Max snippet preview restriction applied to this data. If this field is zero, it indicates that no snippet data can be displayed, therefore this field should be checked using has_max_snippet_length to determine if it was set.
    """

    noarchive_reason: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="noarchiveReason"), pydantic.Field(alias="noarchiveReason")
    ] = None
    nofollow_reason: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="nofollowReason"), pydantic.Field(alias="nofollowReason")
    ] = None
    noimageframeoverlay_reason: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="noimageframeoverlayReason"),
        pydantic.Field(alias="noimageframeoverlayReason"),
    ] = None
    noimageindex_reason: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="noimageindexReason"), pydantic.Field(alias="noimageindexReason")
    ] = None
    noindex_reason: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="noindexReason"),
        pydantic.Field(
            alias="noindexReason",
            description="Bit map of RobotedReasons values. When set to a non-zero value, the document should not be indexed or archived etc. based on the name of the tag.",
        ),
    ] = None
    """
    Bit map of RobotedReasons values. When set to a non-zero value, the document should not be indexed or archived etc. based on the name of the tag.
    """

    nopreview_reason: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="nopreviewReason"), pydantic.Field(alias="nopreviewReason")
    ] = None
    nosnippet_reason: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="nosnippetReason"), pydantic.Field(alias="nosnippetReason")
    ] = None
    notranslate_reason: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="notranslateReason"), pydantic.Field(alias="notranslateReason")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

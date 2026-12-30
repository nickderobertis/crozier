

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .indexing_converter_localized_alternate_name_annotation_source import (
    IndexingConverterLocalizedAlternateNameAnnotationSource,
)
from .indexing_converter_localized_alternate_name_device_match_info import (
    IndexingConverterLocalizedAlternateNameDeviceMatchInfo,
)
from .indexing_converter_localized_alternate_name_parsed_language import (
    IndexingConverterLocalizedAlternateNameParsedLanguage,
)


class IndexingConverterLocalizedAlternateName(UniversalBaseModel):
    annotation_source: typing_extensions.Annotated[
        typing.Optional[IndexingConverterLocalizedAlternateNameAnnotationSource],
        FieldMetadata(alias="annotationSource"),
        pydantic.Field(alias="annotationSource"),
    ] = None
    device_match_info: typing_extensions.Annotated[
        typing.Optional[IndexingConverterLocalizedAlternateNameDeviceMatchInfo],
        FieldMetadata(alias="deviceMatchInfo"),
        pydantic.Field(alias="deviceMatchInfo", description="Device match info calculated only by URL pattern."),
    ] = None
    """
    Device match info calculated only by URL pattern.
    """

    ecn_fp: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="ecnFp"),
        pydantic.Field(
            alias="ecnFp", description="Fp96 of webmirror ECN as of the last time the canonical was processed."
        ),
    ] = None
    """
    Fp96 of webmirror ECN as of the last time the canonical was processed.
    """

    feed_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="feedUrl"),
        pydantic.Field(alias="feedUrl", description="Populated if annotation_source is SITEMAP."),
    ] = None
    """
    Populated if annotation_source is SITEMAP.
    """

    language: typing.Optional[str] = None
    parsed_language: typing_extensions.Annotated[
        typing.Optional[IndexingConverterLocalizedAlternateNameParsedLanguage],
        FieldMetadata(alias="parsedLanguage"),
        pydantic.Field(alias="parsedLanguage", description="Parsed language and region code from language field."),
    ] = None
    """
    Parsed language and region code from language field.
    """

    parsed_region: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="parsedRegion"), pydantic.Field(alias="parsedRegion")
    ] = None
    url: typing.Optional[str] = None
    url_encoding: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="urlEncoding"),
        pydantic.Field(alias="urlEncoding", description="see webutil/urlencoding"),
    ] = None
    """
    see webutil/urlencoding
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

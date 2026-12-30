

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .indexing_converter_shingle_fingerprint import IndexingConverterShingleFingerprint


class CrawlerChangerateUrlVersion(UniversalBaseModel):
    """
    NEXT_TAG: 15
    """

    additional_changes_merged: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="additionalChangesMerged"),
        pydantic.Field(
            alias="additionalChangesMerged",
            description="Same as the field in UrlChange. This allows us to merge identical UrlVersions into a single UrlVersion.",
        ),
    ] = None
    """
    Same as the field in UrlChange. This allows us to merge identical UrlVersions into a single UrlVersion.
    """

    content_type: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="contentType"),
        pydantic.Field(alias="contentType", description="The content type of the page."),
    ] = None
    """
    The content type of the page.
    """

    is_ims_not_modified: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isImsNotModified"),
        pydantic.Field(alias="isImsNotModified", description="Whether this is an IMS response (a 304, not modified)."),
    ] = None
    """
    Whether this is an IMS response (a 304, not modified).
    """

    last_modified: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="lastModified"),
        pydantic.Field(alias="lastModified", description="The date from the LastModified header, if present."),
    ] = None
    """
    The date from the LastModified header, if present.
    """

    off_domain_links_checksum: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="offDomainLinksChecksum"),
        pydantic.Field(
            alias="offDomainLinksChecksum", description="The checksum of all the off-domain links on the page."
        ),
    ] = None
    """
    The checksum of all the off-domain links on the page.
    """

    off_domain_links_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="offDomainLinksCount"),
        pydantic.Field(alias="offDomainLinksCount", description="The count of all the off-domain links on the page."),
    ] = None
    """
    The count of all the off-domain links on the page.
    """

    on_domain_links_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="onDomainLinksCount"),
        pydantic.Field(
            alias="onDomainLinksCount",
            description="The count of all the on-domain links on the page. We aren't worried about the contents themselves, since they might often change (e.g., session ids). We assume that a change in the number of links is significant, however.",
        ),
    ] = None
    """
    The count of all the on-domain links on the page. We aren't worried about the contents themselves, since they might often change (e.g., session ids). We assume that a change in the number of links is significant, however.
    """

    shingle_simhash: typing_extensions.Annotated[
        typing.Optional[IndexingConverterShingleFingerprint],
        FieldMetadata(alias="shingleSimhash"),
        pydantic.Field(alias="shingleSimhash", description="The simhash value obtained from shingles."),
    ] = None
    """
    The simhash value obtained from shingles.
    """

    simhash: typing.Optional[str] = pydantic.Field(default=None)
    """
    The simhash-v1 value. The simhash-v1 is now deprecated and new UrlVersions should only populate simhash-v2. During migration phase from using simhash-v1 to simhash-v2, it is possible that previous UrlChange only contain simhash-v1 and the next UrlChange / UrlVersion could only contain simhash-v2. In this case, we skip that interval in our changerate computation. [go/changerate-simhash-v2-migration]
    """

    simhash_is_trusted: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="simhashIsTrusted"),
        pydantic.Field(alias="simhashIsTrusted", description="Whether the simhash-v1 should be trusted."),
    ] = None
    """
    Whether the simhash-v1 should be trusted.
    """

    simhash_v2: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="simhashV2"),
        pydantic.Field(alias="simhashV2", description="The simhash-v2 value."),
    ] = None
    """
    The simhash-v2 value.
    """

    simhash_v2is_trusted: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="simhashV2IsTrusted"),
        pydantic.Field(alias="simhashV2IsTrusted", description="Whether the simhash-v2 value should be trusted."),
    ] = None
    """
    Whether the simhash-v2 value should be trusted.
    """

    tile: typing.Optional[typing.List[int]] = pydantic.Field(default=None)
    """
    The tiles of the document body. We use int32s instead of int64s (the norm) in order to save space. Since rare inaccuracy doesn't really matter, we've decided this is an okay tradeoff.
    """

    timestamp: typing.Optional[int] = pydantic.Field(default=None)
    """
    The timestamp we crawled the page.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

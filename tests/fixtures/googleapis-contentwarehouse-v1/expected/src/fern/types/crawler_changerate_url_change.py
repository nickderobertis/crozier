

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .indexing_converter_shingle_fingerprint import IndexingConverterShingleFingerprint


class CrawlerChangerateUrlChange(UniversalBaseModel):
    """
    NEXT_TAG: 13
    """

    additional_changes_merged: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="additionalChangesMerged"),
        pydantic.Field(
            alias="additionalChangesMerged",
            description="Duplicate UrlChanges crawled within a specified time range will be merged together. UrlChanges are considered duplicates if the simhash, simhash_is_trusted, simhash_v2, simhash_v2_is_trusted, and shingle_simhash are the same. additional_changes_merged indiciates the number of duplicate UrlChanges merged into this UrlChange.",
        ),
    ] = None
    """
    Duplicate UrlChanges crawled within a specified time range will be merged together. UrlChanges are considered duplicates if the simhash, simhash_is_trusted, simhash_v2, simhash_v2_is_trusted, and shingle_simhash are the same. additional_changes_merged indiciates the number of duplicate UrlChanges merged into this UrlChange.
    """

    fractional_tile_change: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="fractionalTileChange"),
        pydantic.Field(
            alias="fractionalTileChange", description="Deprecated fields. The fraction of tiles (0 to 1) that changed."
        ),
    ] = None
    """
    Deprecated fields. The fraction of tiles (0 to 1) that changed.
    """

    interval: typing.Optional[int] = pydantic.Field(default=None)
    """
    The length in seconds of the change.
    """

    off_domain_links_change: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="offDomainLinksChange"),
        pydantic.Field(
            alias="offDomainLinksChange", description="Whether the content of the off-domain links changed."
        ),
    ] = None
    """
    Whether the content of the off-domain links changed.
    """

    off_domain_links_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="offDomainLinksCount"),
        pydantic.Field(alias="offDomainLinksCount", description="The new count of off-domain links, if they changed."),
    ] = None
    """
    The new count of off-domain links, if they changed.
    """

    on_domain_links_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="onDomainLinksCount"),
        pydantic.Field(
            alias="onDomainLinksCount", description="The new count of on-domain links, if the count changed."
        ),
    ] = None
    """
    The new count of on-domain links, if the count changed.
    """

    on_domain_links_count_change: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="onDomainLinksCountChange"),
        pydantic.Field(alias="onDomainLinksCountChange", description="Whether the number of on-domain links changed."),
    ] = None
    """
    Whether the number of on-domain links changed.
    """

    shingle_simhash: typing_extensions.Annotated[
        typing.Optional[IndexingConverterShingleFingerprint],
        FieldMetadata(alias="shingleSimhash"),
        pydantic.Field(alias="shingleSimhash", description="The old simhash value obtained from shingles."),
    ] = None
    """
    The old simhash value obtained from shingles.
    """

    simhash: typing.Optional[str] = pydantic.Field(default=None)
    """
    The simhash-v1 value. Use of simhash-v1 is deprecated, and newer UrlChange should only contain simhash-v2. During this transition period, UrlChange can contain either simhash or simhash_v2. It is possible that previous UrlChange only contain simhash-v1 and the next UrlChange only contain simhash-v2. In this case, we skip that interval in our changerate computation. [go/changerate-simhash-v2-migration]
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

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

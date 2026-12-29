

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .indexing_dups_computed_localized_alternate_names_locale_entry_device_match_info import (
    IndexingDupsComputedLocalizedAlternateNamesLocaleEntryDeviceMatchInfo,
)


class IndexingDupsComputedLocalizedAlternateNamesLocaleEntry(UniversalBaseModel):
    cluster_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="clusterId"),
        pydantic.Field(
            alias="clusterId",
            description="Cluster-ID of that locale entry. Not Populated if the message is part of a Cluster-Proto (e.g. when loaded as a signal). The data is being populated when the proto is used outside of the cluster context. For instance, when being used as a dups-computed-localized-alternate-name.",
        ),
    ] = None
    """
    Cluster-ID of that locale entry. Not Populated if the message is part of a Cluster-Proto (e.g. when loaded as a signal). The data is being populated when the proto is used outside of the cluster context. For instance, when being used as a dups-computed-localized-alternate-name.
    """

    device_match_info: typing_extensions.Annotated[
        typing.Optional[IndexingDupsComputedLocalizedAlternateNamesLocaleEntryDeviceMatchInfo],
        FieldMetadata(alias="deviceMatchInfo"),
        pydantic.Field(alias="deviceMatchInfo", description="Device match info calculated only by URL pattern."),
    ] = None
    """
    Device match info calculated only by URL pattern.
    """

    language: typing.Optional[str] = pydantic.Field(default=None)
    """
    Language/Region code. E.g. "en-US" or "de". Allowed values are language-region codes based on the W3C recommendation http://www.w3.org/TR/html401/struct/dirlang.html#langcodes
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    The alternate url representing the content for a specific language and region (or language only).
    """

    url_encoding: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="urlEncoding"),
        pydantic.Field(alias="urlEncoding", description="see webutil/urlencoding"),
    ] = None
    """
    see webutil/urlencoding
    """

    url_region_code: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="urlRegionCode"),
        pydantic.Field(
            alias="urlRegionCode",
            description="The region code that was extracted from the URL, either by the TLD or via a pattern (like 'en-ca' as a path element).. Always filled in if known, unlike the sometimes left out region part of the language field. Unknown Region Code",
        ),
    ] = None
    """
    The region code that was extracted from the URL, either by the TLD or via a pattern (like 'en-ca' as a path element).. Always filled in if known, unlike the sometimes left out region part of the language field. Unknown Region Code
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

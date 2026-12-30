

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .proto2bridge_message_set import Proto2BridgeMessageSet


class AnchorsAnchorSource(UniversalBaseModel):
    """
    attributes of the source document for the link
    """

    additional_info: typing_extensions.Annotated[
        typing.Optional[Proto2BridgeMessageSet],
        FieldMetadata(alias="additionalInfo"),
        pydantic.Field(
            alias="additionalInfo", description="Additional information related to the source, such as news hub info."
        ),
    ] = None
    """
    Additional information related to the source, such as news hub info.
    """

    cluster: typing.Optional[int] = pydantic.Field(default=None)
    """
    anchor++ cluster id
    """

    compressed_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="compressedUrl"),
        pydantic.Field(alias="compressedUrl", description="compressed source url"),
    ] = None
    """
    compressed source url
    """

    crawl_timestamp: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="crawlTimestamp"),
        pydantic.Field(alias="crawlTimestamp", description="Source page crawl timestamp."),
    ] = None
    """
    Source page crawl timestamp.
    """

    docid: typing.Optional[str] = pydantic.Field(default=None)
    """
    The docid field used to be "required", but it is now "optional" because it is not present when anchors are stored in webtable. When anchors are stored as part of docjoin files in the segment indexer, however, docid should be considered required.
    """

    doclength: typing.Optional[int] = pydantic.Field(default=None)
    """
    necessary for anything?
    """

    home_page_info: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="homePageInfo"),
        pydantic.Field(
            alias="homePageInfo",
            description="Information about if the source page is a home page. It can be one of the enum values defined in PerDocData::HomePageInfo (NOT_HOMEPAGE, NOT_TRUSTED, PARTIALLY_TRUSTED, and FULLY_TRUSTED).",
        ),
    ] = None
    """
    Information about if the source page is a home page. It can be one of the enum values defined in PerDocData::HomePageInfo (NOT_HOMEPAGE, NOT_TRUSTED, PARTIALLY_TRUSTED, and FULLY_TRUSTED).
    """

    indyrank: typing.Optional[int] = pydantic.Field(default=None)
    """
    uint16 scale
    """

    ipaddr: typing.Optional[int] = pydantic.Field(default=None)
    """
    DEPRECATED, use packed_ipaddress
    """

    language: typing.Optional[int] = pydantic.Field(default=None)
    """
    default -> English
    """

    linkhash: typing.Optional[str] = pydantic.Field(default=None)
    """
    0 -> no hash
    """

    local_country_codes: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="localCountryCodes"),
        pydantic.Field(
            alias="localCountryCodes",
            description="Countries to which the source page is local/most relevant; stored as III identifiers for country/region codes (see http://go/iii).",
        ),
    ] = None
    """
    Countries to which the source page is local/most relevant; stored as III identifiers for country/region codes (see http://go/iii).
    """

    nsr: typing.Optional[int] = pydantic.Field(default=None)
    """
    This NSR value has range [0,1000] and is the original value [0.0,1.0] multiplied by 1000 rounded to an integer.
    """

    outdegree: typing.Optional[int] = None
    outsites: typing.Optional[int] = pydantic.Field(default=None)
    """
    approx num of pointed-to sites
    """

    packed_ipaddress: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="packedIpaddress"),
        pydantic.Field(alias="packedIpaddress", description="string in IPAddress::ToPackedString() format."),
    ] = None
    """
    string in IPAddress::ToPackedString() format.
    """

    page_tags: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="pageTags"),
        pydantic.Field(
            alias="pageTags",
            description="Page tags are described by enum PageTag in PerDocData. Page tags are used in anchors to identify properties of the linking page. These are DEPRECATED: in the future, use link_tags instead. DEPRECATED",
        ),
    ] = None
    """
    Page tags are described by enum PageTag in PerDocData. Page tags are used in anchors to identify properties of the linking page. These are DEPRECATED: in the future, use link_tags instead. DEPRECATED
    """

    pagerank: typing.Optional[int] = pydantic.Field(default=None)
    """
    uint16 scale
    """

    pagerank_ns: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="pagerankNs"),
        pydantic.Field(alias="pagerankNs", description="unit16 scale"),
    ] = None
    """
    unit16 scale
    """

    seglanguage: typing.Optional[int] = pydantic.Field(default=None)
    """
    DEPRECATED
    """

    site: typing.Optional[str] = None
    spamrank: typing.Optional[int] = pydantic.Field(default=None)
    """
    uint16 scale
    """

    spamscore1: typing.Optional[int] = pydantic.Field(default=None)
    """
    deprecated, to be removed after October 20. 0-127 scale
    """

    spamscore2: typing.Optional[int] = pydantic.Field(default=None)
    """
    0-127 scale
    """

    webtable_key: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="webtableKey"),
        pydantic.Field(alias="webtableKey", description="Webtable key of source"),
    ] = None
    """
    Webtable key of source
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

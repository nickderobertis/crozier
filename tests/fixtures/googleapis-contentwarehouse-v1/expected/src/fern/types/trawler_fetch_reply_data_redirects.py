

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .trawler_crawl_times import TrawlerCrawlTimes
from .trawler_fetch_body_data import TrawlerFetchBodyData
from .trawler_fetch_reply_data_redirects_hop_reuse_info import TrawlerFetchReplyDataRedirectsHopReuseInfo
from .trawler_fetch_reply_data_redirects_hsts_info import TrawlerFetchReplyDataRedirectsHstsInfo
from .trawler_fetch_reply_data_redirects_type import TrawlerFetchReplyDataRedirectsType
from .trawler_tcpip_info import TrawlerTcpipInfo


class TrawlerFetchReplyDataRedirects(UniversalBaseModel):
    """
    The sequence of redirects fetched, if applicable. This includes url plus stats for each hop after the first hop. NOTE: This can be one redirect longer than the chain of redirects *followed*, in the case where there was a redirect at the end of the chain that the fetcher detected but did not follow.
    """

    bad_ssl_certificate: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="BadSSLCertificate"),
        pydantic.Field(
            alias="BadSSLCertificate",
            description="The server SSL certificate chain in SSLCertificateInfo protobuf format. See this field in FetchReplyData (i.e., the initial hop) for more description on when it will be populated.",
        ),
    ] = None
    """
    The server SSL certificate chain in SSLCertificateInfo protobuf format. See this field in FetchReplyData (i.e., the initial hop) for more description on when it will be populated.
    """

    crawl_times: typing_extensions.Annotated[
        typing.Optional[TrawlerCrawlTimes],
        FieldMetadata(alias="CrawlTimes"),
        pydantic.Field(alias="CrawlTimes", description="Per redirect hop timestamps. This"),
    ] = None
    """
    Per redirect hop timestamps. This
    """

    download_time: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="DownloadTime"),
        pydantic.Field(alias="DownloadTime", description="Download time of this fetch (ms)"),
    ] = None
    """
    Download time of this fetch (ms)
    """

    endpoints: typing_extensions.Annotated[
        typing.Optional[TrawlerTcpipInfo],
        FieldMetadata(alias="Endpoints"),
        pydantic.Field(alias="Endpoints", description="## stats If fetched, ip info."),
    ] = None
    """
    ## stats If fetched, ip info.
    """

    hsts_info: typing_extensions.Annotated[
        typing.Optional[TrawlerFetchReplyDataRedirectsHstsInfo],
        FieldMetadata(alias="HSTSInfo"),
        pydantic.Field(
            alias="HSTSInfo",
            description="This specifies if the url in a redirect was rewritten to HTTPS because of an HSTS policy for the domain. See comments on FetchReplyData.HSTSInfo for how this field's values. A redirect that was rewritten with HSTS will have HSTS_STATUS_REWRITTEN ## here.",
        ),
    ] = None
    """
    This specifies if the url in a redirect was rewritten to HTTPS because of an HSTS policy for the domain. See comments on FetchReplyData.HSTSInfo for how this field's values. A redirect that was rewritten with HSTS will have HSTS_STATUS_REWRITTEN ## here.
    """

    http_response_code: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="HTTPResponseCode"),
        pydantic.Field(
            alias="HTTPResponseCode",
            description="The HTTP response code for this hop. We need this since multiple response codes may have the same redirect type (e.g., 302 and 307 are both REDIRECT_TEMPORARILY), but clients may want to know which one was received. Note this is set only for the hops that are followed (i.e., TargetUrl is present). If the last redirect hop was not followed the fetch status will be URL_NOT_FOLLOWED, and the response code will be in the top level ProtocolResponse field.",
        ),
    ] = None
    """
    The HTTP response code for this hop. We need this since multiple response codes may have the same redirect type (e.g., 302 and 307 are both REDIRECT_TEMPORARILY), but clients may want to know which one was received. Note this is set only for the hops that are followed (i.e., TargetUrl is present). If the last redirect hop was not followed the fetch status will be URL_NOT_FOLLOWED, and the response code will be in the top level ProtocolResponse field.
    """

    hop_page_no_index_info: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="HopPageNoIndexInfo"),
        pydantic.Field(
            alias="HopPageNoIndexInfo",
            description='Extra trawler::PageNoIndexInfo for this hop. Integer: ORed together bits from trawler::PageNoIndexInfo. The information specified by this field comes from the http header or content of the source url, not the "TargetUrl" in this Redirects group.',
        ),
    ] = None
    """
    Extra trawler::PageNoIndexInfo for this hop. Integer: ORed together bits from trawler::PageNoIndexInfo. The information specified by this field comes from the http header or content of the source url, not the "TargetUrl" in this Redirects group.
    """

    hop_reuse_info: typing_extensions.Annotated[
        typing.Optional[TrawlerFetchReplyDataRedirectsHopReuseInfo],
        FieldMetadata(alias="HopReuseInfo"),
        pydantic.Field(
            alias="HopReuseInfo", description="trawler::ReuseInfo with status of IMS/IMF/cache query, for this hop."
        ),
    ] = None
    """
    trawler::ReuseInfo with status of IMS/IMF/cache query, for this hop.
    """

    hop_robots_info: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="HopRobotsInfo"),
        pydantic.Field(
            alias="HopRobotsInfo",
            description="Extra trawler::RobotsInfo for this hop. Integer: ORed together bits from trawler::RobotsInfo",
        ),
    ] = None
    """
    Extra trawler::RobotsInfo for this hop. Integer: ORed together bits from trawler::RobotsInfo
    """

    host_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="HostId"),
        pydantic.Field(alias="HostId", description="If known, the hostid for this hop"),
    ] = None
    """
    If known, the hostid for this hop
    """

    http_request_headers: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="HttpRequestHeaders"),
        pydantic.Field(
            alias="HttpRequestHeaders",
            description="The http headers we sent for fetching this redirect hop. Not normally filled in, unless FetchParams.WantSentHeaders is set.",
        ),
    ] = None
    """
    The http headers we sent for fetching this redirect hop. Not normally filled in, unless FetchParams.WantSentHeaders is set.
    """

    http_response_headers: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="HttpResponseHeaders"),
        pydantic.Field(
            alias="HttpResponseHeaders",
            description="The http headers we received from this redirect hop. Trawler does not fill this in; this is intended as a placeholder for crawls like webmirror that fill in and want to track this across redirect hops.",
        ),
    ] = None
    """
    The http headers we received from this redirect hop. Trawler does not fill this in; this is intended as a placeholder for crawls like webmirror that fill in and want to track this across redirect hops.
    """

    raw_target_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="RawTargetUrl"),
        pydantic.Field(alias="RawTargetUrl", description="bytes: can contain bad encoding."),
    ] = None
    """
    bytes: can contain bad encoding.
    """

    refresh_time: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="RefreshTime"),
        pydantic.Field(alias="RefreshTime", description="Refresh time in meta redirect tag"),
    ] = None
    """
    Refresh time in meta redirect tag
    """

    robots_txt: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="RobotsTxt"),
        pydantic.Field(
            alias="RobotsTxt",
            description="The robots.txt we used for this fetch. Not normally filled in unless WantRobotsBody is set.",
        ),
    ] = None
    """
    The robots.txt we used for this fetch. Not normally filled in unless WantRobotsBody is set.
    """

    source_body: typing_extensions.Annotated[
        typing.Optional[TrawlerFetchBodyData],
        FieldMetadata(alias="SourceBody"),
        pydantic.Field(
            alias="SourceBody",
            description="For meta-redirects, this field may contain the body of the source document. Currently only filled client side and not implemented (yet) for server-side redirects.",
        ),
    ] = None
    """
    For meta-redirects, this field may contain the body of the source document. Currently only filled client side and not implemented (yet) for server-side redirects.
    """

    target_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="TargetUrl"),
        pydantic.Field(
            alias="TargetUrl",
            description="Difference between the following two fields: TargetUrl is set when we have followed the redirect target, and the url is canonicalized. RawTargetUrl is set in either of the following two cases: (1) The url has not be been followed. For example, the redirect is intended to be handled by the client. In the fetch reply response, you will see the url's status as URL_NOT_FOLLOWED-NOT_FOLLOWED*. (2) The extracted redirect url is different from its *canonicalized* form. For example, if the target url contains fragments, then this RawTargetUrl will have the fragments. Redirect target",
        ),
    ] = None
    """
    Difference between the following two fields: TargetUrl is set when we have followed the redirect target, and the url is canonicalized. RawTargetUrl is set in either of the following two cases: (1) The url has not be been followed. For example, the redirect is intended to be handled by the client. In the fetch reply response, you will see the url's status as URL_NOT_FOLLOWED-NOT_FOLLOWED*. (2) The extracted redirect url is different from its *canonicalized* form. For example, if the target url contains fragments, then this RawTargetUrl will have the fragments. Redirect target
    """

    type: typing_extensions.Annotated[
        typing.Optional[TrawlerFetchReplyDataRedirectsType],
        FieldMetadata(alias="Type"),
        pydantic.Field(alias="Type", description="URL and redirect type"),
    ] = None
    """
    URL and redirect type
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .trawler_client_service_info import TrawlerClientServiceInfo
from .trawler_crawl_times import TrawlerCrawlTimes
from .trawler_event import TrawlerEvent
from .trawler_fetch_reply_data_crawl_dates import TrawlerFetchReplyDataCrawlDates
from .trawler_fetch_reply_data_delivery_report import TrawlerFetchReplyDataDeliveryReport
from .trawler_fetch_reply_data_fetch_stats import TrawlerFetchReplyDataFetchStats
from .trawler_fetch_reply_data_hop_reuse_info import TrawlerFetchReplyDataHopReuseInfo
from .trawler_fetch_reply_data_hsts_info import TrawlerFetchReplyDataHstsInfo
from .trawler_fetch_reply_data_http_header import TrawlerFetchReplyDataHttpHeader
from .trawler_fetch_reply_data_http_protocol import TrawlerFetchReplyDataHttpProtocol
from .trawler_fetch_reply_data_http_version import TrawlerFetchReplyDataHttpVersion
from .trawler_fetch_reply_data_partial_response import TrawlerFetchReplyDataPartialResponse
from .trawler_fetch_reply_data_protocol_response import TrawlerFetchReplyDataProtocolResponse
from .trawler_fetch_reply_data_redirects import TrawlerFetchReplyDataRedirects
from .trawler_fetch_reply_data_reuse_info import TrawlerFetchReplyDataReuseInfo
from .trawler_fetch_reply_data_traffic_type import TrawlerFetchReplyDataTrafficType
from .trawler_fetch_reply_data_web_io_info import TrawlerFetchReplyDataWebIoInfo
from .trawler_fetch_status import TrawlerFetchStatus
from .trawler_host_bucket_data import TrawlerHostBucketData
from .trawler_policy_data import TrawlerPolicyData
from .trawler_tcpip_info import TrawlerTcpipInfo
from .trawler_throttle_client_data import TrawlerThrottleClientData
from .trawler_trawler_private_fetch_reply_data import TrawlerTrawlerPrivateFetchReplyData


class TrawlerFetchReplyData(UniversalBaseModel):
    """
    Fetcher -> FetchClient FetchReplyData is the metadata for a reply from a FetchRequest. For metadata + document body, FetchReply is further below. NOTE: FetchReplyData (and FetchReply) is the output interface from Multiverse. Teams outside Multiverse/Trawler should not create fake FetchReplies. Trawler: When adding new fields here, it is recommended that at least the following be rebuilt and pushed: - cron_fetcher_index mapreduces: so that UrlReplyIndex, etc. retain the new fields - tlookup, tlookup_server: want to be able to return the new fields - logviewer, fetchutil: annoying to get back 'tag88:' in results -------------------------- Next Tag: 125 -----------------------
    """

    bad_ssl_certificate: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="BadSSLCertificate"),
        pydantic.Field(
            alias="BadSSLCertificate",
            description="This field, if non-empty, contains the SSL certificate chain from the server. The filed should be serialized SSLCertificateInfo protobuf, although it used to be text format. Hence, one should ideally use trawler::CertificateUtil to check this field and understand in more detail. This field is populated in two cases: (1) something is wrong with the server certificate and we cannot verify the server's identity. In this case the URL most likely won't display in a browser; (2) if you turned on WantSSLCertificateChain in the FetchRequest. In this case the server certificate may be perfectly fine (despite the field name). This is for the initial hop; additional hops are in Redirects group.",
        ),
    ] = None
    """
    This field, if non-empty, contains the SSL certificate chain from the server. The filed should be serialized SSLCertificateInfo protobuf, although it used to be text format. Hence, one should ideally use trawler::CertificateUtil to check this field and understand in more detail. This field is populated in two cases: (1) something is wrong with the server certificate and we cannot verify the server's identity. In this case the URL most likely won't display in a browser; (2) if you turned on WantSSLCertificateChain in the FetchRequest. In this case the server certificate may be perfectly fine (despite the field name). This is for the initial hop; additional hops are in Redirects group.
    """

    client_service_info: typing_extensions.Annotated[
        typing.Optional[TrawlerClientServiceInfo],
        FieldMetadata(alias="ClientServiceInfo"),
        pydantic.Field(
            alias="ClientServiceInfo",
            description="Some client specific data that's set by client in the FetchRequest, and we just copy it here verbatim. This is similar to ClientInfo that we copy from FetchRequest to FetchReply, but this is copied to FetchReplyData, thus stored in trawler logs so can be useful for debugging cases.",
        ),
    ] = None
    """
    Some client specific data that's set by client in the FetchRequest, and we just copy it here verbatim. This is similar to ClientInfo that we copy from FetchRequest to FetchReply, but this is copied to FetchReplyData, thus stored in trawler logs so can be useful for debugging cases.
    """

    compressed_body: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="CompressedBody"),
        pydantic.Field(alias="CompressedBody", description="Is the associated body compressed ?"),
    ] = None
    """
    Is the associated body compressed ?
    """

    crawl_times: typing_extensions.Annotated[
        typing.Optional[TrawlerCrawlTimes], FieldMetadata(alias="CrawlTimes"), pydantic.Field(alias="CrawlTimes")
    ] = None
    dns_host: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="DNSHost"),
        pydantic.Field(
            alias="DNSHost",
            description="Sometimes the hostid and destination IP in the FetchReplyData are not for the hostname in the url. If that's the case DNSHost will be the host that we have used when resolving hostid and DNS. Right now there are two cases: (1) malware team provides a proxy IP:Port to us, so DNSHost will be the proxy IP; and (2) PSS team provides a reference DNS host; so DNSHost will be the reference DNS host.",
        ),
    ] = None
    """
    Sometimes the hostid and destination IP in the FetchReplyData are not for the hostname in the url. If that's the case DNSHost will be the host that we have used when resolving hostid and DNS. Right now there are two cases: (1) malware team provides a proxy IP:Port to us, so DNSHost will be the proxy IP; and (2) PSS team provides a reference DNS host; so DNSHost will be the reference DNS host.
    """

    download_time: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="DownloadTime"),
        pydantic.Field(
            alias="DownloadTime",
            description="The download time for this fetch (ms). This is the RTT time between fetcher and HOPE, note it does not include time from redirects, just initial hop. If you want the sum of the DownloadTime values for all fetches in the redirect chain, then use the DownLoadTime value in the FetchStats.",
        ),
    ] = None
    """
    The download time for this fetch (ms). This is the RTT time between fetcher and HOPE, note it does not include time from redirects, just initial hop. If you want the sum of the DownloadTime values for all fetches in the redirect chain, then use the DownLoadTime value in the FetchStats.
    """

    egress_region: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="EgressRegion"),
        pydantic.Field(alias="EgressRegion", description="If present, the edge region that we have used."),
    ] = None
    """
    If present, the edge region that we have used.
    """

    eligible_geo_crawl_egress_region: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="EligibleGeoCrawlEgressRegion"),
        pydantic.Field(
            alias="EligibleGeoCrawlEgressRegion",
            description='If present, it means this host might be eligible for geo crawl. However, this does not mean we enable geo-crawl for this request. Check "GeoCrawlEgressRegion" instead to see if this fetch is conducted via geo crawl.',
        ),
    ] = None
    """
    If present, it means this host might be eligible for geo crawl. However, this does not mean we enable geo-crawl for this request. Check "GeoCrawlEgressRegion" instead to see if this fetch is conducted via geo crawl.
    """

    endpoints: typing_extensions.Annotated[
        typing.Optional[TrawlerTcpipInfo],
        FieldMetadata(alias="Endpoints"),
        pydantic.Field(
            alias="Endpoints",
            description="------- If fetched, the IP from which we fetched, as well as source IP and ports. It is recommended to use trawler::DestinationIP()/HasDestinationIP() accessors, which return a proper IPAddress.",
        ),
    ] = None
    """
    ------- If fetched, the IP from which we fetched, as well as source IP and ports. It is recommended to use trawler::DestinationIP()/HasDestinationIP() accessors, which return a proper IPAddress.
    """

    events: typing_extensions.Annotated[
        typing.Optional[typing.List[TrawlerEvent]], FieldMetadata(alias="Events"), pydantic.Field(alias="Events")
    ] = None
    fetch_pattern_fp: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="FetchPatternFp"),
        pydantic.Field(
            alias="FetchPatternFp",
            description="With the introduction of fetch pattern based hostload exceptions, one hostid may have multiple hostload buckets, each with its own hostload. In this case, FetchPatternFp will be set to identify the hostload bucket within the hostid. Note this field is only meaningful for the HostBucketData which is recorded only when the client requests to have as part of reply. However, this field is useful for certain stats gathering, so we choose to always record it if its value is available during the fetch.",
        ),
    ] = None
    """
    With the introduction of fetch pattern based hostload exceptions, one hostid may have multiple hostload buckets, each with its own hostload. In this case, FetchPatternFp will be set to identify the hostload bucket within the hostid. Note this field is only meaningful for the HostBucketData which is recorded only when the client requests to have as part of reply. However, this field is useful for certain stats gathering, so we choose to always record it if its value is available during the fetch.
    """

    floo_egress_region: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="FlooEgressRegion"),
        pydantic.Field(
            alias="FlooEgressRegion",
            description="If present, fetch was conducted using floonet and this is the location of floonet egress point we used.",
        ),
    ] = None
    """
    If present, fetch was conducted using floonet and this is the location of floonet egress point we used.
    """

    geo_crawl_egress_region: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="GeoCrawlEgressRegion"),
        pydantic.Field(
            alias="GeoCrawlEgressRegion",
            description="If present, the last hop of the fetch was conducted using floonet and this is the location of floonet egress point. It is different from EgressRegion and FlooEgressREgion because it is a Trawler transparent routing configured in the geo crawl rules(go/da-geo-crawl).",
        ),
    ] = None
    """
    If present, the last hop of the fetch was conducted using floonet and this is the location of floonet egress point. It is different from EgressRegion and FlooEgressREgion because it is a Trawler transparent routing configured in the geo crawl rules(go/da-geo-crawl).
    """

    geo_crawl_fallback: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="GeoCrawlFallback"),
        pydantic.Field(
            alias="GeoCrawlFallback",
            description="Whether we fallback from geo crawl to local crawl during fetch. The fallback could happen in any hops and there can be at most one fallback because once fallback happens, we will not try geo-crawl anymore.",
        ),
    ] = None
    """
    Whether we fallback from geo crawl to local crawl during fetch. The fallback could happen in any hops and there can be at most one fallback because once fallback happens, we will not try geo-crawl anymore.
    """

    geo_crawl_location_attempted: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="GeoCrawlLocationAttempted"),
        pydantic.Field(
            alias="GeoCrawlLocationAttempted",
            description="Set only when GeoCrawlFallback is true. Logs the geo crawl location we attempted but failed for this request.",
        ),
    ] = None
    """
    Set only when GeoCrawlFallback is true. Logs the geo crawl location we attempted but failed for this request.
    """

    hsts_info: typing_extensions.Annotated[
        typing.Optional[TrawlerFetchReplyDataHstsInfo],
        FieldMetadata(alias="HSTSInfo"),
        pydantic.Field(
            alias="HSTSInfo",
            description="Set to: o HSTS_STATUS_NONE if there was no HSTS policy match for the URL's host. o HSTS_STATUS_AVAILABLE if there was an HSTS policy, but the URL was not rewritten from HTTP to HTTPS because enable_hsts was not set in client capability config. o HSTS_STATUS_REWRITTEN if the HSTS policy was followed and url was rewritten from HTTP to HTTPS. This field only pertains to the current URL fetch and does not explain a redirect's HSTS status. However, FetchReplyData.Redirects have their own HSTSInfo.",
        ),
    ] = None
    """
    Set to: o HSTS_STATUS_NONE if there was no HSTS policy match for the URL's host. o HSTS_STATUS_AVAILABLE if there was an HSTS policy, but the URL was not rewritten from HTTP to HTTPS because enable_hsts was not set in client capability config. o HSTS_STATUS_REWRITTEN if the HSTS policy was followed and url was rewritten from HTTP to HTTPS. This field only pertains to the current URL fetch and does not explain a redirect's HSTS status. However, FetchReplyData.Redirects have their own HSTSInfo.
    """

    http_trailers: typing_extensions.Annotated[
        typing.Optional[typing.List[TrawlerFetchReplyDataHttpHeader]],
        FieldMetadata(alias="HTTPTrailers"),
        pydantic.Field(alias="HTTPTrailers", description="The received HTTP trailers if available."),
    ] = None
    """
    The received HTTP trailers if available.
    """

    hop_cache_key_for_lookup: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="HopCacheKeyForLookup"),
        pydantic.Field(
            alias="HopCacheKeyForLookup",
            description="Returns the cache key used when doing cache lookup/update, on a per-hop basis (initial hop) Note this field will not be set if cache lookup/update is disabled/skipped.",
        ),
    ] = None
    """
    Returns the cache key used when doing cache lookup/update, on a per-hop basis (initial hop) Note this field will not be set if cache lookup/update is disabled/skipped.
    """

    hop_cache_key_for_update: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="HopCacheKeyForUpdate"), pydantic.Field(alias="HopCacheKeyForUpdate")
    ] = None
    hop_reuse_info: typing_extensions.Annotated[
        typing.Optional[TrawlerFetchReplyDataHopReuseInfo],
        FieldMetadata(alias="HopReuseInfo"),
        pydantic.Field(
            alias="HopReuseInfo",
            description="Returns trawler::ReuseInfo with status of IMS/IMF/cache query, on a per-hop basis (initial hop) For example, if the URL redirect chain is [URL A] --> [URL B] --> [URL C], this field stores the reuse info of [URL A].",
        ),
    ] = None
    """
    Returns trawler::ReuseInfo with status of IMS/IMF/cache query, on a per-hop basis (initial hop) For example, if the URL redirect chain is [URL A] --> [URL B] --> [URL C], this field stores the reuse info of [URL A].
    """

    hop_robots_info: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="HopRobotsInfo"),
        pydantic.Field(
            alias="HopRobotsInfo",
            description="Extra information in robots.txt for this page (integer: or'ed together of type trawler::RobotsInfo) on a per-hop basis (initial hop)",
        ),
    ] = None
    """
    Extra information in robots.txt for this page (integer: or'ed together of type trawler::RobotsInfo) on a per-hop basis (initial hop)
    """

    host_bucket_data: typing_extensions.Annotated[
        typing.Optional[TrawlerHostBucketData],
        FieldMetadata(alias="HostBucketData"),
        pydantic.Field(
            alias="HostBucketData",
            description="Data about the host bucket this request is in (if desired) Please talk with Trawler team before considering using this, since what we fill in here is subject to change.",
        ),
    ] = None
    """
    Data about the host bucket this request is in (if desired) Please talk with Trawler team before considering using this, since what we fill in here is subject to change.
    """

    host_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="HostId"),
        pydantic.Field(
            alias="HostId", description="If known, the trawler::HostId that identifies the host (initial hop)."
        ),
    ] = None
    """
    If known, the trawler::HostId that identifies the host (initial hop).
    """

    http_protocol: typing_extensions.Annotated[
        typing.Optional[TrawlerFetchReplyDataHttpProtocol],
        FieldMetadata(alias="HttpProtocol"),
        pydantic.Field(
            alias="HttpProtocol",
            description="The http protocol we send to fetch this URL. This will only be set if the request is using http",
        ),
    ] = None
    """
    The http protocol we send to fetch this URL. This will only be set if the request is using http
    """

    http_request_headers: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="HttpRequestHeaders"),
        pydantic.Field(
            alias="HttpRequestHeaders",
            description="The HTTP headers we sent to fetch this URL (initial hop). Not normally filled in, unless FetchParams.WantSentHeaders is set.",
        ),
    ] = None
    """
    The HTTP headers we sent to fetch this URL (initial hop). Not normally filled in, unless FetchParams.WantSentHeaders is set.
    """

    http_response_headers: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="HttpResponseHeaders"),
        pydantic.Field(
            alias="HttpResponseHeaders",
            description="HTTP headers from the response (initial hop). Trawler does not fill this in; this is intended as a placeholder for crawls like webmirror that fill in and want to track this across redirect hops.",
        ),
    ] = None
    """
    HTTP headers from the response (initial hop). Trawler does not fill this in; this is intended as a placeholder for crawls like webmirror that fill in and want to track this across redirect hops.
    """

    http_version: typing_extensions.Annotated[
        typing.Optional[TrawlerFetchReplyDataHttpVersion],
        FieldMetadata(alias="HttpVersion"),
        pydantic.Field(alias="HttpVersion", description="Stores the HTTP version we used in the final hop."),
    ] = None
    """
    Stores the HTTP version we used in the final hop.
    """

    id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="ID"),
        pydantic.Field(
            alias="ID",
            description="Same as the ID of the matching request (used for matching internal fetchclient data in request/reply)",
        ),
    ] = None
    """
    Same as the ID of the matching request (used for matching internal fetchclient data in request/reply)
    """

    last_url_status: typing_extensions.Annotated[
        typing.Optional[TrawlerFetchStatus],
        FieldMetadata(alias="LastUrlStatus"),
        pydantic.Field(alias="LastUrlStatus", description="Crawl status of the last url on chain"),
    ] = None
    """
    Crawl status of the last url on chain
    """

    policy_data: typing_extensions.Annotated[
        typing.Optional[typing.List[TrawlerPolicyData]],
        FieldMetadata(alias="PolicyData"),
        pydantic.Field(
            alias="PolicyData",
            description='Trawler can optionally add a policy label to a FetchReply. Some uses: - "spam" label via trawler_site_info - "roboted:googlebot" label as a signal to crawls supporting multiple useragents that it\'s not safe to share the fetch replies with googlebot crawls.',
        ),
    ] = None
    """
    Trawler can optionally add a policy label to a FetchReply. Some uses: - "spam" label via trawler_site_info - "roboted:googlebot" label as a signal to crawls supporting multiple useragents that it's not safe to share the fetch replies with googlebot crawls.
    """

    post_data: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="PostData"),
        pydantic.Field(
            alias="PostData",
            description="If the fetch uses HTTP POST, PUT, or PATCH protocol, and WantPostData is true, the POST data will be copied here. This is only for initial hop. If there are redirects, HTTP POST will be changed to GET on subsequent hops, and the PostData will be cleared. There is only one exception, if the HTTP response code to the POST request is 307 (a new code introduced in RFC7321, sec. 6.4.7), we will preserve the request method and the PostData for the next hop.",
        ),
    ] = None
    """
    If the fetch uses HTTP POST, PUT, or PATCH protocol, and WantPostData is true, the POST data will be copied here. This is only for initial hop. If there are redirects, HTTP POST will be changed to GET on subsequent hops, and the PostData will be cleared. There is only one exception, if the HTTP response code to the POST request is 307 (a new code introduced in RFC7321, sec. 6.4.7), we will preserve the request method and the PostData for the next hop.
    """

    predicted_download_time_ms: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="PredictedDownloadTimeMs"),
        pydantic.Field(
            alias="PredictedDownloadTimeMs",
            description="This is available only if a fetch results in TIMEOUT_WEB, and we were able to predict, based on content length and bandwidth we were using, how much time (in ms) would be needed to download the entire content.",
        ),
    ] = None
    """
    This is available only if a fetch results in TIMEOUT_WEB, and we were able to predict, based on content length and bandwidth we were using, how much time (in ms) would be needed to download the entire content.
    """

    protocol_version_fallback: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="ProtocolVersionFallback"),
        pydantic.Field(
            alias="ProtocolVersionFallback",
            description="Whether we fallback from HTTP/2 to HTTP/1.1 during fetch. The fallback could happen in any hops and there can be at most one fallback because once fallback happens, we will not try HTTP/2 anymore.",
        ),
    ] = None
    """
    Whether we fallback from HTTP/2 to HTTP/1.1 during fetch. The fallback could happen in any hops and there can be at most one fallback because once fallback happens, we will not try HTTP/2 anymore.
    """

    redirect_source_fetch_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="RedirectSourceFetchId"),
        pydantic.Field(
            alias="RedirectSourceFetchId",
            description="If this fetch was a result of a redirect, we populate the parent ID here.",
        ),
    ] = None
    """
    If this fetch was a result of a redirect, we populate the parent ID here.
    """

    requestor_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="RequestorID"),
        pydantic.Field(
            alias="RequestorID",
            description="RequestorId is the same on as in the request that triggers this reply -- mainly for diagnostics purpose",
        ),
    ] = None
    """
    RequestorId is the same on as in the request that triggers this reply -- mainly for diagnostics purpose
    """

    requestor_ip_address_packed: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="RequestorIPAddressPacked"),
        pydantic.Field(
            alias="RequestorIPAddressPacked",
            description="Machine that sent Trawler this request, for logging. An IPAddress object, packed as a string.",
        ),
    ] = None
    """
    Machine that sent Trawler this request, for logging. An IPAddress object, packed as a string.
    """

    reuse_info: typing_extensions.Annotated[
        typing.Optional[TrawlerFetchReplyDataReuseInfo],
        FieldMetadata(alias="ReuseInfo"),
        pydantic.Field(
            alias="ReuseInfo",
            description="-------- Returns trawler::ReuseInfo with status of IMS/IMF/cache query. Consider using HopReuseInfo instead, which has per-redirect hop detail. If there's URL redirection, this field stores the reuse info of the last hop. For example, if the and URL redirect chain is [URL A] --> [URL B] --> [URL C], this field stores the reuse info of [URL C].",
        ),
    ] = None
    """
    -------- Returns trawler::ReuseInfo with status of IMS/IMF/cache query. Consider using HopReuseInfo instead, which has per-redirect hop detail. If there's URL redirection, this field stores the reuse info of the last hop. For example, if the and URL redirect chain is [URL A] --> [URL B] --> [URL C], this field stores the reuse info of [URL C].
    """

    robots_info: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="RobotsInfo"),
        pydantic.Field(
            alias="RobotsInfo",
            description="Extra information in robots.txt for this page (ORed together bits from trawler::RobotsInfo). e.g. nosnippet vs. noarchive vs nofollow vs noindex vs disallow Consider using HopRobotsInfo instead, which has per-redirect hop detail.",
        ),
    ] = None
    """
    Extra information in robots.txt for this page (ORed together bits from trawler::RobotsInfo). e.g. nosnippet vs. noarchive vs nofollow vs noindex vs disallow Consider using HopRobotsInfo instead, which has per-redirect hop detail.
    """

    robots_status: typing_extensions.Annotated[
        typing.Optional[TrawlerFetchStatus],
        FieldMetadata(alias="RobotsStatus"),
        pydantic.Field(
            alias="RobotsStatus",
            description="Status of the robots.txt fetch. Currently, this is present if: - Certain robots error cases, such as URL_TIMEOUT-TIMEOUT_ROBOTS or URL_UNREACHABLE-UNREACHABLE_ROBOTS_ERROR. - If WantRobotsBody is set in the FetchParams.",
        ),
    ] = None
    """
    Status of the robots.txt fetch. Currently, this is present if: - Certain robots error cases, such as URL_TIMEOUT-TIMEOUT_ROBOTS or URL_UNREACHABLE-UNREACHABLE_ROBOTS_ERROR. - If WantRobotsBody is set in the FetchParams.
    """

    robots_txt: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="RobotsTxt"),
        pydantic.Field(
            alias="RobotsTxt",
            description="The robots.txt we used for this URL (initial hop). Not normally filled in unless WantRobotsBody is set. This is mostly for debugging purposes and should not be used for large volumes of traffic.",
        ),
    ] = None
    """
    The robots.txt we used for this URL (initial hop). Not normally filled in unless WantRobotsBody is set. This is mostly for debugging purposes and should not be used for large volumes of traffic.
    """

    status: typing_extensions.Annotated[
        typing.Optional[TrawlerFetchStatus],
        FieldMetadata(alias="Status"),
        pydantic.Field(
            alias="Status",
            description="Status of the fetch - refers to the final status at the end of the redirect chain.",
        ),
    ] = None
    """
    Status of the fetch - refers to the final status at the end of the redirect chain.
    """

    throttle_client: typing_extensions.Annotated[
        typing.Optional[TrawlerThrottleClientData],
        FieldMetadata(alias="ThrottleClient"),
        pydantic.Field(
            alias="ThrottleClient", description="If present, Client API will enforce the contained constraints"
        ),
    ] = None
    """
    If present, Client API will enforce the contained constraints
    """

    thrown_away_bytes: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="ThrownAwayBytes"),
        pydantic.Field(
            alias="ThrownAwayBytes",
            description="Sometimes we throw away content because we cannot store it in the internal buffers. These is how many bytes we have thrown away for this factor.",
        ),
    ] = None
    """
    Sometimes we throw away content because we cannot store it in the internal buffers. These is how many bytes we have thrown away for this factor.
    """

    timestamp_in_ms: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="TimestampInMS"),
        pydantic.Field(
            alias="TimestampInMS",
            description="When this reply came back from fetcher NOTE: TimestampInMS is used for internal debugging. To see when a document was crawled, check CrawlDates.",
        ),
    ] = None
    """
    When this reply came back from fetcher NOTE: TimestampInMS is used for internal debugging. To see when a document was crawled, check CrawlDates.
    """

    total_fetched_size: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="TotalFetchedSize"),
        pydantic.Field(
            alias="TotalFetchedSize",
            description="How many raw bytes we read from the connection to the server when we fetched the page. Includes everything: HTTP headers, overhead for HTTP chunked encoding, whatever compressed/uncompressed form (i.e. gzip/deflate accept-encoding) the content was sent in, etc. This is NOT the same as the size of the uncompressed FetchReply::Body - if the webserver used gzip encoding, this value might be much smaller, since it only counts the compressed wire size. To illustrate, think of 3 sizes: 1) TotalFetchedSize - amount Trawler read over the wire from the server. If they used gzip/deflate, this might be 4-5x smaller than the body. 2) UnTruncatedSize/CutoffSize - how big is the full document, after uncompressing any gzip/deflate encoding? If truncated, this is reflected in CutoffSize. 3) FetchReply::Body size - most crawls enable Trawler compression to save storage space (gzip + a google html dictionary). The body size that the end Trawler client sees is post-compression.",
        ),
    ] = None
    """
    How many raw bytes we read from the connection to the server when we fetched the page. Includes everything: HTTP headers, overhead for HTTP chunked encoding, whatever compressed/uncompressed form (i.e. gzip/deflate accept-encoding) the content was sent in, etc. This is NOT the same as the size of the uncompressed FetchReply::Body - if the webserver used gzip encoding, this value might be much smaller, since it only counts the compressed wire size. To illustrate, think of 3 sizes: 1) TotalFetchedSize - amount Trawler read over the wire from the server. If they used gzip/deflate, this might be 4-5x smaller than the body. 2) UnTruncatedSize/CutoffSize - how big is the full document, after uncompressing any gzip/deflate encoding? If truncated, this is reflected in CutoffSize. 3) FetchReply::Body size - most crawls enable Trawler compression to save storage space (gzip + a google html dictionary). The body size that the end Trawler client sees is post-compression.
    """

    transparent_rewrites: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="TransparentRewrites"),
        pydantic.Field(
            alias="TransparentRewrites",
            description="If the url got rewriten by transparent rewrites, here it is the series of rewrites it got through. The fetched one is the last",
        ),
    ] = None
    """
    If the url got rewriten by transparent rewrites, here it is the series of rewrites it got through. The fetched one is the last
    """

    trawler_private: typing_extensions.Annotated[
        typing.Optional[TrawlerTrawlerPrivateFetchReplyData],
        FieldMetadata(alias="TrawlerPrivate"),
        pydantic.Field(
            alias="TrawlerPrivate", description="For logging only; not present in the actual fetcher response"
        ),
    ] = None
    """
    For logging only; not present in the actual fetcher response
    """

    url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="Url"),
        pydantic.Field(
            alias="Url",
            description='The original url in the request we are answering. Even though "optional," url must be filled in on all well-formed replies. Trawler guarantees that it is filled in, and basically every client expects it (CHECKs in some cases). -> Not filling this field in is a bug, if you share this data with other crawls/pipelines. You should expect everybody else to require a url.',
        ),
    ] = None
    """
    The original url in the request we are answering. Even though "optional," url must be filled in on all well-formed replies. Trawler guarantees that it is filled in, and basically every client expects it (CHECKs in some cases). -> Not filling this field in is a bug, if you share this data with other crawls/pipelines. You should expect everybody else to require a url.
    """

    url_encoding: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="UrlEncoding"),
        pydantic.Field(
            alias="UrlEncoding",
            description="Encoding info for the original url itself. Bitfield encoding; see UrlEncoding::{Set,Get}Value in webutil/urlencoding.",
        ),
    ] = None
    """
    Encoding info for the original url itself. Bitfield encoding; see UrlEncoding::{Set,Get}Value in webutil/urlencoding.
    """

    use_html_compress_dictionary: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="UseHtmlCompressDictionary"),
        pydantic.Field(
            alias="UseHtmlCompressDictionary",
            description="Use the special compression dictionary for uncompressing this. (trawler::kHtmlCompressionDict. Use trawler::FetchReplyUncompressor to uncompress; crawler/trawler/public/fetchreply-util.h)",
        ),
    ] = None
    """
    Use the special compression dictionary for uncompressing this. (trawler::kHtmlCompressionDict. Use trawler::FetchReplyUncompressor to uncompress; crawler/trawler/public/fetchreply-util.h)
    """

    crawldates: typing.Optional[TrawlerFetchReplyDataCrawlDates] = None
    delivery_report: typing_extensions.Annotated[
        typing.Optional[TrawlerFetchReplyDataDeliveryReport],
        FieldMetadata(alias="deliveryReport"),
        pydantic.Field(alias="deliveryReport", description="Transfer operation detailed report."),
    ] = None
    """
    Transfer operation detailed report.
    """

    fetchstats: typing.Optional[TrawlerFetchReplyDataFetchStats] = None
    original_protocol_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="originalProtocolUrl"),
        pydantic.Field(
            alias="originalProtocolUrl",
            description="If the input url in FetchRequest is Amazon S3 protocol or Apple Itunes protocol, we will translate it into https url and log it as https url. In the meantime we will store the original s3/itunes url in this field. Before sending back to client, the Url will be translated back to s3 and this field will be cleard.",
        ),
    ] = None
    """
    If the input url in FetchRequest is Amazon S3 protocol or Apple Itunes protocol, we will translate it into https url and log it as https url. In the meantime we will store the original s3/itunes url in this field. Before sending back to client, the Url will be translated back to s3 and this field will be cleard.
    """

    partialresponse: typing.Optional[TrawlerFetchReplyDataPartialResponse] = None
    protocolresponse: typing.Optional[TrawlerFetchReplyDataProtocolResponse] = None
    redirects: typing.Optional[typing.List[TrawlerFetchReplyDataRedirects]] = None
    traffic_type: typing_extensions.Annotated[
        typing.Optional[TrawlerFetchReplyDataTrafficType],
        FieldMetadata(alias="trafficType"),
        pydantic.Field(alias="trafficType", description="Traffic type of this fetch."),
    ] = None
    """
    Traffic type of this fetch.
    """

    webio_info: typing_extensions.Annotated[
        typing.Optional[TrawlerFetchReplyDataWebIoInfo],
        FieldMetadata(alias="webioInfo"),
        pydantic.Field(alias="webioInfo"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .trawler_logged_vpc_destination import TrawlerLoggedVpcDestination
from .trawler_multiverse_client_identifier import TrawlerMultiverseClientIdentifier
from .trawler_original_client_params import TrawlerOriginalClientParams
from .trawler_trawler_private_fetch_reply_data_authentication_info import (
    TrawlerTrawlerPrivateFetchReplyDataAuthenticationInfo,
)
from .trawler_trawler_private_fetch_reply_data_cache_hit_type import TrawlerTrawlerPrivateFetchReplyDataCacheHitType
from .trawler_trawler_private_fetch_reply_data_cdn_provider import TrawlerTrawlerPrivateFetchReplyDataCdnProvider
from .trawler_trawler_private_fetch_reply_data_dependent_fetch_type import (
    TrawlerTrawlerPrivateFetchReplyDataDependentFetchType,
)
from .trawler_trawler_private_fetch_reply_data_http_version import TrawlerTrawlerPrivateFetchReplyDataHttpVersion
from .trawler_trawler_private_fetch_reply_data_producer import TrawlerTrawlerPrivateFetchReplyDataProducer
from .trawler_trawler_private_fetch_reply_data_tier import TrawlerTrawlerPrivateFetchReplyDataTier


class TrawlerTrawlerPrivateFetchReplyData(UniversalBaseModel):
    """
    This is an optional container of arbitrary data that can be added to a FetchReplyData. This data is meant to be logged, but not sent back in a fetch reply (it should be added *after* the reply is prepared). Use FetchResponsePreparatorImpl::AddTrawlerPrivateDataToFetchReplyData to add. See also the comment in fetch_response_preparator_impl.cc. Next Tag: 47
    """

    bot_group_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="BotGroupName"),
        pydantic.Field(
            alias="BotGroupName", description="If we fetched using BotFetchAgent, what is the BotGroupName?"
        ),
    ] = None
    """
    If we fetched using BotFetchAgent, what is the BotGroupName?
    """

    bot_hostname: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="BotHostname"),
        pydantic.Field(
            alias="BotHostname",
            description="This is the HOPE server that we sent the url to. We log the HOPE backend cell and hope server shard number (e.g., 'qf:6'). This allows us to understand how we are balancing our load to the HOPE servers.",
        ),
    ] = None
    """
    This is the HOPE server that we sent the url to. We log the HOPE backend cell and hope server shard number (e.g., 'qf:6'). This allows us to understand how we are balancing our load to the HOPE servers.
    """

    cache_requestor_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="CacheRequestorID"),
        pydantic.Field(
            alias="CacheRequestorID",
            description="Present if the reply is from the trawler cache. This is the requestorid of the trawler client that populated the cache with the data we are reusing.",
        ),
    ] = None
    """
    Present if the reply is from the trawler cache. This is the requestorid of the trawler client that populated the cache with the data we are reusing.
    """

    fetcher_task_number: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="FetcherTaskNumber"),
        pydantic.Field(alias="FetcherTaskNumber", description="Which Trawler fetcher task fetched this URL."),
    ] = None
    """
    Which Trawler fetcher task fetched this URL.
    """

    hsts_header_value: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="HSTSHeaderValue"),
        pydantic.Field(
            alias="HSTSHeaderValue",
            description="HTTP Strict-Transport-Security (RFC6797) header value. We log this so we can generate a list of hosts that prefer HTTPS over HTTP.",
        ),
    ] = None
    """
    HTTP Strict-Transport-Security (RFC6797) header value. We log this so we can generate a list of hosts that prefer HTTPS over HTTP.
    """

    had_in_mem_cache_hit: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="HadInMemCacheHit"), pydantic.Field(alias="HadInMemCacheHit")
    ] = None
    hint_ip_address: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="HintIPAddress"),
        pydantic.Field(
            alias="HintIPAddress",
            description="If we do not have Endpoints in FetchReplyData (e.g., url rejected due to hostload limit), do we have a guess of the server IPAddress (e.g., from robots fetch)? This helps us classify URLs based on country code, etc. The field is filled with IPAddress::ToPackedString().",
        ),
    ] = None
    """
    If we do not have Endpoints in FetchReplyData (e.g., url rejected due to hostload limit), do we have a guess of the server IPAddress (e.g., from robots fetch)? This helps us classify URLs based on country code, etc. The field is filled with IPAddress::ToPackedString().
    """

    is5xx_host_id: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="Is5xxHostId"),
        pydantic.Field(
            alias="Is5xxHostId",
            description="Represents if the HostId belongs to HostId set in 5xx url patterns, it can work as a tag when emitting requestor minute summary, this helps us to aggregate traffic affected by 5xx patterns, and test if there are any fetching changes.",
        ),
    ] = None
    """
    Represents if the HostId belongs to HostId set in 5xx url patterns, it can work as a tag when emitting requestor minute summary, this helps us to aggregate traffic affected by 5xx patterns, and test if there are any fetching changes.
    """

    is_robots_fetch: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="IsRobotsFetch"),
        pydantic.Field(alias="IsRobotsFetch", description="Was this an internally-initiated robots.txt fetch?"),
    ] = None
    """
    Was this an internally-initiated robots.txt fetch?
    """

    post_data_size: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="PostDataSize"),
        pydantic.Field(
            alias="PostDataSize", description="What's the post data size (in bytes) if it's a post request."
        ),
    ] = None
    """
    What's the post data size (in bytes) if it's a post request.
    """

    producer: typing_extensions.Annotated[
        typing.Optional[TrawlerTrawlerPrivateFetchReplyDataProducer],
        FieldMetadata(alias="Producer"),
        pydantic.Field(
            alias="Producer",
            description="Note TrawlerPrivateFetchReplyData is never sent back to clients. The following field is just for Trawler and Multiverse internal tracking, and clients should not look at this field at all.",
        ),
    ] = None
    """
    Note TrawlerPrivateFetchReplyData is never sent back to clients. The following field is just for Trawler and Multiverse internal tracking, and clients should not look at this field at all.
    """

    proxy_instance: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="ProxyInstance"),
        pydantic.Field(
            alias="ProxyInstance", description="If set, this fetch was done through a proxy (e.g., fetchproxy)."
        ),
    ] = None
    """
    If set, this fetch was done through a proxy (e.g., fetchproxy).
    """

    request_user_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="RequestUserName"),
        pydantic.Field(
            alias="RequestUserName",
            description="Log the loas username in trawler private to help with debugging. Store the username in trawler private so clients won't see it from FetchReply. To reduce disk usage, we only log the loas username if the requestorid being used does not have ClientUsernameRestrictions.",
        ),
    ] = None
    """
    Log the loas username in trawler private to help with debugging. Store the username in trawler private so clients won't see it from FetchReply. To reduce disk usage, we only log the loas username if the requestorid being used does not have ClientUsernameRestrictions.
    """

    response_bytes: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="ResponseBytes"),
        pydantic.Field(alias="ResponseBytes", description="The number of bytes we sent back to the client."),
    ] = None
    """
    The number of bytes we sent back to the client.
    """

    robots_body: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="RobotsBody"),
        pydantic.Field(
            alias="RobotsBody",
            description="If this was a robots.txt fetch (IsRobotsFetch above), this may contain the robots.txt body. (It may not, for instance, 404s are omitted; current policy is URL_CRAWLED + partially crawled) This includes http headers + body.",
        ),
    ] = None
    """
    If this was a robots.txt fetch (IsRobotsFetch above), this may contain the robots.txt body. (It may not, for instance, 404s are omitted; current policy is URL_CRAWLED + partially crawled) This includes http headers + body.
    """

    rpc_end_deadline_left_ms: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="RpcEndDeadlineLeftMs"),
        pydantic.Field(
            alias="RpcEndDeadlineLeftMs",
            description="RPC deadline left at the end of url control flow. Can be useful for debugging rpc deadline exceeded error received by clients, this field is only recorded if it's small enough.",
        ),
    ] = None
    """
    RPC deadline left at the end of url control flow. Can be useful for debugging rpc deadline exceeded error received by clients, this field is only recorded if it's small enough.
    """

    rpc_start_deadline_left_ms: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="RpcStartDeadlineLeftMs"),
        pydantic.Field(
            alias="RpcStartDeadlineLeftMs",
            description="RPC deadline left at the start of url control flow. Can be useful for debugging rpc deadline exceeded error received by clients, this field is only recorded if RpcEndDeadlineLeftMs is small enough.",
        ),
    ] = None
    """
    RPC deadline left at the start of url control flow. Can be useful for debugging rpc deadline exceeded error received by clients, this field is only recorded if RpcEndDeadlineLeftMs is small enough.
    """

    server_signature: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="ServerSignature"),
        pydantic.Field(
            alias="ServerSignature",
            description='An arbitrary string signature identifying the remote server type/version. In the case of HTTP, this would be the contents of the "Server:" header.',
        ),
    ] = None
    """
    An arbitrary string signature identifying the remote server type/version. In the case of HTTP, this would be the contents of the "Server:" header.
    """

    trawler_instance: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="TrawlerInstance"),
        pydantic.Field(
            alias="TrawlerInstance", description='Which Trawler cell was this response fetched in? (e.g. "HR" or "YQ")'
        ),
    ] = None
    """
    Which Trawler cell was this response fetched in? (e.g. "HR" or "YQ")
    """

    user_agent_sent: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="UserAgentSent"),
        pydantic.Field(
            alias="UserAgentSent",
            description="The useragent string sent to the remote webserver. It corresponds to UserAgentToSend field in FetchParams.",
        ),
    ] = None
    """
    The useragent string sent to the remote webserver. It corresponds to UserAgentToSend field in FetchParams.
    """

    user_agent_sent_fp: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="UserAgentSentFp"),
        pydantic.Field(
            alias="UserAgentSentFp",
            description="The fp2011 of useragent sent to the remote webserver, note it corresponds to UserAgentToSend field in FetchParams",
        ),
    ] = None
    """
    The fp2011 of useragent sent to the remote webserver, note it corresponds to UserAgentToSend field in FetchParams
    """

    authentication_info: typing_extensions.Annotated[
        typing.Optional[TrawlerTrawlerPrivateFetchReplyDataAuthenticationInfo],
        FieldMetadata(alias="authenticationInfo"),
        pydantic.Field(alias="authenticationInfo", description="Stores the OAuth authentication method."),
    ] = None
    """
    Stores the OAuth authentication method.
    """

    bypassed_host_overfull: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="bypassedHostOverfull"),
        pydantic.Field(
            alias="bypassedHostOverfull", description="Cache hit for this url, bypassed host_overfull error."
        ),
    ] = None
    """
    Cache hit for this url, bypassed host_overfull error.
    """

    cache_acceptable_after_date: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="cacheAcceptableAfterDate"),
        pydantic.Field(
            alias="cacheAcceptableAfterDate", description="Corresponds to AcceptableAfterDate field in FetchParams."
        ),
    ] = None
    """
    Corresponds to AcceptableAfterDate field in FetchParams.
    """

    cache_acceptable_age: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="cacheAcceptableAge"),
        pydantic.Field(alias="cacheAcceptableAge", description="Corresponds to AcceptableAge field in FetchParams."),
    ] = None
    """
    Corresponds to AcceptableAge field in FetchParams.
    """

    cache_hit_type: typing_extensions.Annotated[
        typing.Optional[TrawlerTrawlerPrivateFetchReplyDataCacheHitType],
        FieldMetadata(alias="cacheHitType"),
        pydantic.Field(
            alias="cacheHitType", description="Only set if the fetch uses cache content (is_cache_fetch is true)."
        ),
    ] = None
    """
    Only set if the fetch uses cache content (is_cache_fetch is true).
    """

    cdn_provider: typing_extensions.Annotated[
        typing.Optional[TrawlerTrawlerPrivateFetchReplyDataCdnProvider],
        FieldMetadata(alias="cdnProvider"),
        pydantic.Field(alias="cdnProvider"),
    ] = None
    concurrent_stream_num: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="concurrentStreamNum"),
        pydantic.Field(
            alias="concurrentStreamNum",
            description="How many concurrent streams are on the connection when the request finishes (including this request). Export this value to monitor the stream multiplexing for HTTP/2.",
        ),
    ] = None
    """
    How many concurrent streams are on the connection when the request finishes (including this request). Export this value to monitor the stream multiplexing for HTTP/2.
    """

    credential_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="credentialId"),
        pydantic.Field(alias="credentialId", description="Log the credential id"),
    ] = None
    """
    Log the credential id
    """

    dependent_fetch_type: typing_extensions.Annotated[
        typing.Optional[TrawlerTrawlerPrivateFetchReplyDataDependentFetchType],
        FieldMetadata(alias="dependentFetchType"),
        pydantic.Field(alias="dependentFetchType", description="Dependent fetch type"),
    ] = None
    """
    Dependent fetch type
    """

    download_file_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="downloadFileName"),
        pydantic.Field(
            alias="downloadFileName",
            description='If the response header contains Content-Disposition header "attachment; filename="google.zip": the download_file_name would be "google.zip"',
        ),
    ] = None
    """
    If the response header contains Content-Disposition header "attachment; filename="google.zip": the download_file_name would be "google.zip"
    """

    http_version: typing_extensions.Annotated[
        typing.Optional[TrawlerTrawlerPrivateFetchReplyDataHttpVersion],
        FieldMetadata(alias="httpVersion"),
        pydantic.Field(alias="httpVersion", description="Stores the HTTP version we used in the last hop."),
    ] = None
    """
    Stores the HTTP version we used in the last hop.
    """

    is_bidi_streaming_fetch: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isBidiStreamingFetch"),
        pydantic.Field(alias="isBidiStreamingFetch", description="Whether this is a bidirectional streaming fetch."),
    ] = None
    """
    Whether this is a bidirectional streaming fetch.
    """

    is_dedicated_hostload: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isDedicatedHostload"), pydantic.Field(alias="isDedicatedHostload")
    ] = None
    is_floonet_fetch: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isFloonetFetch"),
        pydantic.Field(
            alias="isFloonetFetch",
            description='Whether or not this is a Floonet fetch request. Floonet requests have inherent lower availability (due to HOPE rejections when HOPE is in degraded mode, and other Floonet specific reasons). Therefore, it is important for debugging and for our availability SLO to know whether of not it is a floonet fetch. IMPORTANT NOTE: This field is only currently set for traffic that explicitly requires Floonet and can not failover to use Googlebot (i.e. "transparent" or "implicit" Floonet fetches).',
        ),
    ] = None
    """
    Whether or not this is a Floonet fetch request. Floonet requests have inherent lower availability (due to HOPE rejections when HOPE is in degraded mode, and other Floonet specific reasons). Therefore, it is important for debugging and for our availability SLO to know whether of not it is a floonet fetch. IMPORTANT NOTE: This field is only currently set for traffic that explicitly requires Floonet and can not failover to use Googlebot (i.e. "transparent" or "implicit" Floonet fetches).
    """

    is_from_grpc_proxy: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isFromGrpcProxy"),
        pydantic.Field(
            alias="isFromGrpcProxy", description="Whether or not this response is sent from gRPC proxy service."
        ),
    ] = None
    """
    Whether or not this response is sent from gRPC proxy service.
    """

    is_vpc_traffic: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isVpcTraffic"),
        pydantic.Field(
            alias="isVpcTraffic",
            description="Set if the fetch goes through the virtual private cloud path so we can track the VPC traffic.",
        ),
    ] = None
    """
    Set if the fetch goes through the virtual private cloud path so we can track the VPC traffic.
    """

    large_store_hit_location: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="largeStoreHitLocation"),
        pydantic.Field(
            alias="largeStoreHitLocation",
            description="Set to the hit location (CNS filename) if cache comes from large store.",
        ),
    ] = None
    """
    Set to the hit location (CNS filename) if cache comes from large store.
    """

    multiverse_client_identifier: typing_extensions.Annotated[
        typing.Optional[TrawlerMultiverseClientIdentifier],
        FieldMetadata(alias="multiverseClientIdentifier"),
        pydantic.Field(alias="multiverseClientIdentifier", description="Multiverse client information"),
    ] = None
    """
    Multiverse client information
    """

    num_dropped_replies: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="numDroppedReplies"),
        pydantic.Field(
            alias="numDroppedReplies",
            description="Number of times we drop the content of a stream reply or the final reply, which can only be caused by REJECTED_NO_RPC_BUFFERS now.",
        ),
    ] = None
    """
    Number of times we drop the content of a stream reply or the final reply, which can only be caused by REJECTED_NO_RPC_BUFFERS now.
    """

    original_client_params: typing_extensions.Annotated[
        typing.Optional[TrawlerOriginalClientParams],
        FieldMetadata(alias="originalClientParams"),
        pydantic.Field(alias="originalClientParams", description="Store the original client information."),
    ] = None
    """
    Store the original client information.
    """

    prod_region: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="prodRegion"),
        pydantic.Field(alias="prodRegion", description="Log the prod region (only for regional harpoon requestor ids)"),
    ] = None
    """
    Log the prod region (only for regional harpoon requestor ids)
    """

    resource_bucket: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="resourceBucket"),
        pydantic.Field(
            alias="resourceBucket",
            description="If the requestor shares resource bucket with other requestorids, we will store the resource bucket name in these fields.",
        ),
    ] = None
    """
    If the requestor shares resource bucket with other requestorids, we will store the resource bucket name in these fields.
    """

    sub_resource_bucket: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="subResourceBucket"), pydantic.Field(alias="subResourceBucket")
    ] = None
    tier: typing.Optional[TrawlerTrawlerPrivateFetchReplyDataTier] = pydantic.Field(default=None)
    """
    Service tier info will be used in traffic grapher for ploting per tier graph.
    """

    vpc_destination: typing_extensions.Annotated[
        typing.Optional[TrawlerLoggedVpcDestination],
        FieldMetadata(alias="vpcDestination"),
        pydantic.Field(
            alias="vpcDestination",
            description="The following are vpc information that's only set if is_vpc_traffic is true.",
        ),
    ] = None
    """
    The following are vpc information that's only set if is_vpc_traffic is true.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

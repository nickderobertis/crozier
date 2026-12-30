

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .trawler_fetch_reply_data_fetch_stats_client_state_stats import TrawlerFetchReplyDataFetchStatsClientStateStats
from .trawler_fetch_reply_data_fetch_stats_state_stats import TrawlerFetchReplyDataFetchStatsStateStats


class TrawlerFetchReplyDataFetchStats(UniversalBaseModel):
    """
    The fetcher keeps track of various time intervals spent in the states of the fetcher url control flow. Sometimes flows branch out into more than one flow (next flow), and we aggregate all the time intervals spent in a specific state for all the flows to get the time interval for the state. The time interval for a state is therefore not the time interval of an individual flow, if the WaitNextFlow time is non zero. The WaitNextFlow interval included here is the time spent by one flow waiting for another flow. Although the WaitNextFlow time is the time spent by a flow in the WaitNextFlow state, its also equivalent to the entire timeline of another flow. It is the time spent in the various states of another flow. In computing the total time spent in the primary flow, one must omit the WaitNextFlow time, since it is already included in the form of slices of individual state time intervals in the aggregated time intervals for other states, and will result in double counting.
    """

    bot_overhead_ms: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="BotOverheadMS"),
        pydantic.Field(alias="BotOverheadMS", description="Overhead spent RPCing with the Bot/proxy."),
    ] = None
    """
    Overhead spent RPCing with the Bot/proxy.
    """

    client_controlflow_stats: typing_extensions.Annotated[
        typing.Optional[TrawlerFetchReplyDataFetchStatsClientStateStats],
        FieldMetadata(alias="ClientControlflowStats"),
        pydantic.Field(alias="ClientControlflowStats"),
    ] = None
    connect_time_ms: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="ConnectTimeMs"),
        pydantic.Field(
            alias="ConnectTimeMs",
            description="Report only with first request on connection, so that we keep track of the connect time with a host. Sometimes a connection is initiated by a prior request that times out before the connection is established. Another request can get scheduled on a connection that is already in the process of being established but has no request scheduled onto it. We want to keep track of the entire connect time even if a request didn't need to wait for the entire connection establishment time. Sometimes a connection may get established before the first request uses it. We tag along the connect time with the first request using the connection. ConnectTimeMs also includes SSL negotiation time.",
        ),
    ] = None
    """
    Report only with first request on connection, so that we keep track of the connect time with a host. Sometimes a connection is initiated by a prior request that times out before the connection is established. Another request can get scheduled on a connection that is already in the process of being established but has no request scheduled onto it. We want to keep track of the entire connect time even if a request didn't need to wait for the entire connection establishment time. Sometimes a connection may get established before the first request uses it. We tag along the connect time with the first request using the connection. ConnectTimeMs also includes SSL negotiation time.
    """

    controlflow_stats: typing_extensions.Annotated[
        typing.Optional[TrawlerFetchReplyDataFetchStatsStateStats],
        FieldMetadata(alias="ControlflowStats"),
        pydantic.Field(alias="ControlflowStats"),
    ] = None
    down_load_time: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="DownLoadTime"),
        pydantic.Field(
            alias="DownLoadTime",
            description="DownLoadTime = Share of connect time + ServerResponseTimeMs + TransferTimeMs (see below) in ms",
        ),
    ] = None
    """
    DownLoadTime = Share of connect time + ServerResponseTimeMs + TransferTimeMs (see below) in ms
    """

    edge_egress_overhead_ms: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="EdgeEgressOverheadMs"),
        pydantic.Field(
            alias="EdgeEgressOverheadMs",
            description="Overhead spent routing the request from HOPE to edge egress nodes, which open connection to webservers. This is only set for edge fetches (e.g., through Floonet egress nodes).",
        ),
    ] = None
    """
    Overhead spent routing the request from HOPE to edge egress nodes, which open connection to webservers. This is only set for edge fetches (e.g., through Floonet egress nodes).
    """

    ssl_connect_time_ms: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="SSLConnectTimeMs"),
        pydantic.Field(
            alias="SSLConnectTimeMs",
            description="ConnectTimeMs includes TCP connect time + SSL time, whereas SSLConnectTimeMs includes only the latter.",
        ),
    ] = None
    """
    ConnectTimeMs includes TCP connect time + SSL time, whereas SSLConnectTimeMs includes only the latter.
    """

    server_response_time_ms: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="ServerResponseTimeMs"),
        pydantic.Field(
            alias="ServerResponseTimeMs",
            description="Time between the request send and the receipt of the first fragment of the response. For HTTP responses the first fragment is the first fragment of the response payload (the headers are ignored).",
        ),
    ] = None
    """
    Time between the request send and the receipt of the first fragment of the response. For HTTP responses the first fragment is the first fragment of the response payload (the headers are ignored).
    """

    transfer_time_ms: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="TransferTimeMs"),
        pydantic.Field(
            alias="TransferTimeMs",
            description="Time to receive the entire response payload starting the clock on receiving the first fragment.",
        ),
    ] = None
    """
    Time to receive the entire response payload starting the clock on receiving the first fragment.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

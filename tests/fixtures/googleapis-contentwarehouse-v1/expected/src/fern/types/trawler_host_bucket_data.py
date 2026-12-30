

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .trawler_host_bucket_data_url_list import TrawlerHostBucketDataUrlList


class TrawlerHostBucketData(UniversalBaseModel):
    """
    ============================ Next Tag: 22 ============================ Data about the scheduling host bucket a URL was in (if the client wants to use this, e.g. for more intelligent scheduling, etc).
    """

    client_traffic_fraction: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="ClientTrafficFraction"),
        pydantic.Field(alias="ClientTrafficFraction", description="How much existing traffic"),
    ] = None
    """
    How much existing traffic
    """

    client_weight_fraction: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="ClientWeightFraction"),
        pydantic.Field(alias="ClientWeightFraction", description="belong to the client How much weight the client"),
    ] = None
    """
    belong to the client How much weight the client
    """

    current_active_connections: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="CurrentActiveConnections"),
        pydantic.Field(
            alias="CurrentActiveConnections", description="How many connections are actively used for downloading ?"
        ),
    ] = None
    """
    How many connections are actively used for downloading ?
    """

    is_full: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="IsFull"),
        pydantic.Field(alias="IsFull", description="Is this bucket currently full ?"),
    ] = None
    """
    Is this bucket currently full ?
    """

    last_schedule_interval_ms: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="LastScheduleIntervalMs"),
        pydantic.Field(alias="LastScheduleIntervalMs", description="How many ms ago we last scheduled a url"),
    ] = None
    """
    How many ms ago we last scheduled a url
    """

    max_active_connections: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="MaxActiveConnections"),
        pydantic.Field(
            alias="MaxActiveConnections",
            description="The current hostload value (# of connections) - if negative does not apply",
        ),
    ] = None
    """
    The current hostload value (# of connections) - if negative does not apply
    """

    medium_term_load: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="MediumTermLoad"),
        pydantic.Field(
            alias="MediumTermLoad",
            description="The load the recent times (the actual hostload that we apply is MaxActiveConnections / MediumTermLoad) - a hostload of 1.00 is normal, while over 1.0 is higher than normal load",
        ),
    ] = None
    """
    The load the recent times (the actual hostload that we apply is MaxActiveConnections / MediumTermLoad) - a hostload of 1.00 is normal, while over 1.0 is higher than normal load
    """

    min_inter_request_secs: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="MinInterRequestSecs"),
        pydantic.Field(
            alias="MinInterRequestSecs",
            description="The min delay between requests (in secs) - if negative does not apply",
        ),
    ] = None
    """
    The min delay between requests (in secs) - if negative does not apply
    """

    non_full_interval_ms: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="NonFullIntervalMs"),
        pydantic.Field(alias="NonFullIntervalMs", description="If is full, when is becoming non-full (in ms)"),
    ] = None
    """
    If is full, when is becoming non-full (in ms)
    """

    total_capacity_qps: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="TotalCapacityQps"),
        pydantic.Field(
            alias="TotalCapacityQps",
            description="The following four fields attempt to make things simpler for clients to estimate available capacity. They are not populated yet as of 2013/08/21. Even after they are populated, they may change. So talk to trawler-dev@ before you use the fields. Total qps for this hostid",
        ),
    ] = None
    """
    The following four fields attempt to make things simpler for clients to estimate available capacity. They are not populated yet as of 2013/08/21. Even after they are populated, they may change. So talk to trawler-dev@ before you use the fields. Total qps for this hostid
    """

    total_used_qps: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="TotalUsedQps"),
        pydantic.Field(alias="TotalUsedQps", description="Currently used qps"),
    ] = None
    """
    Currently used qps
    """

    urllist: typing.Optional[typing.List[TrawlerHostBucketDataUrlList]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

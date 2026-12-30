

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class TrawlerFetchReplyDataFetchStatsStateStats(UniversalBaseModel):
    """
    The following are only populated if Params.WantStateStats is true.
    """

    end_tracking_time_usec: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="EndTrackingTimeUsec"), pydantic.Field(alias="EndTrackingTimeUsec")
    ] = None
    start_tracking_time_usec: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="StartTrackingTimeUsec"),
        pydantic.Field(
            alias="StartTrackingTimeUsec", description="Start and end timestamp tracking the delays for this request."
        ),
    ] = None
    """
    Start and end timestamp tracking the delays for this request.
    """

    wait_compress_time_usec: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="WaitCompressTimeUsec"), pydantic.Field(alias="WaitCompressTimeUsec")
    ] = None
    wait_content_cache_usec: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="WaitContentCacheUsec"), pydantic.Field(alias="WaitContentCacheUsec")
    ] = None
    wait_credential_time_usec: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="WaitCredentialTimeUsec"),
        pydantic.Field(alias="WaitCredentialTimeUsec"),
    ] = None
    wait_dns_time_usec: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="WaitDNSTimeUsec"), pydantic.Field(alias="WaitDNSTimeUsec")
    ] = None
    wait_fetch_client_usec: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="WaitFetchClientUsec"), pydantic.Field(alias="WaitFetchClientUsec")
    ] = None
    wait_for_cached_content_streaming_usec: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="WaitForCachedContentStreamingUsec"),
        pydantic.Field(alias="WaitForCachedContentStreamingUsec"),
    ] = None
    wait_for_fetch_usec: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="WaitForFetchUsec"), pydantic.Field(alias="WaitForFetchUsec")
    ] = None
    wait_host_id_time_usec: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="WaitHostIdTimeUsec"), pydantic.Field(alias="WaitHostIdTimeUsec")
    ] = None
    wait_next_flow_usec: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="WaitNextFlowUsec"), pydantic.Field(alias="WaitNextFlowUsec")
    ] = None
    wait_robots_cache_time_usec: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="WaitRobotsCacheTimeUsec"),
        pydantic.Field(alias="WaitRobotsCacheTimeUsec", description="obsolete. Not set."),
    ] = None
    """
    obsolete. Not set.
    """

    wait_robots_fetch_time_usec: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="WaitRobotsFetchTimeUsec"),
        pydantic.Field(alias="WaitRobotsFetchTimeUsec", description="obsolete. Not set."),
    ] = None
    """
    obsolete. Not set.
    """

    wait_robots_time_usec: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="WaitRobotsTimeUsec"), pydantic.Field(alias="WaitRobotsTimeUsec")
    ] = None
    wait_schedule_time_usec: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="WaitScheduleTimeUsec"), pydantic.Field(alias="WaitScheduleTimeUsec")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

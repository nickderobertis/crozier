

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class DataFeedStats(UniversalBaseModel):
    data_feed_uuid: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="dataFeedUUID"), pydantic.Field(alias="dataFeedUUID")
    ] = None
    data_feed_cot_types: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="dataFeedCotTypes"),
        pydantic.Field(alias="dataFeedCotTypes"),
    ] = None
    data_feed_min_lat: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="dataFeedMinLat"), pydantic.Field(alias="dataFeedMinLat")
    ] = None
    data_feed_min_lon: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="dataFeedMinLon"), pydantic.Field(alias="dataFeedMinLon")
    ] = None
    data_feed_max_lat: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="dataFeedMaxLat"), pydantic.Field(alias="dataFeedMaxLat")
    ] = None
    data_feed_max_lon: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="dataFeedMaxLon"), pydantic.Field(alias="dataFeedMaxLon")
    ] = None
    data_feed_msg_millis: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="dataFeedMsgMillis"), pydantic.Field(alias="dataFeedMsgMillis")
    ] = None
    data_feed_num_messages: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="dataFeedNumMessages"), pydantic.Field(alias="dataFeedNumMessages")
    ] = None
    data_feed_first_msg_millis: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="dataFeedFirstMsgMillis"),
        pydantic.Field(alias="dataFeedFirstMsgMillis"),
    ] = None
    data_feed_total_byte_size: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="dataFeedTotalByteSize"),
        pydantic.Field(alias="dataFeedTotalByteSize"),
    ] = None
    data_feed_msg_avg_rate_per_sec: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="dataFeedMsgAvgRatePerSec"),
        pydantic.Field(alias="dataFeedMsgAvgRatePerSec"),
    ] = None
    data_feed_msg_avg_bytes_per_sec: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="dataFeedMsgAvgBytesPerSec"),
        pydantic.Field(alias="dataFeedMsgAvgBytesPerSec"),
    ] = None
    data_feed_extents: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="dataFeedExtents"), pydantic.Field(alias="dataFeedExtents")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from ..core.xml_utilities import (
    XmlAttribute,
    XmlChild,
    XmlComment,
    XmlContent,
    XmlElement,
    XmlNode,
    build_xml_model,
    extra_xml_attributes,
    order_xml_content,
    parse_xml,
    serialize_xml_element,
    xml_attribute,
    xml_child,
    xml_content,
)
from .priority import Priority


class Queue(UniversalBaseModel):
    priority: typing.Optional[Priority] = None
    pub_sub_capacity: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="pubSubCapacity"), pydantic.Field(alias="pubSubCapacity")
    ] = None
    outbound_capacity: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="outboundCapacity"), pydantic.Field(alias="outboundCapacity")
    ] = None
    inbound_capacity: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="inboundCapacity"), pydantic.Field(alias="inboundCapacity")
    ] = None
    codec_wrapper_capacity: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="codecWrapperCapacity"), pydantic.Field(alias="codecWrapperCapacity")
    ] = None
    tcp_write_queue_capacity: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="tcpWriteQueueCapacity"),
        pydantic.Field(alias="tcpWriteQueueCapacity"),
    ] = None
    disconnect_on_full: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="disconnectOnFull"), pydantic.Field(alias="disconnectOnFull")
    ] = None
    max_write_queue_size: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="maxWriteQueueSize"), pydantic.Field(alias="maxWriteQueueSize")
    ] = None
    default_exec_queue_size: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="defaultExecQueueSize"), pydantic.Field(alias="defaultExecQueueSize")
    ] = None
    default_max_pool_size: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="defaultMaxPoolSize"), pydantic.Field(alias="defaultMaxPoolSize")
    ] = None
    default_max_pool_factor: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="defaultMaxPoolFactor"), pydantic.Field(alias="defaultMaxPoolFactor")
    ] = None
    message_write_queue_size: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="messageWriteQueueSize"),
        pydantic.Field(alias="messageWriteQueueSize"),
    ] = None
    message_write_executor_queue_size: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="messageWriteExecutorQueueSize"),
        pydantic.Field(alias="messageWriteExecutorQueueSize"),
    ] = None
    codec_view_pending_capacity: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="codecViewPendingCapacity"),
        pydantic.Field(alias="codecViewPendingCapacity"),
    ] = None
    queue_size_initial: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="queueSizeInitial"), pydantic.Field(alias="queueSizeInitial")
    ] = None
    queue_size_increment: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="queueSizeIncrement"), pydantic.Field(alias="queueSizeIncrement")
    ] = None
    queue_size_max_capacity: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="queueSizeMaxCapacity"), pydantic.Field(alias="queueSizeMaxCapacity")
    ] = None
    core_executor_capacity: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="coreExecutorCapacity"), pydantic.Field(alias="coreExecutorCapacity")
    ] = None
    throw_on_assertion_fail: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="throwOnAssertionFail"), pydantic.Field(alias="throwOnAssertionFail")
    ] = None
    disconnect_on_pending_exceeded: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="disconnectOnPendingExceeded"),
        pydantic.Field(alias="disconnectOnPendingExceeded"),
    ] = None
    flush_interval: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="flushInterval"), pydantic.Field(alias="flushInterval")
    ] = None
    websocket_send_buffer_size_limit: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="websocketSendBufferSizeLimit"),
        pydantic.Field(alias="websocketSendBufferSizeLimit"),
    ] = None
    websocket_max_binary_message_buffer_size: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="websocketMaxBinaryMessageBufferSize"),
        pydantic.Field(alias="websocketMaxBinaryMessageBufferSize"),
    ] = None
    websocket_max_session_idle_timeout: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="websocketMaxSessionIdleTimeout"),
        pydantic.Field(alias="websocketMaxSessionIdleTimeout"),
    ] = None
    websocket_send_timeout_ms: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="websocketSendTimeoutMs"),
        pydantic.Field(alias="websocketSendTimeoutMs"),
    ] = None
    mission_uid_limit: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="missionUidLimit"), pydantic.Field(alias="missionUidLimit")
    ] = None
    mission_content_limit: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="missionContentLimit"), pydantic.Field(alias="missionContentLimit")
    ] = None
    near_cache_max_size: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="nearCacheMaxSize"), pydantic.Field(alias="nearCacheMaxSize")
    ] = None
    cot_cache_max_size: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="cotCacheMaxSize"), pydantic.Field(alias="cotCacheMaxSize")
    ] = None
    cot_cache_batch_size: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="cotCacheBatchSize"), pydantic.Field(alias="cotCacheBatchSize")
    ] = None
    cot_cache_max_memory_size: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="cotCacheMaxMemorySize"),
        pydantic.Field(alias="cotCacheMaxMemorySize"),
    ] = None
    spring_cache_max_size: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="springCacheMaxSize"), pydantic.Field(alias="springCacheMaxSize")
    ] = None
    spring_cache_batch_size: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="springCacheBatchSize"), pydantic.Field(alias="springCacheBatchSize")
    ] = None
    spring_cache_max_memory_size: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="springCacheMaxMemorySize"),
        pydantic.Field(alias="springCacheMaxMemorySize"),
    ] = None
    spring_cache_size_scaling_factor: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="springCacheSizeScalingFactor"),
        pydantic.Field(alias="springCacheSizeScalingFactor"),
    ] = None
    on_heap_enabled: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="onHeapEnabled"), pydantic.Field(alias="onHeapEnabled")
    ] = None
    cache_last_touched_expiry_minutes: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="cacheLastTouchedExpiryMinutes"),
        pydantic.Field(alias="cacheLastTouchedExpiryMinutes"),
    ] = None
    enable_cache_group: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="enableCacheGroup"), pydantic.Field(alias="enableCacheGroup")
    ] = None
    enable_cache_group_per_name: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="enableCacheGroupPerName"),
        pydantic.Field(alias="enableCacheGroupPerName"),
    ] = None
    enable_get_all_missions_cache_warmer: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="enableGetAllMissionsCacheWarmer"),
        pydantic.Field(alias="enableGetAllMissionsCacheWarmer"),
    ] = None
    enable_individual_hydrated_missions_cache_warmer: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="enableIndividualHydratedMissionsCacheWarmer"),
        pydantic.Field(alias="enableIndividualHydratedMissionsCacheWarmer"),
    ] = None
    cache_cot_in_repository: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="cacheCotInRepository"), pydantic.Field(alias="cacheCotInRepository")
    ] = None
    message_timestamp_cache_size_items: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="messageTimestampCacheSizeItems"),
        pydantic.Field(alias="messageTimestampCacheSizeItems"),
    ] = None
    enable_store_forward_chat: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="enableStoreForwardChat"),
        pydantic.Field(alias="enableStoreForwardChat"),
    ] = None
    store_forward_query_buffer_ms: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="storeForwardQueryBufferMs"),
        pydantic.Field(alias="storeForwardQueryBufferMs"),
    ] = None
    store_forward_send_buffer_ms: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="storeForwardSendBufferMs"),
        pydantic.Field(alias="storeForwardSendBufferMs"),
    ] = None
    enable_client_endpoint_cache: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="enableClientEndpointCache"),
        pydantic.Field(alias="enableClientEndpointCache"),
    ] = None
    contact_cache_update_rate_limit_seconds: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="contactCacheUpdateRateLimitSeconds"),
        pydantic.Field(alias="contactCacheUpdateRateLimitSeconds"),
    ] = None
    contact_cache_recency_limit_seconds: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="contactCacheRecencyLimitSeconds"),
        pydantic.Field(alias="contactCacheRecencyLimitSeconds"),
    ] = None
    plugin_datafeed_cache_seconds: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="pluginDatafeedCacheSeconds"),
        pydantic.Field(alias="pluginDatafeedCacheSeconds"),
    ] = None
    caffeine_file_cache_seconds: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="caffeineFileCacheSeconds"),
        pydantic.Field(alias="caffeineFileCacheSeconds"),
    ] = None
    group_description_cache_seconds: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="groupDescriptionCacheSeconds"),
        pydantic.Field(alias="groupDescriptionCacheSeconds"),
    ] = None
    _content: typing.List[XmlContent] = pydantic.PrivateAttr(default_factory=list)
    _comments_before: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)
    _comments_after: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)

    def to_xml(self, *, xml_declaration: bool = True) -> str:
        """
        Serializes this object as a `<queue>` XML element, prefixed with the XML declaration unless `xml_declaration` is False.
        """
        return serialize_xml_element(
            name="queue",
            namespace="http://bbn.com/marti/xml/config",
            attributes=[
                XmlAttribute(name="pubSubCapacity", value=self.pub_sub_capacity),
                XmlAttribute(name="outboundCapacity", value=self.outbound_capacity),
                XmlAttribute(name="inboundCapacity", value=self.inbound_capacity),
                XmlAttribute(name="codecWrapperCapacity", value=self.codec_wrapper_capacity),
                XmlAttribute(name="tcpWriteQueueCapacity", value=self.tcp_write_queue_capacity),
                XmlAttribute(name="disconnectOnFull", value=self.disconnect_on_full),
                XmlAttribute(name="maxWriteQueueSize", value=self.max_write_queue_size),
                XmlAttribute(name="defaultExecQueueSize", value=self.default_exec_queue_size),
                XmlAttribute(name="defaultMaxPoolSize", value=self.default_max_pool_size),
                XmlAttribute(name="defaultMaxPoolFactor", value=self.default_max_pool_factor),
                XmlAttribute(name="messageWriteQueueSize", value=self.message_write_queue_size),
                XmlAttribute(name="messageWriteExecutorQueueSize", value=self.message_write_executor_queue_size),
                XmlAttribute(name="codecViewPendingCapacity", value=self.codec_view_pending_capacity),
                XmlAttribute(name="queueSizeInitial", value=self.queue_size_initial),
                XmlAttribute(name="queueSizeIncrement", value=self.queue_size_increment),
                XmlAttribute(name="queueSizeMaxCapacity", value=self.queue_size_max_capacity),
                XmlAttribute(name="coreExecutorCapacity", value=self.core_executor_capacity),
                XmlAttribute(name="throwOnAssertionFail", value=self.throw_on_assertion_fail),
                XmlAttribute(name="disconnectOnPendingExceeded", value=self.disconnect_on_pending_exceeded),
                XmlAttribute(name="flushInterval", value=self.flush_interval),
                XmlAttribute(name="websocketSendBufferSizeLimit", value=self.websocket_send_buffer_size_limit),
                XmlAttribute(
                    name="websocketMaxBinaryMessageBufferSize", value=self.websocket_max_binary_message_buffer_size
                ),
                XmlAttribute(name="websocketMaxSessionIdleTimeout", value=self.websocket_max_session_idle_timeout),
                XmlAttribute(name="websocketSendTimeoutMs", value=self.websocket_send_timeout_ms),
                XmlAttribute(name="missionUidLimit", value=self.mission_uid_limit),
                XmlAttribute(name="missionContentLimit", value=self.mission_content_limit),
                XmlAttribute(name="nearCacheMaxSize", value=self.near_cache_max_size),
                XmlAttribute(name="cotCacheMaxSize", value=self.cot_cache_max_size),
                XmlAttribute(name="cotCacheBatchSize", value=self.cot_cache_batch_size),
                XmlAttribute(name="cotCacheMaxMemorySize", value=self.cot_cache_max_memory_size),
                XmlAttribute(name="springCacheMaxSize", value=self.spring_cache_max_size),
                XmlAttribute(name="springCacheBatchSize", value=self.spring_cache_batch_size),
                XmlAttribute(name="springCacheMaxMemorySize", value=self.spring_cache_max_memory_size),
                XmlAttribute(name="springCacheSizeScalingFactor", value=self.spring_cache_size_scaling_factor),
                XmlAttribute(name="onHeapEnabled", value=self.on_heap_enabled),
                XmlAttribute(name="cacheLastTouchedExpiryMinutes", value=self.cache_last_touched_expiry_minutes),
                XmlAttribute(name="enableCacheGroup", value=self.enable_cache_group),
                XmlAttribute(name="enableCacheGroupPerName", value=self.enable_cache_group_per_name),
                XmlAttribute(name="enableGetAllMissionsCacheWarmer", value=self.enable_get_all_missions_cache_warmer),
                XmlAttribute(
                    name="enableIndividualHydratedMissionsCacheWarmer",
                    value=self.enable_individual_hydrated_missions_cache_warmer,
                ),
                XmlAttribute(name="cacheCotInRepository", value=self.cache_cot_in_repository),
                XmlAttribute(name="messageTimestampCacheSizeItems", value=self.message_timestamp_cache_size_items),
                XmlAttribute(name="enableStoreForwardChat", value=self.enable_store_forward_chat),
                XmlAttribute(name="storeForwardQueryBufferMs", value=self.store_forward_query_buffer_ms),
                XmlAttribute(name="storeForwardSendBufferMs", value=self.store_forward_send_buffer_ms),
                XmlAttribute(name="enableClientEndpointCache", value=self.enable_client_endpoint_cache),
                XmlAttribute(
                    name="contactCacheUpdateRateLimitSeconds", value=self.contact_cache_update_rate_limit_seconds
                ),
                XmlAttribute(name="contactCacheRecencyLimitSeconds", value=self.contact_cache_recency_limit_seconds),
                XmlAttribute(name="pluginDatafeedCacheSeconds", value=self.plugin_datafeed_cache_seconds),
                XmlAttribute(name="caffeineFileCacheSeconds", value=self.caffeine_file_cache_seconds),
                XmlAttribute(name="groupDescriptionCacheSeconds", value=self.group_description_cache_seconds),
                *extra_xml_attributes(self),
            ],
            children=[
                XmlChild(name="priority", value=self.priority),
            ],
            content=order_xml_content(self._content),
            comments_before=self._comments_before,
            comments_after=self._comments_after,
            xml_declaration=xml_declaration,
        )

    def __str__(self) -> str:
        return self.to_xml()

    @classmethod
    def from_xml(cls, xml: typing.Union[str, XmlNode]) -> Queue:
        """
        Parses a `<queue>` XML element from a document string or a parsed node.

        Raises `ValueError` for malformed XML, an unexpected root element or invalid values. Unknown attributes are kept as extra attributes; text segments and child elements (declared or not) are preserved in document order.
        """
        node = parse_xml(xml, "queue")
        content = xml_content(node, {}, skip={"priority"})
        model = build_xml_model(
            cls,
            dict(
                priority=xml_child(node, {"priority": str}),
                pub_sub_capacity=xml_attribute(node, "pubSubCapacity"),
                outbound_capacity=xml_attribute(node, "outboundCapacity"),
                inbound_capacity=xml_attribute(node, "inboundCapacity"),
                codec_wrapper_capacity=xml_attribute(node, "codecWrapperCapacity"),
                tcp_write_queue_capacity=xml_attribute(node, "tcpWriteQueueCapacity"),
                disconnect_on_full=xml_attribute(node, "disconnectOnFull"),
                max_write_queue_size=xml_attribute(node, "maxWriteQueueSize"),
                default_exec_queue_size=xml_attribute(node, "defaultExecQueueSize"),
                default_max_pool_size=xml_attribute(node, "defaultMaxPoolSize"),
                default_max_pool_factor=xml_attribute(node, "defaultMaxPoolFactor"),
                message_write_queue_size=xml_attribute(node, "messageWriteQueueSize"),
                message_write_executor_queue_size=xml_attribute(node, "messageWriteExecutorQueueSize"),
                codec_view_pending_capacity=xml_attribute(node, "codecViewPendingCapacity"),
                queue_size_initial=xml_attribute(node, "queueSizeInitial"),
                queue_size_increment=xml_attribute(node, "queueSizeIncrement"),
                queue_size_max_capacity=xml_attribute(node, "queueSizeMaxCapacity"),
                core_executor_capacity=xml_attribute(node, "coreExecutorCapacity"),
                throw_on_assertion_fail=xml_attribute(node, "throwOnAssertionFail"),
                disconnect_on_pending_exceeded=xml_attribute(node, "disconnectOnPendingExceeded"),
                flush_interval=xml_attribute(node, "flushInterval"),
                websocket_send_buffer_size_limit=xml_attribute(node, "websocketSendBufferSizeLimit"),
                websocket_max_binary_message_buffer_size=xml_attribute(node, "websocketMaxBinaryMessageBufferSize"),
                websocket_max_session_idle_timeout=xml_attribute(node, "websocketMaxSessionIdleTimeout"),
                websocket_send_timeout_ms=xml_attribute(node, "websocketSendTimeoutMs"),
                mission_uid_limit=xml_attribute(node, "missionUidLimit"),
                mission_content_limit=xml_attribute(node, "missionContentLimit"),
                near_cache_max_size=xml_attribute(node, "nearCacheMaxSize"),
                cot_cache_max_size=xml_attribute(node, "cotCacheMaxSize"),
                cot_cache_batch_size=xml_attribute(node, "cotCacheBatchSize"),
                cot_cache_max_memory_size=xml_attribute(node, "cotCacheMaxMemorySize"),
                spring_cache_max_size=xml_attribute(node, "springCacheMaxSize"),
                spring_cache_batch_size=xml_attribute(node, "springCacheBatchSize"),
                spring_cache_max_memory_size=xml_attribute(node, "springCacheMaxMemorySize"),
                spring_cache_size_scaling_factor=xml_attribute(node, "springCacheSizeScalingFactor"),
                on_heap_enabled=xml_attribute(node, "onHeapEnabled"),
                cache_last_touched_expiry_minutes=xml_attribute(node, "cacheLastTouchedExpiryMinutes"),
                enable_cache_group=xml_attribute(node, "enableCacheGroup"),
                enable_cache_group_per_name=xml_attribute(node, "enableCacheGroupPerName"),
                enable_get_all_missions_cache_warmer=xml_attribute(node, "enableGetAllMissionsCacheWarmer"),
                enable_individual_hydrated_missions_cache_warmer=xml_attribute(
                    node, "enableIndividualHydratedMissionsCacheWarmer"
                ),
                cache_cot_in_repository=xml_attribute(node, "cacheCotInRepository"),
                message_timestamp_cache_size_items=xml_attribute(node, "messageTimestampCacheSizeItems"),
                enable_store_forward_chat=xml_attribute(node, "enableStoreForwardChat"),
                store_forward_query_buffer_ms=xml_attribute(node, "storeForwardQueryBufferMs"),
                store_forward_send_buffer_ms=xml_attribute(node, "storeForwardSendBufferMs"),
                enable_client_endpoint_cache=xml_attribute(node, "enableClientEndpointCache"),
                contact_cache_update_rate_limit_seconds=xml_attribute(node, "contactCacheUpdateRateLimitSeconds"),
                contact_cache_recency_limit_seconds=xml_attribute(node, "contactCacheRecencyLimitSeconds"),
                plugin_datafeed_cache_seconds=xml_attribute(node, "pluginDatafeedCacheSeconds"),
                caffeine_file_cache_seconds=xml_attribute(node, "caffeineFileCacheSeconds"),
                group_description_cache_seconds=xml_attribute(node, "groupDescriptionCacheSeconds"),
            ),
            node,
            {
                "pubSubCapacity",
                "outboundCapacity",
                "inboundCapacity",
                "codecWrapperCapacity",
                "tcpWriteQueueCapacity",
                "disconnectOnFull",
                "maxWriteQueueSize",
                "defaultExecQueueSize",
                "defaultMaxPoolSize",
                "defaultMaxPoolFactor",
                "messageWriteQueueSize",
                "messageWriteExecutorQueueSize",
                "codecViewPendingCapacity",
                "queueSizeInitial",
                "queueSizeIncrement",
                "queueSizeMaxCapacity",
                "coreExecutorCapacity",
                "throwOnAssertionFail",
                "disconnectOnPendingExceeded",
                "flushInterval",
                "websocketSendBufferSizeLimit",
                "websocketMaxBinaryMessageBufferSize",
                "websocketMaxSessionIdleTimeout",
                "websocketSendTimeoutMs",
                "missionUidLimit",
                "missionContentLimit",
                "nearCacheMaxSize",
                "cotCacheMaxSize",
                "cotCacheBatchSize",
                "cotCacheMaxMemorySize",
                "springCacheMaxSize",
                "springCacheBatchSize",
                "springCacheMaxMemorySize",
                "springCacheSizeScalingFactor",
                "onHeapEnabled",
                "cacheLastTouchedExpiryMinutes",
                "enableCacheGroup",
                "enableCacheGroupPerName",
                "enableGetAllMissionsCacheWarmer",
                "enableIndividualHydratedMissionsCacheWarmer",
                "cacheCotInRepository",
                "messageTimestampCacheSizeItems",
                "enableStoreForwardChat",
                "storeForwardQueryBufferMs",
                "storeForwardSendBufferMs",
                "enableClientEndpointCache",
                "contactCacheUpdateRateLimitSeconds",
                "contactCacheRecencyLimitSeconds",
                "pluginDatafeedCacheSeconds",
                "caffeineFileCacheSeconds",
                "groupDescriptionCacheSeconds",
            },
        )
        model._content[:] = content
        return model

    def add_child(self, child: XmlElement) -> Queue:
        """
        Appends an arbitrary child element (one the schema does not define) after the content added so far and returns this element.
        """
        self._content.append(child)
        return self

    def add_text(self, text: str) -> Queue:
        """
        Appends a text segment after the children added so far and returns this element, so text and child elements can be interleaved.
        """
        self._content.append(text)
        return self

    def comment(self, text: str) -> Queue:
        """
        Appends an XML comment (`<!--text-->`) inside this element, after the content added so far, and returns this element.
        """
        self._content.append(XmlComment(text))
        return self

    def comment_before(self, text: str) -> Queue:
        """
        Adds an XML comment rendered immediately before this element (as a sibling in its parent, or before the root element) and returns this element.
        """
        self._comments_before.append(XmlComment(text))
        return self

    def comment_after(self, text: str) -> Queue:
        """
        Adds an XML comment rendered immediately after this element (as a sibling in its parent, or after the root element) and returns this element.
        """
        self._comments_after.append(XmlComment(text))
        return self

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            copy_on_model_validation = "none"
            extra = pydantic.Extra.allow

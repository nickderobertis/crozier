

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
    check_xml_extra_attributes,
    extra_xml_attributes,
    order_xml_content,
    parse_xml,
    serialize_xml_element,
    xml_attribute,
    xml_child,
    xml_children,
    xml_content,
    xml_content_item,
)
from .announce import Announce
from .connector import Connector
from .data_feed import DataFeed
from .filter import Filter
from .input import Input


class Network(UniversalBaseModel):
    filter: typing.Optional[Filter] = None
    input: typing.Optional[typing.List[Input]] = None
    datafeed: typing.Optional[typing.List[DataFeed]] = None
    connector: typing.Optional[typing.List[Connector]] = None
    announce: typing.Optional[Announce] = None
    multicast_ttl: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="multicastTTL"), pydantic.Field(alias="multicastTTL")
    ] = None
    server_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="serverId"), pydantic.Field(alias="serverId")
    ] = None
    enterprise_sync_size_limit_mb: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="enterpriseSyncSizeLimitMB"),
        pydantic.Field(alias="enterpriseSyncSizeLimitMB"),
    ] = None
    enterprise_sync_size_upload_timeout_millis: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="enterpriseSyncSizeUploadTimeoutMillis"),
        pydantic.Field(alias="enterpriseSyncSizeUploadTimeoutMillis"),
    ] = None
    enterprise_sync_size_download_timeout_millis: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="enterpriseSyncSizeDownloadTimeoutMillis"),
        pydantic.Field(alias="enterpriseSyncSizeDownloadTimeoutMillis"),
    ] = None
    mission_package_auto_extract_size_limit_mb: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="missionPackageAutoExtractSizeLimitMB"),
        pydantic.Field(alias="missionPackageAutoExtractSizeLimitMB"),
    ] = None
    http_session_timeout_minutes: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="httpSessionTimeoutMinutes"),
        pydantic.Field(alias="httpSessionTimeoutMinutes"),
    ] = None
    ext_web_content_dir: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="extWebContentDir"), pydantic.Field(alias="extWebContentDir")
    ] = None
    tak_server_host: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="takServerHost"), pydantic.Field(alias="takServerHost")
    ] = None
    use_linux_epoll: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="useLinuxEpoll"), pydantic.Field(alias="useLinuxEpoll")
    ] = None
    allow_all_origins: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="allowAllOrigins"), pydantic.Field(alias="allowAllOrigins")
    ] = None
    enable_hsts: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="enableHSTS"), pydantic.Field(alias="enableHSTS")
    ] = None
    esync_enable_cache: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="esyncEnableCache"), pydantic.Field(alias="esyncEnableCache")
    ] = None
    esync_enable_cot_filter: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="esyncEnableCotFilter"), pydantic.Field(alias="esyncEnableCotFilter")
    ] = None
    esync_cot_filter: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="esyncCotFilter"), pydantic.Field(alias="esyncCotFilter")
    ] = None
    version: typing.Optional[str] = None
    web_ciphers: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="webCiphers"), pydantic.Field(alias="webCiphers")
    ] = None
    tomcat_pool_idle_to_max: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="tomcatPoolIdleToMax"), pydantic.Field(alias="tomcatPoolIdleToMax")
    ] = None
    tomcat_max_pool: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="tomcatMaxPool"), pydantic.Field(alias="tomcatMaxPool")
    ] = None
    tomcat_pool_multiplier: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="tomcatPoolMultiplier"), pydantic.Field(alias="tomcatPoolMultiplier")
    ] = None
    cloudwatch_namespace: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="cloudwatchNamespace"), pydantic.Field(alias="cloudwatchNamespace")
    ] = None
    cloudwatch_metrics_batch_size: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="cloudwatchMetricsBatchSize"),
        pydantic.Field(alias="cloudwatchMetricsBatchSize"),
    ] = None
    cloudwatch_enable: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="cloudwatchEnable"), pydantic.Field(alias="cloudwatchEnable")
    ] = None
    cloudwatch_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="cloudwatchName"), pydantic.Field(alias="cloudwatchName")
    ] = None
    mission_cop_tool: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="missionCopTool"), pydantic.Field(alias="missionCopTool")
    ] = None
    ping_timeout_seconds: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="pingTimeoutSeconds"), pydantic.Field(alias="pingTimeoutSeconds")
    ] = None
    ping_timeout_check_interval_seconds: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="pingTimeoutCheckIntervalSeconds"),
        pydantic.Field(alias="pingTimeoutCheckIntervalSeconds"),
    ] = None
    always_archive_mission_cot: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="alwaysArchiveMissionCot"),
        pydantic.Field(alias="alwaysArchiveMissionCot"),
    ] = None
    mission_create_groups_regex: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="missionCreateGroupsRegex"),
        pydantic.Field(alias="missionCreateGroupsRegex"),
    ] = None
    mission_delete_requires_owner: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="missionDeleteRequiresOwner"),
        pydantic.Field(alias="missionDeleteRequiresOwner"),
    ] = None
    _content: typing.List[XmlContent] = pydantic.PrivateAttr(default_factory=list)
    _comments_before: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)
    _comments_after: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)

    def to_xml(self, *, xml_declaration: bool = True) -> str:
        """
        Serializes this object as a `<network>` XML element, prefixed with the XML declaration unless `xml_declaration` is False.
        """
        return serialize_xml_element(
            name="network",
            namespace="http://bbn.com/marti/xml/config",
            attributes=[
                XmlAttribute(name="multicastTTL", value=self.multicast_ttl),
                XmlAttribute(name="serverId", value=self.server_id),
                XmlAttribute(name="enterpriseSyncSizeLimitMB", value=self.enterprise_sync_size_limit_mb),
                XmlAttribute(
                    name="enterpriseSyncSizeUploadTimeoutMillis", value=self.enterprise_sync_size_upload_timeout_millis
                ),
                XmlAttribute(
                    name="enterpriseSyncSizeDownloadTimeoutMillis",
                    value=self.enterprise_sync_size_download_timeout_millis,
                ),
                XmlAttribute(
                    name="missionPackageAutoExtractSizeLimitMB", value=self.mission_package_auto_extract_size_limit_mb
                ),
                XmlAttribute(name="httpSessionTimeoutMinutes", value=self.http_session_timeout_minutes),
                XmlAttribute(name="extWebContentDir", value=self.ext_web_content_dir),
                XmlAttribute(name="takServerHost", value=self.tak_server_host),
                XmlAttribute(name="useLinuxEpoll", value=self.use_linux_epoll),
                XmlAttribute(name="allowAllOrigins", value=self.allow_all_origins),
                XmlAttribute(name="enableHSTS", value=self.enable_hsts),
                XmlAttribute(name="esyncEnableCache", value=self.esync_enable_cache),
                XmlAttribute(name="esyncEnableCotFilter", value=self.esync_enable_cot_filter),
                XmlAttribute(name="esyncCotFilter", value=self.esync_cot_filter),
                XmlAttribute(name="version", value=self.version),
                XmlAttribute(name="webCiphers", value=self.web_ciphers),
                XmlAttribute(name="tomcatPoolIdleToMax", value=self.tomcat_pool_idle_to_max),
                XmlAttribute(name="tomcatMaxPool", value=self.tomcat_max_pool),
                XmlAttribute(name="tomcatPoolMultiplier", value=self.tomcat_pool_multiplier),
                XmlAttribute(name="cloudwatchNamespace", value=self.cloudwatch_namespace),
                XmlAttribute(name="cloudwatchMetricsBatchSize", value=self.cloudwatch_metrics_batch_size),
                XmlAttribute(name="cloudwatchEnable", value=self.cloudwatch_enable),
                XmlAttribute(name="cloudwatchName", value=self.cloudwatch_name),
                XmlAttribute(name="missionCopTool", value=self.mission_cop_tool),
                XmlAttribute(name="pingTimeoutSeconds", value=self.ping_timeout_seconds),
                XmlAttribute(name="pingTimeoutCheckIntervalSeconds", value=self.ping_timeout_check_interval_seconds),
                XmlAttribute(name="alwaysArchiveMissionCot", value=self.always_archive_mission_cot),
                XmlAttribute(name="MissionCreateGroupsRegex", value=self.mission_create_groups_regex),
                XmlAttribute(name="MissionDeleteRequiresOwner", value=self.mission_delete_requires_owner),
                *extra_xml_attributes(self),
            ],
            children=[
                XmlChild(name="input", value=self.input),
                XmlChild(name="datafeed", value=self.datafeed),
                XmlChild(name="connector", value=self.connector),
                XmlChild(name="announce", value=self.announce),
            ],
            content=order_xml_content(self._content, self.filter),
            comments_before=self._comments_before,
            comments_after=self._comments_after,
            xml_declaration=xml_declaration,
        )

    def __str__(self) -> str:
        return self.to_xml()

    def __init__(
        self,
        *,
        filter: typing.Optional[Filter] = None,
        input: typing.Optional[typing.List[Input]] = None,
        datafeed: typing.Optional[typing.List[DataFeed]] = None,
        connector: typing.Optional[typing.List[Connector]] = None,
        announce: typing.Optional[Announce] = None,
        multicast_ttl: typing.Optional[int] = None,
        server_id: typing.Optional[str] = None,
        enterprise_sync_size_limit_mb: typing.Optional[int] = None,
        enterprise_sync_size_upload_timeout_millis: typing.Optional[int] = None,
        enterprise_sync_size_download_timeout_millis: typing.Optional[int] = None,
        mission_package_auto_extract_size_limit_mb: typing.Optional[int] = None,
        http_session_timeout_minutes: typing.Optional[int] = None,
        ext_web_content_dir: typing.Optional[str] = None,
        tak_server_host: typing.Optional[str] = None,
        use_linux_epoll: typing.Optional[bool] = None,
        allow_all_origins: typing.Optional[bool] = None,
        enable_hsts: typing.Optional[bool] = None,
        esync_enable_cache: typing.Optional[int] = None,
        esync_enable_cot_filter: typing.Optional[bool] = None,
        esync_cot_filter: typing.Optional[str] = None,
        version: typing.Optional[str] = None,
        web_ciphers: typing.Optional[str] = None,
        tomcat_pool_idle_to_max: typing.Optional[bool] = None,
        tomcat_max_pool: typing.Optional[int] = None,
        tomcat_pool_multiplier: typing.Optional[int] = None,
        cloudwatch_namespace: typing.Optional[str] = None,
        cloudwatch_metrics_batch_size: typing.Optional[int] = None,
        cloudwatch_enable: typing.Optional[bool] = None,
        cloudwatch_name: typing.Optional[str] = None,
        mission_cop_tool: typing.Optional[str] = None,
        ping_timeout_seconds: typing.Optional[int] = None,
        ping_timeout_check_interval_seconds: typing.Optional[int] = None,
        always_archive_mission_cot: typing.Optional[bool] = None,
        mission_create_groups_regex: typing.Optional[str] = None,
        mission_delete_requires_owner: typing.Optional[bool] = None,
        **extra_attributes: str,
    ) -> None:
        """
        Parameters
        ----------
        filter : typing.Optional[Filter]

        input : typing.Optional[typing.List[Input]]

        datafeed : typing.Optional[typing.List[DataFeed]]

        connector : typing.Optional[typing.List[Connector]]

        announce : typing.Optional[Announce]

        multicast_ttl : typing.Optional[int]

        server_id : typing.Optional[str]

        enterprise_sync_size_limit_mb : typing.Optional[int]

        enterprise_sync_size_upload_timeout_millis : typing.Optional[int]

        enterprise_sync_size_download_timeout_millis : typing.Optional[int]

        mission_package_auto_extract_size_limit_mb : typing.Optional[int]

        http_session_timeout_minutes : typing.Optional[int]

        ext_web_content_dir : typing.Optional[str]

        tak_server_host : typing.Optional[str]

        use_linux_epoll : typing.Optional[bool]

        allow_all_origins : typing.Optional[bool]

        enable_hsts : typing.Optional[bool]

        esync_enable_cache : typing.Optional[int]

        esync_enable_cot_filter : typing.Optional[bool]

        esync_cot_filter : typing.Optional[str]

        version : typing.Optional[str]

        web_ciphers : typing.Optional[str]

        tomcat_pool_idle_to_max : typing.Optional[bool]

        tomcat_max_pool : typing.Optional[int]

        tomcat_pool_multiplier : typing.Optional[int]

        cloudwatch_namespace : typing.Optional[str]

        cloudwatch_metrics_batch_size : typing.Optional[int]

        cloudwatch_enable : typing.Optional[bool]

        cloudwatch_name : typing.Optional[str]

        mission_cop_tool : typing.Optional[str]

        ping_timeout_seconds : typing.Optional[int]

        ping_timeout_check_interval_seconds : typing.Optional[int]

        always_archive_mission_cot : typing.Optional[bool]

        mission_create_groups_regex : typing.Optional[str]

        mission_delete_requires_owner : typing.Optional[bool]

        **extra_attributes : str
            Additional XML attributes not declared in the API definition.
        """
        super().__init__(
            **check_xml_extra_attributes(
                type(self),
                {
                    "multicastTTL": "multicast_ttl",
                    "serverId": "server_id",
                    "enterpriseSyncSizeLimitMB": "enterprise_sync_size_limit_mb",
                    "enterpriseSyncSizeUploadTimeoutMillis": "enterprise_sync_size_upload_timeout_millis",
                    "enterpriseSyncSizeDownloadTimeoutMillis": "enterprise_sync_size_download_timeout_millis",
                    "missionPackageAutoExtractSizeLimitMB": "mission_package_auto_extract_size_limit_mb",
                    "httpSessionTimeoutMinutes": "http_session_timeout_minutes",
                    "extWebContentDir": "ext_web_content_dir",
                    "takServerHost": "tak_server_host",
                    "useLinuxEpoll": "use_linux_epoll",
                    "allowAllOrigins": "allow_all_origins",
                    "enableHSTS": "enable_hsts",
                    "esyncEnableCache": "esync_enable_cache",
                    "esyncEnableCotFilter": "esync_enable_cot_filter",
                    "esyncCotFilter": "esync_cot_filter",
                    "webCiphers": "web_ciphers",
                    "tomcatPoolIdleToMax": "tomcat_pool_idle_to_max",
                    "tomcatMaxPool": "tomcat_max_pool",
                    "tomcatPoolMultiplier": "tomcat_pool_multiplier",
                    "cloudwatchNamespace": "cloudwatch_namespace",
                    "cloudwatchMetricsBatchSize": "cloudwatch_metrics_batch_size",
                    "cloudwatchEnable": "cloudwatch_enable",
                    "cloudwatchName": "cloudwatch_name",
                    "missionCopTool": "mission_cop_tool",
                    "pingTimeoutSeconds": "ping_timeout_seconds",
                    "pingTimeoutCheckIntervalSeconds": "ping_timeout_check_interval_seconds",
                    "alwaysArchiveMissionCot": "always_archive_mission_cot",
                    "MissionCreateGroupsRegex": "mission_create_groups_regex",
                    "MissionDeleteRequiresOwner": "mission_delete_requires_owner",
                },
                dict(
                    filter=filter,
                    input=input,
                    datafeed=datafeed,
                    connector=connector,
                    announce=announce,
                    multicast_ttl=multicast_ttl,
                    server_id=server_id,
                    enterprise_sync_size_limit_mb=enterprise_sync_size_limit_mb,
                    enterprise_sync_size_upload_timeout_millis=enterprise_sync_size_upload_timeout_millis,
                    enterprise_sync_size_download_timeout_millis=enterprise_sync_size_download_timeout_millis,
                    mission_package_auto_extract_size_limit_mb=mission_package_auto_extract_size_limit_mb,
                    http_session_timeout_minutes=http_session_timeout_minutes,
                    ext_web_content_dir=ext_web_content_dir,
                    tak_server_host=tak_server_host,
                    use_linux_epoll=use_linux_epoll,
                    allow_all_origins=allow_all_origins,
                    enable_hsts=enable_hsts,
                    esync_enable_cache=esync_enable_cache,
                    esync_enable_cot_filter=esync_enable_cot_filter,
                    esync_cot_filter=esync_cot_filter,
                    version=version,
                    web_ciphers=web_ciphers,
                    tomcat_pool_idle_to_max=tomcat_pool_idle_to_max,
                    tomcat_max_pool=tomcat_max_pool,
                    tomcat_pool_multiplier=tomcat_pool_multiplier,
                    cloudwatch_namespace=cloudwatch_namespace,
                    cloudwatch_metrics_batch_size=cloudwatch_metrics_batch_size,
                    cloudwatch_enable=cloudwatch_enable,
                    cloudwatch_name=cloudwatch_name,
                    mission_cop_tool=mission_cop_tool,
                    ping_timeout_seconds=ping_timeout_seconds,
                    ping_timeout_check_interval_seconds=ping_timeout_check_interval_seconds,
                    always_archive_mission_cot=always_archive_mission_cot,
                    mission_create_groups_regex=mission_create_groups_regex,
                    mission_delete_requires_owner=mission_delete_requires_owner,
                ),
                extra_attributes,
            )
        )
        self._content.extend(order_xml_content([], self.filter))

    @classmethod
    def from_xml(cls, xml: typing.Union[str, XmlNode]) -> Network:
        """
        Parses a `<network>` XML element from a document string or a parsed node.

        Raises `ValueError` for malformed XML, an unexpected root element or invalid values. Unknown attributes are kept as extra attributes; text segments and child elements (declared or not) are preserved in document order.
        """
        node = parse_xml(xml, "network")
        content = xml_content(node, {"filter": Filter}, skip={"input", "datafeed", "connector", "announce"})
        model = build_xml_model(
            cls,
            dict(
                filter=xml_content_item(content, (Filter,)),
                input=xml_children(node, {"input": str}, optional=True),
                datafeed=xml_children(node, {"datafeed": str}, optional=True),
                connector=xml_children(node, {"connector": str}, optional=True),
                announce=xml_child(node, {"announce": str}),
                multicast_ttl=xml_attribute(node, "multicastTTL"),
                server_id=xml_attribute(node, "serverId"),
                enterprise_sync_size_limit_mb=xml_attribute(node, "enterpriseSyncSizeLimitMB"),
                enterprise_sync_size_upload_timeout_millis=xml_attribute(node, "enterpriseSyncSizeUploadTimeoutMillis"),
                enterprise_sync_size_download_timeout_millis=xml_attribute(
                    node, "enterpriseSyncSizeDownloadTimeoutMillis"
                ),
                mission_package_auto_extract_size_limit_mb=xml_attribute(node, "missionPackageAutoExtractSizeLimitMB"),
                http_session_timeout_minutes=xml_attribute(node, "httpSessionTimeoutMinutes"),
                ext_web_content_dir=xml_attribute(node, "extWebContentDir"),
                tak_server_host=xml_attribute(node, "takServerHost"),
                use_linux_epoll=xml_attribute(node, "useLinuxEpoll"),
                allow_all_origins=xml_attribute(node, "allowAllOrigins"),
                enable_hsts=xml_attribute(node, "enableHSTS"),
                esync_enable_cache=xml_attribute(node, "esyncEnableCache"),
                esync_enable_cot_filter=xml_attribute(node, "esyncEnableCotFilter"),
                esync_cot_filter=xml_attribute(node, "esyncCotFilter"),
                version=xml_attribute(node, "version"),
                web_ciphers=xml_attribute(node, "webCiphers"),
                tomcat_pool_idle_to_max=xml_attribute(node, "tomcatPoolIdleToMax"),
                tomcat_max_pool=xml_attribute(node, "tomcatMaxPool"),
                tomcat_pool_multiplier=xml_attribute(node, "tomcatPoolMultiplier"),
                cloudwatch_namespace=xml_attribute(node, "cloudwatchNamespace"),
                cloudwatch_metrics_batch_size=xml_attribute(node, "cloudwatchMetricsBatchSize"),
                cloudwatch_enable=xml_attribute(node, "cloudwatchEnable"),
                cloudwatch_name=xml_attribute(node, "cloudwatchName"),
                mission_cop_tool=xml_attribute(node, "missionCopTool"),
                ping_timeout_seconds=xml_attribute(node, "pingTimeoutSeconds"),
                ping_timeout_check_interval_seconds=xml_attribute(node, "pingTimeoutCheckIntervalSeconds"),
                always_archive_mission_cot=xml_attribute(node, "alwaysArchiveMissionCot"),
                mission_create_groups_regex=xml_attribute(node, "MissionCreateGroupsRegex"),
                mission_delete_requires_owner=xml_attribute(node, "MissionDeleteRequiresOwner"),
            ),
            node,
            {
                "multicastTTL",
                "serverId",
                "enterpriseSyncSizeLimitMB",
                "enterpriseSyncSizeUploadTimeoutMillis",
                "enterpriseSyncSizeDownloadTimeoutMillis",
                "missionPackageAutoExtractSizeLimitMB",
                "httpSessionTimeoutMinutes",
                "extWebContentDir",
                "takServerHost",
                "useLinuxEpoll",
                "allowAllOrigins",
                "enableHSTS",
                "esyncEnableCache",
                "esyncEnableCotFilter",
                "esyncCotFilter",
                "version",
                "webCiphers",
                "tomcatPoolIdleToMax",
                "tomcatMaxPool",
                "tomcatPoolMultiplier",
                "cloudwatchNamespace",
                "cloudwatchMetricsBatchSize",
                "cloudwatchEnable",
                "cloudwatchName",
                "missionCopTool",
                "pingTimeoutSeconds",
                "pingTimeoutCheckIntervalSeconds",
                "alwaysArchiveMissionCot",
                "MissionCreateGroupsRegex",
                "MissionDeleteRequiresOwner",
            },
        )
        model._content[:] = content
        return model

    def add_child(self, child: XmlElement) -> Network:
        """
        Appends an arbitrary child element (one the schema does not define) after the content added so far and returns this element.
        """
        self._content.append(child)
        return self

    def add_text(self, text: str) -> Network:
        """
        Appends a text segment after the children added so far and returns this element, so text and child elements can be interleaved.
        """
        self._content.append(text)
        return self

    def comment(self, text: str) -> Network:
        """
        Appends an XML comment (`<!--text-->`) inside this element, after the content added so far, and returns this element.
        """
        self._content.append(XmlComment(text))
        return self

    def comment_before(self, text: str) -> Network:
        """
        Adds an XML comment rendered immediately before this element (as a sibling in its parent, or before the root element) and returns this element.
        """
        self._comments_before.append(XmlComment(text))
        return self

    def comment_after(self, text: str) -> Network:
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

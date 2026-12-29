

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.xml_utilities import (
    XmlChild,
    XmlComment,
    XmlContent,
    XmlElement,
    XmlNode,
    append_xml_child,
    build_xml_model,
    check_xml_extra_attributes,
    extra_xml_attributes,
    order_xml_content,
    parse_xml,
    serialize_xml_element,
    xml_child,
    xml_children,
    xml_content,
    xml_content_items,
)
from .connection_qos_metrics import ConnectionQosMetrics
from .connection_scheduling import ConnectionScheduling
from .connection_v2backup_path_type import ConnectionV2BackupPathType
from .connection_v2endpoints import ConnectionV2Endpoints
from .connection_v2notifications import ConnectionV2Notifications
from .connection_v2status import ConnectionV2Status
from .link import Link


class ConnectionV2(UniversalBaseModel):
    name: str
    endpoints: typing.List[ConnectionV2Endpoints]
    description: typing.Optional[str] = None
    notifications: typing.Optional[typing.List[ConnectionV2Notifications]] = None
    scheduling: typing.Optional[ConnectionScheduling] = None
    qos_metrics: typing.Optional[typing.Dict[str, ConnectionQosMetrics]] = None
    paths: typing.Optional[typing.List[str]] = None
    status: typing.Optional[ConnectionV2Status] = pydantic.Field(default=None)
    """
    Connection Status
    """

    complete: typing.Optional[bool] = None
    quantity: typing.Optional[int] = None
    multi_path: typing.Optional[bool] = None
    preempt: typing.Optional[bool] = None
    backup_path_type: typing.Optional[ConnectionV2BackupPathType] = None
    exclusive_links: typing.Optional[typing.List[Link]] = None
    inclusive_links: typing.Optional[typing.List[Link]] = None
    _content: typing.List[XmlContent] = pydantic.PrivateAttr(default_factory=list)
    _comments_before: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)
    _comments_after: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)

    def to_xml(self, *, xml_declaration: bool = True) -> str:
        """
        Serializes this object as a `<Connection>` XML element, prefixed with the XML declaration unless `xml_declaration` is False.
        """
        return serialize_xml_element(
            name="Connection",
            attributes=[
                *extra_xml_attributes(self),
            ],
            children=[
                XmlChild(name="name", value=self.name),
                XmlChild(name="endpoints", value=self.endpoints),
                XmlChild(name="description", value=self.description),
                XmlChild(name="notifications", value=self.notifications),
                XmlChild(name="scheduling", value=self.scheduling),
                XmlChild(name="qos_metrics", value=self.qos_metrics),
                XmlChild(name="paths", value=self.paths),
                XmlChild(name="status", value=self.status),
                XmlChild(name="complete", value=self.complete),
                XmlChild(name="quantity", value=self.quantity),
                XmlChild(name="multi_path", value=self.multi_path),
                XmlChild(name="preempt", value=self.preempt),
                XmlChild(name="backup_path_type", value=self.backup_path_type),
            ],
            content=order_xml_content(self._content, self.exclusive_links, self.inclusive_links),
            comments_before=self._comments_before,
            comments_after=self._comments_after,
            xml_declaration=xml_declaration,
        )

    def __str__(self) -> str:
        return self.to_xml()

    def __init__(
        self,
        *,
        name: str,
        endpoints: typing.List[ConnectionV2Endpoints],
        description: typing.Optional[str] = None,
        notifications: typing.Optional[typing.List[ConnectionV2Notifications]] = None,
        scheduling: typing.Optional[ConnectionScheduling] = None,
        qos_metrics: typing.Optional[typing.Dict[str, ConnectionQosMetrics]] = None,
        paths: typing.Optional[typing.List[str]] = None,
        status: typing.Optional[ConnectionV2Status] = None,
        complete: typing.Optional[bool] = None,
        quantity: typing.Optional[int] = None,
        multi_path: typing.Optional[bool] = None,
        preempt: typing.Optional[bool] = None,
        backup_path_type: typing.Optional[ConnectionV2BackupPathType] = None,
        exclusive_links: typing.Optional[typing.List[Link]] = None,
        inclusive_links: typing.Optional[typing.List[Link]] = None,
        **extra_attributes: str,
    ) -> None:
        """
        Parameters
        ----------
        name : str

        endpoints : typing.List[ConnectionV2Endpoints]

        description : typing.Optional[str]

        notifications : typing.Optional[typing.List[ConnectionV2Notifications]]

        scheduling : typing.Optional[ConnectionScheduling]

        qos_metrics : typing.Optional[typing.Dict[str, ConnectionQosMetrics]]

        paths : typing.Optional[typing.List[str]]

        status : typing.Optional[ConnectionV2Status]
            Connection Status

        complete : typing.Optional[bool]

        quantity : typing.Optional[int]

        multi_path : typing.Optional[bool]

        preempt : typing.Optional[bool]

        backup_path_type : typing.Optional[ConnectionV2BackupPathType]

        exclusive_links : typing.Optional[typing.List[Link]]

        inclusive_links : typing.Optional[typing.List[Link]]

        **extra_attributes : str
            Additional XML attributes not declared in the API definition.
        """
        super().__init__(
            **check_xml_extra_attributes(
                type(self),
                {},
                dict(
                    name=name,
                    endpoints=endpoints,
                    description=description,
                    notifications=notifications,
                    scheduling=scheduling,
                    qos_metrics=qos_metrics,
                    paths=paths,
                    status=status,
                    complete=complete,
                    quantity=quantity,
                    multi_path=multi_path,
                    preempt=preempt,
                    backup_path_type=backup_path_type,
                    exclusive_links=exclusive_links,
                    inclusive_links=inclusive_links,
                ),
                extra_attributes,
            )
        )
        self._content.extend(order_xml_content([], self.exclusive_links, self.inclusive_links))

    @classmethod
    def from_xml(cls, xml: typing.Union[str, XmlNode]) -> ConnectionV2:
        """
        Parses a `<Connection>` XML element from a document string or a parsed node.

        Raises `ValueError` for malformed XML, an unexpected root element or invalid values. Unknown attributes are kept as extra attributes; text segments and child elements (declared or not) are preserved in document order.
        """
        node = parse_xml(xml, "Connection")
        content = xml_content(
            node,
            {"link": Link},
            skip={
                "name",
                "endpoints",
                "description",
                "notifications",
                "scheduling",
                "qos_metrics",
                "paths",
                "status",
                "complete",
                "quantity",
                "multi_path",
                "preempt",
                "backup_path_type",
            },
        )
        model = build_xml_model(
            cls,
            dict(
                name=xml_child(node, {"name": str}),
                endpoints=xml_children(node, {"endpoints": str}),
                description=xml_child(node, {"description": str}),
                notifications=xml_children(node, {"notifications": str}, optional=True),
                scheduling=xml_child(node, {"scheduling": str}),
                qos_metrics=xml_child(node, {"qos_metrics": str}),
                paths=xml_children(node, {"paths": str}, optional=True),
                status=xml_child(node, {"status": str}),
                complete=xml_child(node, {"complete": str}),
                quantity=xml_child(node, {"quantity": str}),
                multi_path=xml_child(node, {"multi_path": str}),
                preempt=xml_child(node, {"preempt": str}),
                backup_path_type=xml_child(node, {"backup_path_type": str}),
                exclusive_links=xml_content_items(content, (Link,), optional=True),
                inclusive_links=xml_content_items(content, (Link,), optional=True),
            ),
            node,
            (),
        )
        model._content[:] = content
        return model

    def add_child(self, child: XmlElement) -> ConnectionV2:
        """
        Appends an arbitrary child element (one the schema does not define) after the content added so far and returns this element.
        """
        self._content.append(child)
        return self

    def add_text(self, text: str) -> ConnectionV2:
        """
        Appends a text segment after the children added so far and returns this element, so text and child elements can be interleaved.
        """
        self._content.append(text)
        return self

    def comment(self, text: str) -> ConnectionV2:
        """
        Appends an XML comment (`<!--text-->`) inside this element, after the content added so far, and returns this element.
        """
        self._content.append(XmlComment(text))
        return self

    def comment_before(self, text: str) -> ConnectionV2:
        """
        Adds an XML comment rendered immediately before this element (as a sibling in its parent, or before the root element) and returns this element.
        """
        self._comments_before.append(XmlComment(text))
        return self

    def comment_after(self, text: str) -> ConnectionV2:
        """
        Adds an XML comment rendered immediately after this element (as a sibling in its parent, or after the root element) and returns this element.
        """
        self._comments_after.append(XmlComment(text))
        return self

    def link(
        self,
        *,
        id: str,
        name: str,
        short_name: typing.Optional[str] = None,
        bandwidth: typing.Optional[float] = None,
        residual_bandwidth: typing.Optional[float] = None,
        latency: typing.Optional[float] = None,
        packet_loss: typing.Optional[float] = None,
        availability: typing.Optional[float] = None,
        state: typing.Optional[str] = None,
        status: typing.Optional[str] = None,
        **extra_attributes: str,
    ) -> Link:
        """
        Appends a `<link>` child element and returns it.

        Parameters
        ----------
        id : str

        name : str

        short_name : typing.Optional[str]

        bandwidth : typing.Optional[float]

        residual_bandwidth : typing.Optional[float]

        latency : typing.Optional[float]

        packet_loss : typing.Optional[float]

        availability : typing.Optional[float]

        state : typing.Optional[str]

        status : typing.Optional[str]

        **extra_attributes : str
            Additional XML attributes not declared in the API definition.
        """
        child = Link(
            id=id,
            name=name,
            short_name=short_name,
            bandwidth=bandwidth,
            residual_bandwidth=residual_bandwidth,
            latency=latency,
            packet_loss=packet_loss,
            availability=availability,
            state=state,
            status=status,
            ports=[],
            **extra_attributes,
        )
        append_xml_child(self, "exclusive_links", child)
        return child

    def add_link(
        self,
        *,
        id: str,
        name: str,
        short_name: typing.Optional[str] = None,
        bandwidth: typing.Optional[float] = None,
        residual_bandwidth: typing.Optional[float] = None,
        latency: typing.Optional[float] = None,
        packet_loss: typing.Optional[float] = None,
        availability: typing.Optional[float] = None,
        state: typing.Optional[str] = None,
        status: typing.Optional[str] = None,
        **extra_attributes: str,
    ) -> Link:
        """
        Appends a `<link>` child element and returns it.

        Parameters
        ----------
        id : str

        name : str

        short_name : typing.Optional[str]

        bandwidth : typing.Optional[float]

        residual_bandwidth : typing.Optional[float]

        latency : typing.Optional[float]

        packet_loss : typing.Optional[float]

        availability : typing.Optional[float]

        state : typing.Optional[str]

        status : typing.Optional[str]

        **extra_attributes : str
            Additional XML attributes not declared in the API definition.
        """
        child = Link(
            id=id,
            name=name,
            short_name=short_name,
            bandwidth=bandwidth,
            residual_bandwidth=residual_bandwidth,
            latency=latency,
            packet_loss=packet_loss,
            availability=availability,
            state=state,
            status=status,
            ports=[],
            **extra_attributes,
        )
        append_xml_child(self, "inclusive_links", child)
        return child

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            copy_on_model_validation = "none"
            extra = pydantic.Extra.allow

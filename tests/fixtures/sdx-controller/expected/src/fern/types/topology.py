

from __future__ import annotations

import datetime as dt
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
    xml_content,
    xml_content_items,
)
from .link import Link
from .location import Location
from .node import Node


class Topology(UniversalBaseModel):
    id: str
    name: str
    version: int
    timestamp: dt.datetime
    nodes: typing.List[Node]
    links: typing.List[Link]
    _content: typing.List[XmlContent] = pydantic.PrivateAttr(default_factory=list)
    _comments_before: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)
    _comments_after: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)

    def to_xml(self, *, xml_declaration: bool = True) -> str:
        """
        Serializes this object as a `<topology>` XML element, prefixed with the XML declaration unless `xml_declaration` is False.
        """
        return serialize_xml_element(
            name="topology",
            attributes=[
                *extra_xml_attributes(self),
            ],
            children=[
                XmlChild(name="id", value=self.id),
                XmlChild(name="name", value=self.name),
                XmlChild(name="version", value=self.version),
                XmlChild(name="timestamp", value=self.timestamp),
            ],
            content=order_xml_content(self._content, self.nodes, self.links),
            comments_before=self._comments_before,
            comments_after=self._comments_after,
            xml_declaration=xml_declaration,
        )

    def __str__(self) -> str:
        return self.to_xml()

    def __init__(
        self,
        *,
        id: str,
        name: str,
        version: int,
        timestamp: dt.datetime,
        nodes: typing.List[Node],
        links: typing.List[Link],
        **extra_attributes: str,
    ) -> None:
        """
        Parameters
        ----------
        id : str

        name : str

        version : int

        timestamp : dt.datetime

        nodes : typing.List[Node]

        links : typing.List[Link]

        **extra_attributes : str
            Additional XML attributes not declared in the API definition.
        """
        super().__init__(
            **check_xml_extra_attributes(
                type(self),
                {},
                dict(id=id, name=name, version=version, timestamp=timestamp, nodes=nodes, links=links),
                extra_attributes,
            )
        )
        self._content.extend(order_xml_content([], self.nodes, self.links))

    @classmethod
    def from_xml(cls, xml: typing.Union[str, XmlNode]) -> Topology:
        """
        Parses a `<topology>` XML element from a document string or a parsed node.

        Raises `ValueError` for malformed XML, an unexpected root element or invalid values. Unknown attributes are kept as extra attributes; text segments and child elements (declared or not) are preserved in document order.
        """
        node = parse_xml(xml, "topology")
        content = xml_content(node, {"node": Node, "link": Link}, skip={"id", "name", "version", "timestamp"})
        model = build_xml_model(
            cls,
            dict(
                id=xml_child(node, {"id": str}),
                name=xml_child(node, {"name": str}),
                version=xml_child(node, {"version": str}),
                timestamp=xml_child(node, {"timestamp": str}),
                nodes=xml_content_items(content, (Node,)),
                links=xml_content_items(content, (Link,)),
            ),
            node,
            (),
        )
        model._content[:] = content
        return model

    def add_child(self, child: XmlElement) -> Topology:
        """
        Appends an arbitrary child element (one the schema does not define) after the content added so far and returns this element.
        """
        self._content.append(child)
        return self

    def add_text(self, text: str) -> Topology:
        """
        Appends a text segment after the children added so far and returns this element, so text and child elements can be interleaved.
        """
        self._content.append(text)
        return self

    def comment(self, text: str) -> Topology:
        """
        Appends an XML comment (`<!--text-->`) inside this element, after the content added so far, and returns this element.
        """
        self._content.append(XmlComment(text))
        return self

    def comment_before(self, text: str) -> Topology:
        """
        Adds an XML comment rendered immediately before this element (as a sibling in its parent, or before the root element) and returns this element.
        """
        self._comments_before.append(XmlComment(text))
        return self

    def comment_after(self, text: str) -> Topology:
        """
        Adds an XML comment rendered immediately after this element (as a sibling in its parent, or after the root element) and returns this element.
        """
        self._comments_after.append(XmlComment(text))
        return self

    def node(
        self,
        *,
        id: str,
        name: str,
        short_name: typing.Optional[str] = None,
        location: Location,
        **extra_attributes: str,
    ) -> Node:
        """
        Appends a `<node>` child element and returns it.

        Parameters
        ----------
        id : str

        name : str

        short_name : typing.Optional[str]

        location : Location

        **extra_attributes : str
            Additional XML attributes not declared in the API definition.
        """
        child = Node(id=id, name=name, short_name=short_name, location=location, ports=[], **extra_attributes)
        append_xml_child(self, "nodes", child)
        return child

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
        append_xml_child(self, "links", child)
        return child

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            copy_on_model_validation = "none"
            extra = pydantic.Extra.allow

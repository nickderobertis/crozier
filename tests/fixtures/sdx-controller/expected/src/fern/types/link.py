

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
    xml_content,
    xml_content_items,
)
from .port import Port


class Link(UniversalBaseModel):
    id: str
    name: str
    short_name: typing.Optional[str] = None
    ports: typing.List[Port]
    bandwidth: typing.Optional[float] = None
    residual_bandwidth: typing.Optional[float] = None
    latency: typing.Optional[float] = None
    packet_loss: typing.Optional[float] = None
    availability: typing.Optional[float] = None
    state: typing.Optional[str] = None
    status: typing.Optional[str] = None
    _content: typing.List[XmlContent] = pydantic.PrivateAttr(default_factory=list)
    _comments_before: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)
    _comments_after: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)

    def to_xml(self, *, xml_declaration: bool = True) -> str:
        """
        Serializes this object as a `<link>` XML element, prefixed with the XML declaration unless `xml_declaration` is False.
        """
        return serialize_xml_element(
            name="link",
            attributes=[
                *extra_xml_attributes(self),
            ],
            children=[
                XmlChild(name="id", value=self.id),
                XmlChild(name="name", value=self.name),
                XmlChild(name="short_name", value=self.short_name),
                XmlChild(name="bandwidth", value=self.bandwidth),
                XmlChild(name="residual_bandwidth", value=self.residual_bandwidth),
                XmlChild(name="latency", value=self.latency),
                XmlChild(name="packet_loss", value=self.packet_loss),
                XmlChild(name="availability", value=self.availability),
                XmlChild(name="state", value=self.state),
                XmlChild(name="status", value=self.status),
            ],
            content=order_xml_content(self._content, self.ports),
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
        short_name: typing.Optional[str] = None,
        ports: typing.List[Port],
        bandwidth: typing.Optional[float] = None,
        residual_bandwidth: typing.Optional[float] = None,
        latency: typing.Optional[float] = None,
        packet_loss: typing.Optional[float] = None,
        availability: typing.Optional[float] = None,
        state: typing.Optional[str] = None,
        status: typing.Optional[str] = None,
        **extra_attributes: str,
    ) -> None:
        """
        Parameters
        ----------
        id : str

        name : str

        short_name : typing.Optional[str]

        ports : typing.List[Port]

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
        super().__init__(
            **check_xml_extra_attributes(
                type(self),
                {},
                dict(
                    id=id,
                    name=name,
                    short_name=short_name,
                    ports=ports,
                    bandwidth=bandwidth,
                    residual_bandwidth=residual_bandwidth,
                    latency=latency,
                    packet_loss=packet_loss,
                    availability=availability,
                    state=state,
                    status=status,
                ),
                extra_attributes,
            )
        )
        self._content.extend(order_xml_content([], self.ports))

    @classmethod
    def from_xml(cls, xml: typing.Union[str, XmlNode]) -> Link:
        """
        Parses a `<link>` XML element from a document string or a parsed node.

        Raises `ValueError` for malformed XML, an unexpected root element or invalid values. Unknown attributes are kept as extra attributes; text segments and child elements (declared or not) are preserved in document order.
        """
        node = parse_xml(xml, "link")
        content = xml_content(
            node,
            {"port": Port},
            skip={
                "id",
                "name",
                "short_name",
                "bandwidth",
                "residual_bandwidth",
                "latency",
                "packet_loss",
                "availability",
                "state",
                "status",
            },
        )
        model = build_xml_model(
            cls,
            dict(
                id=xml_child(node, {"id": str}),
                name=xml_child(node, {"name": str}),
                short_name=xml_child(node, {"short_name": str}),
                ports=xml_content_items(content, (Port,)),
                bandwidth=xml_child(node, {"bandwidth": str}),
                residual_bandwidth=xml_child(node, {"residual_bandwidth": str}),
                latency=xml_child(node, {"latency": str}),
                packet_loss=xml_child(node, {"packet_loss": str}),
                availability=xml_child(node, {"availability": str}),
                state=xml_child(node, {"state": str}),
                status=xml_child(node, {"status": str}),
            ),
            node,
            (),
        )
        model._content[:] = content
        return model

    def add_child(self, child: XmlElement) -> Link:
        """
        Appends an arbitrary child element (one the schema does not define) after the content added so far and returns this element.
        """
        self._content.append(child)
        return self

    def add_text(self, text: str) -> Link:
        """
        Appends a text segment after the children added so far and returns this element, so text and child elements can be interleaved.
        """
        self._content.append(text)
        return self

    def comment(self, text: str) -> Link:
        """
        Appends an XML comment (`<!--text-->`) inside this element, after the content added so far, and returns this element.
        """
        self._content.append(XmlComment(text))
        return self

    def comment_before(self, text: str) -> Link:
        """
        Adds an XML comment rendered immediately before this element (as a sibling in its parent, or before the root element) and returns this element.
        """
        self._comments_before.append(XmlComment(text))
        return self

    def comment_after(self, text: str) -> Link:
        """
        Adds an XML comment rendered immediately after this element (as a sibling in its parent, or after the root element) and returns this element.
        """
        self._comments_after.append(XmlComment(text))
        return self

    def append(self, child: Port) -> Link:
        """
        Appends a child element and returns this element for chaining.
        """
        append_xml_child(self, "ports", child)
        return self

    def port(
        self,
        *,
        id: str,
        name: str,
        short_name: typing.Optional[str] = None,
        node: str,
        state: typing.Optional[str] = None,
        status: str,
        **extra_attributes: str,
    ) -> Port:
        """
        Appends a `<port>` child element and returns it.

        Parameters
        ----------
        id : str

        name : str

        short_name : typing.Optional[str]

        node : str

        state : typing.Optional[str]

        status : str

        **extra_attributes : str
            Additional XML attributes not declared in the API definition.
        """
        child = Port(id=id, name=name, short_name=short_name, node=node, state=state, status=status, **extra_attributes)
        append_xml_child(self, "ports", child)
        return child

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            copy_on_model_validation = "none"
            extra = pydantic.Extra.allow

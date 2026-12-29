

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
    build_xml_model,
    check_xml_extra_attributes,
    extra_xml_attributes,
    order_xml_content,
    parse_xml,
    serialize_xml_element,
    xml_child,
    xml_content,
    xml_content_item,
)
from .connection_status import ConnectionStatus
from .port import Port


class Connection(UniversalBaseModel):
    id: str
    name: str
    ingress_port: Port
    egress_port: Port
    quantity: typing.Optional[int] = None
    start_time: typing.Optional[dt.datetime] = None
    end_time: typing.Optional[dt.datetime] = None
    status: typing.Optional[ConnectionStatus] = pydantic.Field(default=None)
    """
    Connection Status
    """

    complete: typing.Optional[bool] = None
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
                XmlChild(name="id", value=self.id),
                XmlChild(name="name", value=self.name),
                XmlChild(name="quantity", value=self.quantity),
                XmlChild(name="start_time", value=self.start_time),
                XmlChild(name="end_time", value=self.end_time),
                XmlChild(name="status", value=self.status),
                XmlChild(name="complete", value=self.complete),
            ],
            content=order_xml_content(self._content, self.ingress_port, self.egress_port),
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
        ingress_port: Port,
        egress_port: Port,
        quantity: typing.Optional[int] = None,
        start_time: typing.Optional[dt.datetime] = None,
        end_time: typing.Optional[dt.datetime] = None,
        status: typing.Optional[ConnectionStatus] = None,
        complete: typing.Optional[bool] = None,
        **extra_attributes: str,
    ) -> None:
        """
        Parameters
        ----------
        id : str

        name : str

        ingress_port : Port

        egress_port : Port

        quantity : typing.Optional[int]

        start_time : typing.Optional[dt.datetime]

        end_time : typing.Optional[dt.datetime]

        status : typing.Optional[ConnectionStatus]
            Connection Status

        complete : typing.Optional[bool]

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
                    ingress_port=ingress_port,
                    egress_port=egress_port,
                    quantity=quantity,
                    start_time=start_time,
                    end_time=end_time,
                    status=status,
                    complete=complete,
                ),
                extra_attributes,
            )
        )
        self._content.extend(order_xml_content([], self.ingress_port, self.egress_port))

    @classmethod
    def from_xml(cls, xml: typing.Union[str, XmlNode]) -> Connection:
        """
        Parses a `<Connection>` XML element from a document string or a parsed node.

        Raises `ValueError` for malformed XML, an unexpected root element or invalid values. Unknown attributes are kept as extra attributes; text segments and child elements (declared or not) are preserved in document order.
        """
        node = parse_xml(xml, "Connection")
        content = xml_content(
            node, {"port": Port}, skip={"id", "name", "quantity", "start_time", "end_time", "status", "complete"}
        )
        model = build_xml_model(
            cls,
            dict(
                id=xml_child(node, {"id": str}),
                name=xml_child(node, {"name": str}),
                ingress_port=xml_content_item(content, (Port,)),
                egress_port=xml_content_item(content, (Port,)),
                quantity=xml_child(node, {"quantity": str}),
                start_time=xml_child(node, {"start_time": str}),
                end_time=xml_child(node, {"end_time": str}),
                status=xml_child(node, {"status": str}),
                complete=xml_child(node, {"complete": str}),
            ),
            node,
            (),
        )
        model._content[:] = content
        return model

    def add_child(self, child: XmlElement) -> Connection:
        """
        Appends an arbitrary child element (one the schema does not define) after the content added so far and returns this element.
        """
        self._content.append(child)
        return self

    def add_text(self, text: str) -> Connection:
        """
        Appends a text segment after the children added so far and returns this element, so text and child elements can be interleaved.
        """
        self._content.append(text)
        return self

    def comment(self, text: str) -> Connection:
        """
        Appends an XML comment (`<!--text-->`) inside this element, after the content added so far, and returns this element.
        """
        self._content.append(XmlComment(text))
        return self

    def comment_before(self, text: str) -> Connection:
        """
        Adds an XML comment rendered immediately before this element (as a sibling in its parent, or before the root element) and returns this element.
        """
        self._comments_before.append(XmlComment(text))
        return self

    def comment_after(self, text: str) -> Connection:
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

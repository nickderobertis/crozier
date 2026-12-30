

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.xml_utilities import (
    XmlAttribute,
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
    xml_attribute,
    xml_content,
    xml_content_items,
)
from .extdisco_services_item import ExtdiscoServicesItem


class Extdisco(UniversalBaseModel):
    type: typing.Optional[str] = None
    services: typing.Optional[typing.List[ExtdiscoServicesItem]] = None
    _content: typing.List[XmlContent] = pydantic.PrivateAttr(default_factory=list)
    _comments_before: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)
    _comments_after: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)

    def to_xml(self, *, xml_declaration: bool = True) -> str:
        """
        Serializes this object as a `<services>` XML element, prefixed with the XML declaration unless `xml_declaration` is False.
        """
        return serialize_xml_element(
            name="services",
            namespace="urn:xmpp:extdisco:2",
            attributes=[
                XmlAttribute(name="type", value=self.type),
                *extra_xml_attributes(self),
            ],
            children=[],
            content=order_xml_content(self._content, self.services),
            comments_before=self._comments_before,
            comments_after=self._comments_after,
            xml_declaration=xml_declaration,
        )

    def __str__(self) -> str:
        return self.to_xml()

    def __init__(
        self,
        *,
        type: typing.Optional[str] = None,
        services: typing.Optional[typing.List[ExtdiscoServicesItem]] = None,
        **extra_attributes: str,
    ) -> None:
        """
        Parameters
        ----------
        type : typing.Optional[str]

        services : typing.Optional[typing.List[ExtdiscoServicesItem]]

        **extra_attributes : str
            Additional XML attributes not declared in the API definition.
        """
        super().__init__(
            **check_xml_extra_attributes(type(self), {}, dict(type=type, services=services), extra_attributes)
        )
        self._content.extend(order_xml_content([], self.services))

    @classmethod
    def from_xml(cls, xml: typing.Union[str, XmlNode]) -> Extdisco:
        """
        Parses a `<services>` XML element from a document string or a parsed node.

        Raises `ValueError` for malformed XML, an unexpected root element or invalid values. Unknown attributes are kept as extra attributes; text segments and child elements (declared or not) are preserved in document order.
        """
        node = parse_xml(xml, "services")
        content = xml_content(node, {"service": ExtdiscoServicesItem})
        model = build_xml_model(
            cls,
            dict(
                type=xml_attribute(node, "type"),
                services=xml_content_items(content, (ExtdiscoServicesItem,), optional=True),
            ),
            node,
            {"type"},
        )
        model._content[:] = content
        return model

    def add_child(self, child: XmlElement) -> Extdisco:
        """
        Appends an arbitrary child element (one the schema does not define) after the content added so far and returns this element.
        """
        self._content.append(child)
        return self

    def add_text(self, text: str) -> Extdisco:
        """
        Appends a text segment after the children added so far and returns this element, so text and child elements can be interleaved.
        """
        self._content.append(text)
        return self

    def comment(self, text: str) -> Extdisco:
        """
        Appends an XML comment (`<!--text-->`) inside this element, after the content added so far, and returns this element.
        """
        self._content.append(XmlComment(text))
        return self

    def comment_before(self, text: str) -> Extdisco:
        """
        Adds an XML comment rendered immediately before this element (as a sibling in its parent, or before the root element) and returns this element.
        """
        self._comments_before.append(XmlComment(text))
        return self

    def comment_after(self, text: str) -> Extdisco:
        """
        Adds an XML comment rendered immediately after this element (as a sibling in its parent, or after the root element) and returns this element.
        """
        self._comments_after.append(XmlComment(text))
        return self

    def append(self, child: ExtdiscoServicesItem) -> Extdisco:
        """
        Appends a child element and returns this element for chaining.
        """
        append_xml_child(self, "services", child)
        return self

    def service(
        self,
        *,
        transport: typing.Optional[str] = None,
        type: str,
        port: typing.Optional[int] = None,
        host: str,
        expires: typing.Optional[str] = None,
        username: typing.Optional[str] = None,
        password: typing.Optional[str] = None,
        restricted: typing.Optional[bool] = None,
        name: typing.Optional[str] = None,
        **extra_attributes: str,
    ) -> ExtdiscoServicesItem:
        """
        Appends a `<service>` child element and returns it.

        Parameters
        ----------
        transport : typing.Optional[str]

        type : str

        port : typing.Optional[int]

        host : str

        expires : typing.Optional[str]

        username : typing.Optional[str]

        password : typing.Optional[str]

        restricted : typing.Optional[bool]

        name : typing.Optional[str]

        **extra_attributes : str
            Additional XML attributes not declared in the API definition.
        """
        child = ExtdiscoServicesItem(
            transport=transport,
            type=type,
            port=port,
            host=host,
            expires=expires,
            username=username,
            password=password,
            restricted=restricted,
            name=name,
            **extra_attributes,
        )
        append_xml_child(self, "services", child)
        return child

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            copy_on_model_validation = "none"
            extra = pydantic.Extra.allow



from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from ..core.xml_utilities import (
    XmlAttribute,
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
    xml_content,
)


class Xmpp(UniversalBaseModel):
    xmpp_host: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="xmppHost"), pydantic.Field(alias="xmppHost")
    ] = None
    xmpp_port: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="xmppPort"), pydantic.Field(alias="xmppPort")
    ] = None
    tak_server_host: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="takServerHost"), pydantic.Field(alias="takServerHost")
    ] = None
    tak_server_port: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="takServerPort"), pydantic.Field(alias="takServerPort")
    ] = None
    xmpp_shared_secret: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="xmppSharedSecret"), pydantic.Field(alias="xmppSharedSecret")
    ] = None
    xmpp_component_retry_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="xmppComponentRetryCount"),
        pydantic.Field(alias="xmppComponentRetryCount"),
    ] = None
    xmpp_component_retry_delay: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="xmppComponentRetryDelay"),
        pydantic.Field(alias="xmppComponentRetryDelay"),
    ] = None
    _content: typing.List[XmlContent] = pydantic.PrivateAttr(default_factory=list)
    _comments_before: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)
    _comments_after: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)

    def to_xml(self, *, xml_declaration: bool = True) -> str:
        """
        Serializes this object as a `<xmpp>` XML element, prefixed with the XML declaration unless `xml_declaration` is False.
        """
        return serialize_xml_element(
            name="xmpp",
            namespace="http://bbn.com/marti/xml/config",
            attributes=[
                XmlAttribute(name="xmppHost", value=self.xmpp_host),
                XmlAttribute(name="xmppPort", value=self.xmpp_port),
                XmlAttribute(name="takServerHost", value=self.tak_server_host),
                XmlAttribute(name="takServerPort", value=self.tak_server_port),
                XmlAttribute(name="xmppSharedSecret", value=self.xmpp_shared_secret),
                XmlAttribute(name="xmppComponentRetryCount", value=self.xmpp_component_retry_count),
                XmlAttribute(name="xmppComponentRetryDelay", value=self.xmpp_component_retry_delay),
                *extra_xml_attributes(self),
            ],
            children=[],
            content=order_xml_content(self._content),
            comments_before=self._comments_before,
            comments_after=self._comments_after,
            xml_declaration=xml_declaration,
        )

    def __str__(self) -> str:
        return self.to_xml()

    @classmethod
    def from_xml(cls, xml: typing.Union[str, XmlNode]) -> Xmpp:
        """
        Parses a `<xmpp>` XML element from a document string or a parsed node.

        Raises `ValueError` for malformed XML, an unexpected root element or invalid values. Unknown attributes are kept as extra attributes; text segments and child elements (declared or not) are preserved in document order.
        """
        node = parse_xml(xml, "xmpp")
        content = xml_content(node, {})
        model = build_xml_model(
            cls,
            dict(
                xmpp_host=xml_attribute(node, "xmppHost"),
                xmpp_port=xml_attribute(node, "xmppPort"),
                tak_server_host=xml_attribute(node, "takServerHost"),
                tak_server_port=xml_attribute(node, "takServerPort"),
                xmpp_shared_secret=xml_attribute(node, "xmppSharedSecret"),
                xmpp_component_retry_count=xml_attribute(node, "xmppComponentRetryCount"),
                xmpp_component_retry_delay=xml_attribute(node, "xmppComponentRetryDelay"),
            ),
            node,
            {
                "xmppHost",
                "xmppPort",
                "takServerHost",
                "takServerPort",
                "xmppSharedSecret",
                "xmppComponentRetryCount",
                "xmppComponentRetryDelay",
            },
        )
        model._content[:] = content
        return model

    def add_child(self, child: XmlElement) -> Xmpp:
        """
        Appends an arbitrary child element (one the schema does not define) after the content added so far and returns this element.
        """
        self._content.append(child)
        return self

    def add_text(self, text: str) -> Xmpp:
        """
        Appends a text segment after the children added so far and returns this element, so text and child elements can be interleaved.
        """
        self._content.append(text)
        return self

    def comment(self, text: str) -> Xmpp:
        """
        Appends an XML comment (`<!--text-->`) inside this element, after the content added so far, and returns this element.
        """
        self._content.append(XmlComment(text))
        return self

    def comment_before(self, text: str) -> Xmpp:
        """
        Adds an XML comment rendered immediately before this element (as a sibling in its parent, or before the root element) and returns this element.
        """
        self._comments_before.append(XmlComment(text))
        return self

    def comment_after(self, text: str) -> Xmpp:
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

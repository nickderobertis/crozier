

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


class Connection(UniversalBaseModel):
    url: typing.Optional[str] = None
    username: typing.Optional[str] = None
    password: typing.Optional[str] = None
    ssl_enabled: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="sslEnabled"), pydantic.Field(alias="sslEnabled")
    ] = None
    ssl_mode: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="sslMode"), pydantic.Field(alias="sslMode")
    ] = None
    ssl_cert: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="sslCert"), pydantic.Field(alias="sslCert")
    ] = None
    ssl_key: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="sslKey"), pydantic.Field(alias="sslKey")
    ] = None
    ssl_root_cert: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="sslRootCert"), pydantic.Field(alias="sslRootCert")
    ] = None
    query_buffer_max_memory_percentage: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="queryBufferMaxMemoryPercentage"),
        pydantic.Field(alias="queryBufferMaxMemoryPercentage"),
    ] = None
    _content: typing.List[XmlContent] = pydantic.PrivateAttr(default_factory=list)
    _comments_before: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)
    _comments_after: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)

    def to_xml(self, *, xml_declaration: bool = True) -> str:
        """
        Serializes this object as a `<connection>` XML element, prefixed with the XML declaration unless `xml_declaration` is False.
        """
        return serialize_xml_element(
            name="connection",
            namespace="http://bbn.com/marti/xml/config",
            attributes=[
                XmlAttribute(name="url", value=self.url),
                XmlAttribute(name="username", value=self.username),
                XmlAttribute(name="password", value=self.password),
                XmlAttribute(name="sslEnabled", value=self.ssl_enabled),
                XmlAttribute(name="sslMode", value=self.ssl_mode),
                XmlAttribute(name="sslCert", value=self.ssl_cert),
                XmlAttribute(name="sslKey", value=self.ssl_key),
                XmlAttribute(name="sslRootCert", value=self.ssl_root_cert),
                XmlAttribute(name="queryBufferMaxMemoryPercentage", value=self.query_buffer_max_memory_percentage),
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
    def from_xml(cls, xml: typing.Union[str, XmlNode]) -> Connection:
        """
        Parses a `<connection>` XML element from a document string or a parsed node.

        Raises `ValueError` for malformed XML, an unexpected root element or invalid values. Unknown attributes are kept as extra attributes; text segments and child elements (declared or not) are preserved in document order.
        """
        node = parse_xml(xml, "connection")
        content = xml_content(node, {})
        model = build_xml_model(
            cls,
            dict(
                url=xml_attribute(node, "url"),
                username=xml_attribute(node, "username"),
                password=xml_attribute(node, "password"),
                ssl_enabled=xml_attribute(node, "sslEnabled"),
                ssl_mode=xml_attribute(node, "sslMode"),
                ssl_cert=xml_attribute(node, "sslCert"),
                ssl_key=xml_attribute(node, "sslKey"),
                ssl_root_cert=xml_attribute(node, "sslRootCert"),
                query_buffer_max_memory_percentage=xml_attribute(node, "queryBufferMaxMemoryPercentage"),
            ),
            node,
            {
                "url",
                "username",
                "password",
                "sslEnabled",
                "sslMode",
                "sslCert",
                "sslKey",
                "sslRootCert",
                "queryBufferMaxMemoryPercentage",
            },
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

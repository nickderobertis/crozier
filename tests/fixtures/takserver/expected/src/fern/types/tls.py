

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
    append_xml_child,
    build_xml_model,
    extra_xml_attributes,
    order_xml_content,
    parse_xml,
    serialize_xml_element,
    xml_attribute,
    xml_children,
    xml_content,
)
from .crl import Crl


class Tls(UniversalBaseModel):
    crl: typing.Optional[typing.List[Crl]] = None
    keystore: typing.Optional[str] = None
    keystore_file: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="keystoreFile"), pydantic.Field(alias="keystoreFile")
    ] = None
    keystore_pass: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="keystorePass"), pydantic.Field(alias="keystorePass")
    ] = None
    truststore: typing.Optional[str] = None
    truststore_file: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="truststoreFile"), pydantic.Field(alias="truststoreFile")
    ] = None
    truststore_pass: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="truststorePass"), pydantic.Field(alias="truststorePass")
    ] = None
    context: typing.Optional[str] = None
    ciphers: typing.Optional[str] = None
    keymanager: typing.Optional[str] = None
    enable_ocsp: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="enableOCSP"), pydantic.Field(alias="enableOCSP")
    ] = None
    responder_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="responderUrl"), pydantic.Field(alias="responderUrl")
    ] = None
    _content: typing.List[XmlContent] = pydantic.PrivateAttr(default_factory=list)
    _comments_before: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)
    _comments_after: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)

    def to_xml(self, *, xml_declaration: bool = True) -> str:
        """
        Serializes this object as a `<tls>` XML element, prefixed with the XML declaration unless `xml_declaration` is False.
        """
        return serialize_xml_element(
            name="tls",
            namespace="http://bbn.com/marti/xml/config",
            attributes=[
                XmlAttribute(name="keystore", value=self.keystore),
                XmlAttribute(name="keystoreFile", value=self.keystore_file),
                XmlAttribute(name="keystorePass", value=self.keystore_pass),
                XmlAttribute(name="truststore", value=self.truststore),
                XmlAttribute(name="truststoreFile", value=self.truststore_file),
                XmlAttribute(name="truststorePass", value=self.truststore_pass),
                XmlAttribute(name="context", value=self.context),
                XmlAttribute(name="ciphers", value=self.ciphers),
                XmlAttribute(name="keymanager", value=self.keymanager),
                XmlAttribute(name="enableOCSP", value=self.enable_ocsp),
                XmlAttribute(name="responderUrl", value=self.responder_url),
                *extra_xml_attributes(self),
            ],
            children=[
                XmlChild(name="crl", value=self.crl),
            ],
            content=order_xml_content(self._content),
            comments_before=self._comments_before,
            comments_after=self._comments_after,
            xml_declaration=xml_declaration,
        )

    def __str__(self) -> str:
        return self.to_xml()

    @classmethod
    def from_xml(cls, xml: typing.Union[str, XmlNode]) -> Tls:
        """
        Parses a `<tls>` XML element from a document string or a parsed node.

        Raises `ValueError` for malformed XML, an unexpected root element or invalid values. Unknown attributes are kept as extra attributes; text segments and child elements (declared or not) are preserved in document order.
        """
        node = parse_xml(xml, "tls")
        content = xml_content(node, {}, skip={"crl"})
        model = build_xml_model(
            cls,
            dict(
                crl=xml_children(node, {"crl": str}, optional=True),
                keystore=xml_attribute(node, "keystore"),
                keystore_file=xml_attribute(node, "keystoreFile"),
                keystore_pass=xml_attribute(node, "keystorePass"),
                truststore=xml_attribute(node, "truststore"),
                truststore_file=xml_attribute(node, "truststoreFile"),
                truststore_pass=xml_attribute(node, "truststorePass"),
                context=xml_attribute(node, "context"),
                ciphers=xml_attribute(node, "ciphers"),
                keymanager=xml_attribute(node, "keymanager"),
                enable_ocsp=xml_attribute(node, "enableOCSP"),
                responder_url=xml_attribute(node, "responderUrl"),
            ),
            node,
            {
                "keystore",
                "keystoreFile",
                "keystorePass",
                "truststore",
                "truststoreFile",
                "truststorePass",
                "context",
                "ciphers",
                "keymanager",
                "enableOCSP",
                "responderUrl",
            },
        )
        model._content[:] = content
        return model

    def add_child(self, child: XmlElement) -> Tls:
        """
        Appends an arbitrary child element (one the schema does not define) after the content added so far and returns this element.
        """
        self._content.append(child)
        return self

    def add_text(self, text: str) -> Tls:
        """
        Appends a text segment after the children added so far and returns this element, so text and child elements can be interleaved.
        """
        self._content.append(text)
        return self

    def comment(self, text: str) -> Tls:
        """
        Appends an XML comment (`<!--text-->`) inside this element, after the content added so far, and returns this element.
        """
        self._content.append(XmlComment(text))
        return self

    def comment_before(self, text: str) -> Tls:
        """
        Adds an XML comment rendered immediately before this element (as a sibling in its parent, or before the root element) and returns this element.
        """
        self._comments_before.append(XmlComment(text))
        return self

    def comment_after(self, text: str) -> Tls:
        """
        Adds an XML comment rendered immediately after this element (as a sibling in its parent, or after the root element) and returns this element.
        """
        self._comments_after.append(XmlComment(text))
        return self

    def append(self, child: Crl) -> Tls:
        """
        Appends a child element and returns this element for chaining.
        """
        append_xml_child(self, "crl", child)
        return self

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            copy_on_model_validation = "none"
            extra = pydantic.Extra.allow

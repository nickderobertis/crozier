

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
from .certificate_config import CertificateConfig
from .certificate_signing_ca import CertificateSigningCa
from .microsoft_ca_config import MicrosoftCaConfig
from .tak_server_ca_config import TakServerCaConfig


class CertificateSigning(UniversalBaseModel):
    certificate_config: typing_extensions.Annotated[
        CertificateConfig, FieldMetadata(alias="certificateConfig"), pydantic.Field(alias="certificateConfig")
    ]
    microsoft_ca_config: typing_extensions.Annotated[
        typing.Optional[MicrosoftCaConfig],
        FieldMetadata(alias="microsoftCAConfig"),
        pydantic.Field(alias="microsoftCAConfig"),
    ] = None
    ca: typing.Optional[CertificateSigningCa] = None
    takserver_ca_config: typing_extensions.Annotated[
        typing.Optional[TakServerCaConfig],
        FieldMetadata(alias="takserverCAConfig"),
        pydantic.Field(alias="takserverCAConfig"),
    ] = None
    _content: typing.List[XmlContent] = pydantic.PrivateAttr(default_factory=list)
    _comments_before: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)
    _comments_after: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)

    def to_xml(self, *, xml_declaration: bool = True) -> str:
        """
        Serializes this object as a `<certificateSigning>` XML element, prefixed with the XML declaration unless `xml_declaration` is False.
        """
        return serialize_xml_element(
            name="certificateSigning",
            namespace="http://bbn.com/marti/xml/config",
            attributes=[
                XmlAttribute(name="CA", value=self.ca),
                *extra_xml_attributes(self),
            ],
            children=[
                XmlChild(name="certificateConfig", value=self.certificate_config),
                XmlChild(name="microsoftCAConfig", value=self.microsoft_ca_config),
                XmlChild(name="takserverCAConfig", value=self.takserver_ca_config),
            ],
            content=order_xml_content(self._content),
            comments_before=self._comments_before,
            comments_after=self._comments_after,
            xml_declaration=xml_declaration,
        )

    def __str__(self) -> str:
        return self.to_xml()

    @classmethod
    def from_xml(cls, xml: typing.Union[str, XmlNode]) -> CertificateSigning:
        """
        Parses a `<certificateSigning>` XML element from a document string or a parsed node.

        Raises `ValueError` for malformed XML, an unexpected root element or invalid values. Unknown attributes are kept as extra attributes; text segments and child elements (declared or not) are preserved in document order.
        """
        node = parse_xml(xml, "certificateSigning")
        content = xml_content(node, {}, skip={"certificateConfig", "microsoftCAConfig", "takserverCAConfig"})
        model = build_xml_model(
            cls,
            dict(
                certificate_config=xml_child(node, {"certificateConfig": str}),
                microsoft_ca_config=xml_child(node, {"microsoftCAConfig": str}),
                ca=xml_attribute(node, "CA"),
                takserver_ca_config=xml_child(node, {"takserverCAConfig": str}),
            ),
            node,
            {"CA"},
        )
        model._content[:] = content
        return model

    def add_child(self, child: XmlElement) -> CertificateSigning:
        """
        Appends an arbitrary child element (one the schema does not define) after the content added so far and returns this element.
        """
        self._content.append(child)
        return self

    def add_text(self, text: str) -> CertificateSigning:
        """
        Appends a text segment after the children added so far and returns this element, so text and child elements can be interleaved.
        """
        self._content.append(text)
        return self

    def comment(self, text: str) -> CertificateSigning:
        """
        Appends an XML comment (`<!--text-->`) inside this element, after the content added so far, and returns this element.
        """
        self._content.append(XmlComment(text))
        return self

    def comment_before(self, text: str) -> CertificateSigning:
        """
        Adds an XML comment rendered immediately before this element (as a sibling in its parent, or before the root element) and returns this element.
        """
        self._comments_before.append(XmlComment(text))
        return self

    def comment_after(self, text: str) -> CertificateSigning:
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

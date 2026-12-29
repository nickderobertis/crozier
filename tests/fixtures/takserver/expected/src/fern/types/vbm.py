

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


class Vbm(UniversalBaseModel):
    enabled: typing.Optional[bool] = None
    disable_sa_sharing: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="disableSASharing"), pydantic.Field(alias="disableSASharing")
    ] = None
    disable_chat_sharing: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="disableChatSharing"), pydantic.Field(alias="disableChatSharing")
    ] = None
    return_cops_with_public_missions: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="returnCopsWithPublicMissions"),
        pydantic.Field(alias="returnCopsWithPublicMissions"),
    ] = None
    ism_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="ismUrl"), pydantic.Field(alias="ismUrl")
    ] = None
    ism_connect_timeout_seconds: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="ismConnectTimeoutSeconds"),
        pydantic.Field(alias="ismConnectTimeoutSeconds"),
    ] = None
    ism_read_timeout_seconds: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="ismReadTimeoutSeconds"),
        pydantic.Field(alias="ismReadTimeoutSeconds"),
    ] = None
    ism_strict_enforcing: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="ismStrictEnforcing"), pydantic.Field(alias="ismStrictEnforcing")
    ] = None
    network_classification: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="networkClassification"),
        pydantic.Field(alias="networkClassification"),
    ] = None
    _content: typing.List[XmlContent] = pydantic.PrivateAttr(default_factory=list)
    _comments_before: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)
    _comments_after: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)

    def to_xml(self, *, xml_declaration: bool = True) -> str:
        """
        Serializes this object as a `<vbm>` XML element, prefixed with the XML declaration unless `xml_declaration` is False.
        """
        return serialize_xml_element(
            name="vbm",
            namespace="http://bbn.com/marti/xml/config",
            attributes=[
                XmlAttribute(name="enabled", value=self.enabled),
                XmlAttribute(name="disableSASharing", value=self.disable_sa_sharing),
                XmlAttribute(name="disableChatSharing", value=self.disable_chat_sharing),
                XmlAttribute(name="returnCopsWithPublicMissions", value=self.return_cops_with_public_missions),
                XmlAttribute(name="ismUrl", value=self.ism_url),
                XmlAttribute(name="ismConnectTimeoutSeconds", value=self.ism_connect_timeout_seconds),
                XmlAttribute(name="ismReadTimeoutSeconds", value=self.ism_read_timeout_seconds),
                XmlAttribute(name="ismStrictEnforcing", value=self.ism_strict_enforcing),
                XmlAttribute(name="networkClassification", value=self.network_classification),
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
    def from_xml(cls, xml: typing.Union[str, XmlNode]) -> Vbm:
        """
        Parses a `<vbm>` XML element from a document string or a parsed node.

        Raises `ValueError` for malformed XML, an unexpected root element or invalid values. Unknown attributes are kept as extra attributes; text segments and child elements (declared or not) are preserved in document order.
        """
        node = parse_xml(xml, "vbm")
        content = xml_content(node, {})
        model = build_xml_model(
            cls,
            dict(
                enabled=xml_attribute(node, "enabled"),
                disable_sa_sharing=xml_attribute(node, "disableSASharing"),
                disable_chat_sharing=xml_attribute(node, "disableChatSharing"),
                return_cops_with_public_missions=xml_attribute(node, "returnCopsWithPublicMissions"),
                ism_url=xml_attribute(node, "ismUrl"),
                ism_connect_timeout_seconds=xml_attribute(node, "ismConnectTimeoutSeconds"),
                ism_read_timeout_seconds=xml_attribute(node, "ismReadTimeoutSeconds"),
                ism_strict_enforcing=xml_attribute(node, "ismStrictEnforcing"),
                network_classification=xml_attribute(node, "networkClassification"),
            ),
            node,
            {
                "enabled",
                "disableSASharing",
                "disableChatSharing",
                "returnCopsWithPublicMissions",
                "ismUrl",
                "ismConnectTimeoutSeconds",
                "ismReadTimeoutSeconds",
                "ismStrictEnforcing",
                "networkClassification",
            },
        )
        model._content[:] = content
        return model

    def add_child(self, child: XmlElement) -> Vbm:
        """
        Appends an arbitrary child element (one the schema does not define) after the content added so far and returns this element.
        """
        self._content.append(child)
        return self

    def add_text(self, text: str) -> Vbm:
        """
        Appends a text segment after the children added so far and returns this element, so text and child elements can be interleaved.
        """
        self._content.append(text)
        return self

    def comment(self, text: str) -> Vbm:
        """
        Appends an XML comment (`<!--text-->`) inside this element, after the content added so far, and returns this element.
        """
        self._content.append(XmlComment(text))
        return self

    def comment_before(self, text: str) -> Vbm:
        """
        Adds an XML comment rendered immediately before this element (as a sibling in its parent, or before the root element) and returns this element.
        """
        self._comments_before.append(XmlComment(text))
        return self

    def comment_after(self, text: str) -> Vbm:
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

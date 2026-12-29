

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


class Logging(UniversalBaseModel):
    json_format_enabled: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="jsonFormatEnabled"), pydantic.Field(alias="jsonFormatEnabled")
    ] = None
    audit_logging_enabled: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="auditLoggingEnabled"), pydantic.Field(alias="auditLoggingEnabled")
    ] = None
    pretty_logging_enabled: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="prettyLoggingEnabled"), pydantic.Field(alias="prettyLoggingEnabled")
    ] = None
    line_separator_included: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="lineSeparatorIncluded"),
        pydantic.Field(alias="lineSeparatorIncluded"),
    ] = None
    double_spaced: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="doubleSpaced"), pydantic.Field(alias="doubleSpaced")
    ] = None
    http_access_enabled: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="httpAccessEnabled"), pydantic.Field(alias="httpAccessEnabled")
    ] = None
    _content: typing.List[XmlContent] = pydantic.PrivateAttr(default_factory=list)
    _comments_before: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)
    _comments_after: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)

    def to_xml(self, *, xml_declaration: bool = True) -> str:
        """
        Serializes this object as a `<logging>` XML element, prefixed with the XML declaration unless `xml_declaration` is False.
        """
        return serialize_xml_element(
            name="logging",
            namespace="http://bbn.com/marti/xml/config",
            attributes=[
                XmlAttribute(name="jsonFormatEnabled", value=self.json_format_enabled),
                XmlAttribute(name="auditLoggingEnabled", value=self.audit_logging_enabled),
                XmlAttribute(name="prettyLoggingEnabled", value=self.pretty_logging_enabled),
                XmlAttribute(name="lineSeparatorIncluded", value=self.line_separator_included),
                XmlAttribute(name="doubleSpaced", value=self.double_spaced),
                XmlAttribute(name="httpAccessEnabled", value=self.http_access_enabled),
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
    def from_xml(cls, xml: typing.Union[str, XmlNode]) -> Logging:
        """
        Parses a `<logging>` XML element from a document string or a parsed node.

        Raises `ValueError` for malformed XML, an unexpected root element or invalid values. Unknown attributes are kept as extra attributes; text segments and child elements (declared or not) are preserved in document order.
        """
        node = parse_xml(xml, "logging")
        content = xml_content(node, {})
        model = build_xml_model(
            cls,
            dict(
                json_format_enabled=xml_attribute(node, "jsonFormatEnabled"),
                audit_logging_enabled=xml_attribute(node, "auditLoggingEnabled"),
                pretty_logging_enabled=xml_attribute(node, "prettyLoggingEnabled"),
                line_separator_included=xml_attribute(node, "lineSeparatorIncluded"),
                double_spaced=xml_attribute(node, "doubleSpaced"),
                http_access_enabled=xml_attribute(node, "httpAccessEnabled"),
            ),
            node,
            {
                "jsonFormatEnabled",
                "auditLoggingEnabled",
                "prettyLoggingEnabled",
                "lineSeparatorIncluded",
                "doubleSpaced",
                "httpAccessEnabled",
            },
        )
        model._content[:] = content
        return model

    def add_child(self, child: XmlElement) -> Logging:
        """
        Appends an arbitrary child element (one the schema does not define) after the content added so far and returns this element.
        """
        self._content.append(child)
        return self

    def add_text(self, text: str) -> Logging:
        """
        Appends a text segment after the children added so far and returns this element, so text and child elements can be interleaved.
        """
        self._content.append(text)
        return self

    def comment(self, text: str) -> Logging:
        """
        Appends an XML comment (`<!--text-->`) inside this element, after the content added so far, and returns this element.
        """
        self._content.append(XmlComment(text))
        return self

    def comment_before(self, text: str) -> Logging:
        """
        Adds an XML comment rendered immediately before this element (as a sibling in its parent, or before the root element) and returns this element.
        """
        self._comments_before.append(XmlComment(text))
        return self

    def comment_after(self, text: str) -> Logging:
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

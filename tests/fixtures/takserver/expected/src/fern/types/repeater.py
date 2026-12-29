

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
from .repeatable_type import RepeatableType


class Repeater(UniversalBaseModel):
    repeatable_type: typing_extensions.Annotated[
        typing.Optional[typing.List[RepeatableType]],
        FieldMetadata(alias="repeatableType"),
        pydantic.Field(alias="repeatableType"),
    ] = None
    enable: typing.Optional[bool] = None
    period_millis: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="periodMillis"), pydantic.Field(alias="periodMillis")
    ] = None
    stale_delay_millis: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="staleDelayMillis"), pydantic.Field(alias="staleDelayMillis")
    ] = None
    max_allowed_repeatables: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="maxAllowedRepeatables"),
        pydantic.Field(alias="maxAllowedRepeatables"),
    ] = None
    _content: typing.List[XmlContent] = pydantic.PrivateAttr(default_factory=list)
    _comments_before: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)
    _comments_after: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)

    def to_xml(self, *, xml_declaration: bool = True) -> str:
        """
        Serializes this object as a `<repeater>` XML element, prefixed with the XML declaration unless `xml_declaration` is False.
        """
        return serialize_xml_element(
            name="repeater",
            namespace="http://bbn.com/marti/xml/config",
            attributes=[
                XmlAttribute(name="enable", value=self.enable),
                XmlAttribute(name="periodMillis", value=self.period_millis),
                XmlAttribute(name="staleDelayMillis", value=self.stale_delay_millis),
                XmlAttribute(name="maxAllowedRepeatables", value=self.max_allowed_repeatables),
                *extra_xml_attributes(self),
            ],
            children=[
                XmlChild(name="repeatableType", value=self.repeatable_type),
            ],
            content=order_xml_content(self._content),
            comments_before=self._comments_before,
            comments_after=self._comments_after,
            xml_declaration=xml_declaration,
        )

    def __str__(self) -> str:
        return self.to_xml()

    @classmethod
    def from_xml(cls, xml: typing.Union[str, XmlNode]) -> Repeater:
        """
        Parses a `<repeater>` XML element from a document string or a parsed node.

        Raises `ValueError` for malformed XML, an unexpected root element or invalid values. Unknown attributes are kept as extra attributes; text segments and child elements (declared or not) are preserved in document order.
        """
        node = parse_xml(xml, "repeater")
        content = xml_content(node, {}, skip={"repeatableType"})
        model = build_xml_model(
            cls,
            dict(
                repeatable_type=xml_children(node, {"repeatableType": str}, optional=True),
                enable=xml_attribute(node, "enable"),
                period_millis=xml_attribute(node, "periodMillis"),
                stale_delay_millis=xml_attribute(node, "staleDelayMillis"),
                max_allowed_repeatables=xml_attribute(node, "maxAllowedRepeatables"),
            ),
            node,
            {"enable", "periodMillis", "staleDelayMillis", "maxAllowedRepeatables"},
        )
        model._content[:] = content
        return model

    def add_child(self, child: XmlElement) -> Repeater:
        """
        Appends an arbitrary child element (one the schema does not define) after the content added so far and returns this element.
        """
        self._content.append(child)
        return self

    def add_text(self, text: str) -> Repeater:
        """
        Appends a text segment after the children added so far and returns this element, so text and child elements can be interleaved.
        """
        self._content.append(text)
        return self

    def comment(self, text: str) -> Repeater:
        """
        Appends an XML comment (`<!--text-->`) inside this element, after the content added so far, and returns this element.
        """
        self._content.append(XmlComment(text))
        return self

    def comment_before(self, text: str) -> Repeater:
        """
        Adds an XML comment rendered immediately before this element (as a sibling in its parent, or before the root element) and returns this element.
        """
        self._comments_before.append(XmlComment(text))
        return self

    def comment_after(self, text: str) -> Repeater:
        """
        Adds an XML comment rendered immediately after this element (as a sibling in its parent, or after the root element) and returns this element.
        """
        self._comments_after.append(XmlComment(text))
        return self

    def append(self, child: RepeatableType) -> Repeater:
        """
        Appends a child element and returns this element for chaining.
        """
        append_xml_child(self, "repeatable_type", child)
        return self

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            copy_on_model_validation = "none"
            extra = pydantic.Extra.allow

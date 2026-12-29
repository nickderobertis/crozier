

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


class Dissemination(UniversalBaseModel):
    smart_retry: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="smartRetry"), pydantic.Field(alias="smartRetry")
    ] = None
    bounded_subscription_write: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="boundedSubscriptionWrite"),
        pydantic.Field(alias="boundedSubscriptionWrite"),
    ] = None
    enabled: typing.Optional[bool] = None
    _content: typing.List[XmlContent] = pydantic.PrivateAttr(default_factory=list)
    _comments_before: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)
    _comments_after: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)

    def to_xml(self, *, xml_declaration: bool = True) -> str:
        """
        Serializes this object as a `<dissemination>` XML element, prefixed with the XML declaration unless `xml_declaration` is False.
        """
        return serialize_xml_element(
            name="dissemination",
            namespace="http://bbn.com/marti/xml/config",
            attributes=[
                XmlAttribute(name="smartRetry", value=self.smart_retry),
                XmlAttribute(name="boundedSubscriptionWrite", value=self.bounded_subscription_write),
                XmlAttribute(name="enabled", value=self.enabled),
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
    def from_xml(cls, xml: typing.Union[str, XmlNode]) -> Dissemination:
        """
        Parses a `<dissemination>` XML element from a document string or a parsed node.

        Raises `ValueError` for malformed XML, an unexpected root element or invalid values. Unknown attributes are kept as extra attributes; text segments and child elements (declared or not) are preserved in document order.
        """
        node = parse_xml(xml, "dissemination")
        content = xml_content(node, {})
        model = build_xml_model(
            cls,
            dict(
                smart_retry=xml_attribute(node, "smartRetry"),
                bounded_subscription_write=xml_attribute(node, "boundedSubscriptionWrite"),
                enabled=xml_attribute(node, "enabled"),
            ),
            node,
            {"smartRetry", "boundedSubscriptionWrite", "enabled"},
        )
        model._content[:] = content
        return model

    def add_child(self, child: XmlElement) -> Dissemination:
        """
        Appends an arbitrary child element (one the schema does not define) after the content added so far and returns this element.
        """
        self._content.append(child)
        return self

    def add_text(self, text: str) -> Dissemination:
        """
        Appends a text segment after the children added so far and returns this element, so text and child elements can be interleaved.
        """
        self._content.append(text)
        return self

    def comment(self, text: str) -> Dissemination:
        """
        Appends an XML comment (`<!--text-->`) inside this element, after the content added so far, and returns this element.
        """
        self._content.append(XmlComment(text))
        return self

    def comment_before(self, text: str) -> Dissemination:
        """
        Adds an XML comment rendered immediately before this element (as a sibling in its parent, or before the root element) and returns this element.
        """
        self._comments_before.append(XmlComment(text))
        return self

    def comment_after(self, text: str) -> Dissemination:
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

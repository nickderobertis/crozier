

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


class Citrap(UniversalBaseModel):
    enable_notifications: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="enableNotifications"), pydantic.Field(alias="enableNotifications")
    ] = None
    notification_cot: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="notificationCot"), pydantic.Field(alias="notificationCot")
    ] = None
    nonsubscriber_cot_filter: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="nonsubscriberCotFilter"),
        pydantic.Field(alias="nonsubscriberCotFilter"),
    ] = None
    search_radius: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="searchRadius"), pydantic.Field(alias="searchRadius")
    ] = None
    search_secago: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="searchSecago"), pydantic.Field(alias="searchSecago")
    ] = None
    _content: typing.List[XmlContent] = pydantic.PrivateAttr(default_factory=list)
    _comments_before: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)
    _comments_after: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)

    def to_xml(self, *, xml_declaration: bool = True) -> str:
        """
        Serializes this object as a `<citrap>` XML element, prefixed with the XML declaration unless `xml_declaration` is False.
        """
        return serialize_xml_element(
            name="citrap",
            namespace="http://bbn.com/marti/xml/config",
            attributes=[
                XmlAttribute(name="enableNotifications", value=self.enable_notifications),
                XmlAttribute(name="notificationCot", value=self.notification_cot),
                XmlAttribute(name="nonsubscriberCotFilter", value=self.nonsubscriber_cot_filter),
                XmlAttribute(name="searchRadius", value=self.search_radius),
                XmlAttribute(name="searchSecago", value=self.search_secago),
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
    def from_xml(cls, xml: typing.Union[str, XmlNode]) -> Citrap:
        """
        Parses a `<citrap>` XML element from a document string or a parsed node.

        Raises `ValueError` for malformed XML, an unexpected root element or invalid values. Unknown attributes are kept as extra attributes; text segments and child elements (declared or not) are preserved in document order.
        """
        node = parse_xml(xml, "citrap")
        content = xml_content(node, {})
        model = build_xml_model(
            cls,
            dict(
                enable_notifications=xml_attribute(node, "enableNotifications"),
                notification_cot=xml_attribute(node, "notificationCot"),
                nonsubscriber_cot_filter=xml_attribute(node, "nonsubscriberCotFilter"),
                search_radius=xml_attribute(node, "searchRadius"),
                search_secago=xml_attribute(node, "searchSecago"),
            ),
            node,
            {"enableNotifications", "notificationCot", "nonsubscriberCotFilter", "searchRadius", "searchSecago"},
        )
        model._content[:] = content
        return model

    def add_child(self, child: XmlElement) -> Citrap:
        """
        Appends an arbitrary child element (one the schema does not define) after the content added so far and returns this element.
        """
        self._content.append(child)
        return self

    def add_text(self, text: str) -> Citrap:
        """
        Appends a text segment after the children added so far and returns this element, so text and child elements can be interleaved.
        """
        self._content.append(text)
        return self

    def comment(self, text: str) -> Citrap:
        """
        Appends an XML comment (`<!--text-->`) inside this element, after the content added so far, and returns this element.
        """
        self._content.append(XmlComment(text))
        return self

    def comment_before(self, text: str) -> Citrap:
        """
        Adds an XML comment rendered immediately before this element (as a sibling in its parent, or before the root element) and returns this element.
        """
        self._comments_before.append(XmlComment(text))
        return self

    def comment_after(self, text: str) -> Citrap:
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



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
    check_xml_extra_attributes,
    extra_xml_attributes,
    order_xml_content,
    parse_xml,
    serialize_xml_element,
    xml_attribute,
    xml_children,
    xml_content,
    xml_content_item,
)
from .location import Location


class UidDetails(UniversalBaseModel):
    type: typing.Optional[str] = None
    callsign: typing.Optional[str] = None
    title: typing.Optional[str] = None
    iconset_path: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="iconsetPath"), pydantic.Field(alias="iconsetPath")
    ] = None
    color: typing.Optional[str] = None
    attachments: typing.Optional[typing.List[str]] = None
    name: typing.Optional[str] = None
    category: typing.Optional[str] = None
    location: typing.Optional[Location] = None
    _content: typing.List[XmlContent] = pydantic.PrivateAttr(default_factory=list)
    _comments_before: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)
    _comments_after: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)

    def to_xml(self, *, xml_declaration: bool = True) -> str:
        """
        Serializes this object as a `<Details>` XML element, prefixed with the XML declaration unless `xml_declaration` is False.
        """
        return serialize_xml_element(
            name="Details",
            attributes=[
                XmlAttribute(name="type", value=self.type),
                XmlAttribute(name="callsign", value=self.callsign),
                XmlAttribute(name="title", value=self.title),
                XmlAttribute(name="iconsetPath", value=self.iconset_path),
                XmlAttribute(name="color", value=self.color),
                XmlAttribute(name="name", value=self.name),
                XmlAttribute(name="category", value=self.category),
                *extra_xml_attributes(self),
            ],
            children=[
                XmlChild(name="attachment", value=self.attachments),
            ],
            content=order_xml_content(self._content, self.location),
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
        callsign: typing.Optional[str] = None,
        title: typing.Optional[str] = None,
        iconset_path: typing.Optional[str] = None,
        color: typing.Optional[str] = None,
        attachments: typing.Optional[typing.List[str]] = None,
        name: typing.Optional[str] = None,
        category: typing.Optional[str] = None,
        location: typing.Optional[Location] = None,
        **extra_attributes: str,
    ) -> None:
        """
        Parameters
        ----------
        type : typing.Optional[str]

        callsign : typing.Optional[str]

        title : typing.Optional[str]

        iconset_path : typing.Optional[str]

        color : typing.Optional[str]

        attachments : typing.Optional[typing.List[str]]

        name : typing.Optional[str]

        category : typing.Optional[str]

        location : typing.Optional[Location]

        **extra_attributes : str
            Additional XML attributes not declared in the API definition.
        """
        super().__init__(
            **check_xml_extra_attributes(
                type(self),
                {"iconsetPath": "iconset_path"},
                dict(
                    type=type,
                    callsign=callsign,
                    title=title,
                    iconset_path=iconset_path,
                    color=color,
                    attachments=attachments,
                    name=name,
                    category=category,
                    location=location,
                ),
                extra_attributes,
            )
        )
        self._content.extend(order_xml_content([], self.location))

    @classmethod
    def from_xml(cls, xml: typing.Union[str, XmlNode]) -> UidDetails:
        """
        Parses a `<Details>` XML element from a document string or a parsed node.

        Raises `ValueError` for malformed XML, an unexpected root element or invalid values. Unknown attributes are kept as extra attributes; text segments and child elements (declared or not) are preserved in document order.
        """
        node = parse_xml(xml, "Details")
        content = xml_content(node, {"Location": Location}, skip={"attachment"})
        model = build_xml_model(
            cls,
            dict(
                type=xml_attribute(node, "type"),
                callsign=xml_attribute(node, "callsign"),
                title=xml_attribute(node, "title"),
                iconset_path=xml_attribute(node, "iconsetPath"),
                color=xml_attribute(node, "color"),
                attachments=xml_children(node, {"attachment": str}, optional=True),
                name=xml_attribute(node, "name"),
                category=xml_attribute(node, "category"),
                location=xml_content_item(content, (Location,)),
            ),
            node,
            {"type", "callsign", "title", "iconsetPath", "color", "name", "category"},
        )
        model._content[:] = content
        return model

    def add_child(self, child: XmlElement) -> UidDetails:
        """
        Appends an arbitrary child element (one the schema does not define) after the content added so far and returns this element.
        """
        self._content.append(child)
        return self

    def add_text(self, text: str) -> UidDetails:
        """
        Appends a text segment after the children added so far and returns this element, so text and child elements can be interleaved.
        """
        self._content.append(text)
        return self

    def comment(self, text: str) -> UidDetails:
        """
        Appends an XML comment (`<!--text-->`) inside this element, after the content added so far, and returns this element.
        """
        self._content.append(XmlComment(text))
        return self

    def comment_before(self, text: str) -> UidDetails:
        """
        Adds an XML comment rendered immediately before this element (as a sibling in its parent, or before the root element) and returns this element.
        """
        self._comments_before.append(XmlComment(text))
        return self

    def comment_after(self, text: str) -> UidDetails:
        """
        Adds an XML comment rendered immediately after this element (as a sibling in its parent, or after the root element) and returns this element.
        """
        self._comments_after.append(XmlComment(text))
        return self

    def append(self, child: str) -> UidDetails:
        """
        Appends a child element and returns this element for chaining.
        """
        append_xml_child(self, "attachments", child)
        return self

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            copy_on_model_validation = "none"
            extra = pydantic.Extra.allow

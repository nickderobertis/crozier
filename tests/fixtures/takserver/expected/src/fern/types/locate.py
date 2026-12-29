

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


class Locate(UniversalBaseModel):
    enabled: typing.Optional[bool] = None
    require_login: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="requireLogin"), pydantic.Field(alias="requireLogin")
    ] = None
    cot_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="cotType"), pydantic.Field(alias="cotType")
    ] = None
    group: typing.Optional[str] = None
    broadcast: typing.Optional[bool] = None
    add_to_mission: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="addToMission"), pydantic.Field(alias="addToMission")
    ] = None
    mission: typing.Optional[str] = None
    _content: typing.List[XmlContent] = pydantic.PrivateAttr(default_factory=list)
    _comments_before: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)
    _comments_after: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)

    def to_xml(self, *, xml_declaration: bool = True) -> str:
        """
        Serializes this object as a `<locate>` XML element, prefixed with the XML declaration unless `xml_declaration` is False.
        """
        return serialize_xml_element(
            name="locate",
            namespace="http://bbn.com/marti/xml/config",
            attributes=[
                XmlAttribute(name="enabled", value=self.enabled),
                XmlAttribute(name="requireLogin", value=self.require_login),
                XmlAttribute(name="cot-type", value=self.cot_type),
                XmlAttribute(name="group", value=self.group),
                XmlAttribute(name="broadcast", value=self.broadcast),
                XmlAttribute(name="addToMission", value=self.add_to_mission),
                XmlAttribute(name="mission", value=self.mission),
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
    def from_xml(cls, xml: typing.Union[str, XmlNode]) -> Locate:
        """
        Parses a `<locate>` XML element from a document string or a parsed node.

        Raises `ValueError` for malformed XML, an unexpected root element or invalid values. Unknown attributes are kept as extra attributes; text segments and child elements (declared or not) are preserved in document order.
        """
        node = parse_xml(xml, "locate")
        content = xml_content(node, {})
        model = build_xml_model(
            cls,
            dict(
                enabled=xml_attribute(node, "enabled"),
                require_login=xml_attribute(node, "requireLogin"),
                cot_type=xml_attribute(node, "cot-type"),
                group=xml_attribute(node, "group"),
                broadcast=xml_attribute(node, "broadcast"),
                add_to_mission=xml_attribute(node, "addToMission"),
                mission=xml_attribute(node, "mission"),
            ),
            node,
            {"enabled", "requireLogin", "cot-type", "group", "broadcast", "addToMission", "mission"},
        )
        model._content[:] = content
        return model

    def add_child(self, child: XmlElement) -> Locate:
        """
        Appends an arbitrary child element (one the schema does not define) after the content added so far and returns this element.
        """
        self._content.append(child)
        return self

    def add_text(self, text: str) -> Locate:
        """
        Appends a text segment after the children added so far and returns this element, so text and child elements can be interleaved.
        """
        self._content.append(text)
        return self

    def comment(self, text: str) -> Locate:
        """
        Appends an XML comment (`<!--text-->`) inside this element, after the content added so far, and returns this element.
        """
        self._content.append(XmlComment(text))
        return self

    def comment_before(self, text: str) -> Locate:
        """
        Adds an XML comment rendered immediately before this element (as a sibling in its parent, or before the root element) and returns this element.
        """
        self._comments_before.append(XmlComment(text))
        return self

    def comment_after(self, text: str) -> Locate:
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

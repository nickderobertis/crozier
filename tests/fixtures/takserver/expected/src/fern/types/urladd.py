

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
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


class Urladd(UniversalBaseModel):
    thumburl: typing.Optional[bool] = None
    fullurl: typing.Optional[bool] = None
    script: typing.Optional[str] = None
    vidscript: typing.Optional[str] = None
    host: typing.Optional[str] = None
    overwriteurl: typing.Optional[bool] = None
    _content: typing.List[XmlContent] = pydantic.PrivateAttr(default_factory=list)
    _comments_before: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)
    _comments_after: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)

    def to_xml(self, *, xml_declaration: bool = True) -> str:
        """
        Serializes this object as a `<urladd>` XML element, prefixed with the XML declaration unless `xml_declaration` is False.
        """
        return serialize_xml_element(
            name="urladd",
            namespace="http://bbn.com/marti/xml/config",
            attributes=[
                XmlAttribute(name="thumburl", value=self.thumburl),
                XmlAttribute(name="fullurl", value=self.fullurl),
                XmlAttribute(name="script", value=self.script),
                XmlAttribute(name="vidscript", value=self.vidscript),
                XmlAttribute(name="host", value=self.host),
                XmlAttribute(name="overwriteurl", value=self.overwriteurl),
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
    def from_xml(cls, xml: typing.Union[str, XmlNode]) -> Urladd:
        """
        Parses a `<urladd>` XML element from a document string or a parsed node.

        Raises `ValueError` for malformed XML, an unexpected root element or invalid values. Unknown attributes are kept as extra attributes; text segments and child elements (declared or not) are preserved in document order.
        """
        node = parse_xml(xml, "urladd")
        content = xml_content(node, {})
        model = build_xml_model(
            cls,
            dict(
                thumburl=xml_attribute(node, "thumburl"),
                fullurl=xml_attribute(node, "fullurl"),
                script=xml_attribute(node, "script"),
                vidscript=xml_attribute(node, "vidscript"),
                host=xml_attribute(node, "host"),
                overwriteurl=xml_attribute(node, "overwriteurl"),
            ),
            node,
            {"thumburl", "fullurl", "script", "vidscript", "host", "overwriteurl"},
        )
        model._content[:] = content
        return model

    def add_child(self, child: XmlElement) -> Urladd:
        """
        Appends an arbitrary child element (one the schema does not define) after the content added so far and returns this element.
        """
        self._content.append(child)
        return self

    def add_text(self, text: str) -> Urladd:
        """
        Appends a text segment after the children added so far and returns this element, so text and child elements can be interleaved.
        """
        self._content.append(text)
        return self

    def comment(self, text: str) -> Urladd:
        """
        Appends an XML comment (`<!--text-->`) inside this element, after the content added so far, and returns this element.
        """
        self._content.append(XmlComment(text))
        return self

    def comment_before(self, text: str) -> Urladd:
        """
        Adds an XML comment rendered immediately before this element (as a sibling in its parent, or before the root element) and returns this element.
        """
        self._comments_before.append(XmlComment(text))
        return self

    def comment_after(self, text: str) -> Urladd:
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

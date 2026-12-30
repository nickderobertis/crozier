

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


class Invite(UniversalBaseModel):
    """
    Invite to a group chat
    """

    jid: str = pydantic.Field()
    """
    Address of the group chat
    """

    reason: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional message by the inviter
    """

    password: typing.Optional[str] = pydantic.Field(default=None)
    """
    Password for the group chat, if required
    """

    thread: typing.Optional[str] = None
    continue_: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="continue"),
        pydantic.Field(alias="continue", description="Whether the group chat continues a one-to-one chat"),
    ] = None
    """
    Whether the group chat continues a one-to-one chat
    """

    _content: typing.List[XmlContent] = pydantic.PrivateAttr(default_factory=list)
    _comments_before: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)
    _comments_after: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)

    def to_xml(self, *, xml_declaration: bool = True) -> str:
        """
        Serializes this object as a `<x>` XML element, prefixed with the XML declaration unless `xml_declaration` is False.
        """
        return serialize_xml_element(
            name="x",
            namespace="jabber:x:conference",
            attributes=[
                XmlAttribute(name="jid", value=self.jid),
                XmlAttribute(name="reason", value=self.reason),
                XmlAttribute(name="password", value=self.password),
                XmlAttribute(name="thread", value=self.thread),
                XmlAttribute(name="continue", value=self.continue_),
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
    def from_xml(cls, xml: typing.Union[str, XmlNode]) -> Invite:
        """
        Parses a `<x>` XML element from a document string or a parsed node.

        Raises `ValueError` for malformed XML, an unexpected root element or invalid values. Unknown attributes are kept as extra attributes; text segments and child elements (declared or not) are preserved in document order.
        """
        node = parse_xml(xml, "x")
        content = xml_content(node, {})
        model = build_xml_model(
            cls,
            dict(
                jid=xml_attribute(node, "jid"),
                reason=xml_attribute(node, "reason"),
                password=xml_attribute(node, "password"),
                thread=xml_attribute(node, "thread"),
                continue_=xml_attribute(node, "continue"),
            ),
            node,
            {"jid", "reason", "password", "thread", "continue"},
        )
        model._content[:] = content
        return model

    def add_child(self, child: XmlElement) -> Invite:
        """
        Appends an arbitrary child element (one the schema does not define) after the content added so far and returns this element.
        """
        self._content.append(child)
        return self

    def add_text(self, text: str) -> Invite:
        """
        Appends a text segment after the children added so far and returns this element, so text and child elements can be interleaved.
        """
        self._content.append(text)
        return self

    def comment(self, text: str) -> Invite:
        """
        Appends an XML comment (`<!--text-->`) inside this element, after the content added so far, and returns this element.
        """
        self._content.append(XmlComment(text))
        return self

    def comment_before(self, text: str) -> Invite:
        """
        Adds an XML comment rendered immediately before this element (as a sibling in its parent, or before the root element) and returns this element.
        """
        self._comments_before.append(XmlComment(text))
        return self

    def comment_after(self, text: str) -> Invite:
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

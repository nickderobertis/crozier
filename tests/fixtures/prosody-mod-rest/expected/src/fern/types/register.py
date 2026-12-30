

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.xml_utilities import (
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
    xml_child,
    xml_content,
)


class Register(UniversalBaseModel):
    """
    Register with a service
    """

    nick: typing.Optional[str] = None
    misc: typing.Optional[str] = None
    password: str
    date: typing.Optional[str] = None
    address: typing.Optional[str] = None
    key: typing.Optional[str] = None
    text: typing.Optional[str] = None
    url: typing.Optional[str] = None
    zip: typing.Optional[str] = None
    phone: typing.Optional[str] = None
    last: typing.Optional[str] = None
    email: typing.Optional[str] = None
    remove: typing.Optional[bool] = None
    city: typing.Optional[str] = None
    registered: typing.Optional[bool] = None
    first: typing.Optional[str] = None
    state: typing.Optional[str] = None
    instructions: typing.Optional[str] = None
    username: str
    name: typing.Optional[str] = None
    _content: typing.List[XmlContent] = pydantic.PrivateAttr(default_factory=list)
    _comments_before: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)
    _comments_after: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)

    def to_xml(self, *, xml_declaration: bool = True) -> str:
        """
        Serializes this object as a `<query>` XML element, prefixed with the XML declaration unless `xml_declaration` is False.
        """
        return serialize_xml_element(
            name="query",
            namespace="jabber:iq:register",
            attributes=[
                *extra_xml_attributes(self),
            ],
            children=[
                XmlChild(name="nick", value=self.nick),
                XmlChild(name="misc", value=self.misc),
                XmlChild(name="password", value=self.password),
                XmlChild(name="date", value=self.date),
                XmlChild(name="address", value=self.address),
                XmlChild(name="key", value=self.key),
                XmlChild(name="text", value=self.text),
                XmlChild(name="url", value=self.url),
                XmlChild(name="zip", value=self.zip),
                XmlChild(name="phone", value=self.phone),
                XmlChild(name="last", value=self.last),
                XmlChild(name="email", value=self.email),
                XmlChild(name="remove", value=self.remove),
                XmlChild(name="city", value=self.city),
                XmlChild(name="registered", value=self.registered),
                XmlChild(name="first", value=self.first),
                XmlChild(name="state", value=self.state),
                XmlChild(name="instructions", value=self.instructions),
                XmlChild(name="username", value=self.username),
                XmlChild(name="name", value=self.name),
            ],
            content=order_xml_content(self._content),
            comments_before=self._comments_before,
            comments_after=self._comments_after,
            xml_declaration=xml_declaration,
        )

    def __str__(self) -> str:
        return self.to_xml()

    @classmethod
    def from_xml(cls, xml: typing.Union[str, XmlNode]) -> Register:
        """
        Parses a `<query>` XML element from a document string or a parsed node.

        Raises `ValueError` for malformed XML, an unexpected root element or invalid values. Unknown attributes are kept as extra attributes; text segments and child elements (declared or not) are preserved in document order.
        """
        node = parse_xml(xml, "query")
        content = xml_content(
            node,
            {},
            skip={
                "nick",
                "misc",
                "password",
                "date",
                "address",
                "key",
                "text",
                "url",
                "zip",
                "phone",
                "last",
                "email",
                "remove",
                "city",
                "registered",
                "first",
                "state",
                "instructions",
                "username",
                "name",
            },
        )
        model = build_xml_model(
            cls,
            dict(
                nick=xml_child(node, {"nick": str}),
                misc=xml_child(node, {"misc": str}),
                password=xml_child(node, {"password": str}),
                date=xml_child(node, {"date": str}),
                address=xml_child(node, {"address": str}),
                key=xml_child(node, {"key": str}),
                text=xml_child(node, {"text": str}),
                url=xml_child(node, {"url": str}),
                zip=xml_child(node, {"zip": str}),
                phone=xml_child(node, {"phone": str}),
                last=xml_child(node, {"last": str}),
                email=xml_child(node, {"email": str}),
                remove=xml_child(node, {"remove": str}),
                city=xml_child(node, {"city": str}),
                registered=xml_child(node, {"registered": str}),
                first=xml_child(node, {"first": str}),
                state=xml_child(node, {"state": str}),
                instructions=xml_child(node, {"instructions": str}),
                username=xml_child(node, {"username": str}),
                name=xml_child(node, {"name": str}),
            ),
            node,
            (),
        )
        model._content[:] = content
        return model

    def add_child(self, child: XmlElement) -> Register:
        """
        Appends an arbitrary child element (one the schema does not define) after the content added so far and returns this element.
        """
        self._content.append(child)
        return self

    def add_text(self, text: str) -> Register:
        """
        Appends a text segment after the children added so far and returns this element, so text and child elements can be interleaved.
        """
        self._content.append(text)
        return self

    def comment(self, text: str) -> Register:
        """
        Appends an XML comment (`<!--text-->`) inside this element, after the content added so far, and returns this element.
        """
        self._content.append(XmlComment(text))
        return self

    def comment_before(self, text: str) -> Register:
        """
        Adds an XML comment rendered immediately before this element (as a sibling in its parent, or before the root element) and returns this element.
        """
        self._comments_before.append(XmlComment(text))
        return self

    def comment_after(self, text: str) -> Register:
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

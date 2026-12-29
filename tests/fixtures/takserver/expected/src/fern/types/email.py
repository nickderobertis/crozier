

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
    build_xml_model,
    extra_xml_attributes,
    order_xml_content,
    parse_xml,
    serialize_xml_element,
    xml_attribute,
    xml_children,
    xml_content,
)
from .whitelist import Whitelist


class Email(UniversalBaseModel):
    whitelist: typing.Optional[typing.List[Whitelist]] = None
    log_alerts_extension: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="logAlertsExtension"),
        pydantic.Field(alias="logAlertsExtension"),
    ] = None
    host: typing.Optional[str] = None
    port: typing.Optional[int] = None
    username: typing.Optional[str] = None
    password: typing.Optional[str] = None
    from_: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="from"), pydantic.Field(alias="from")
    ] = None
    support_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="supportName"), pydantic.Field(alias="supportName")
    ] = None
    support_email: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="supportEmail"), pydantic.Field(alias="supportEmail")
    ] = None
    registration_port: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="registrationPort"), pydantic.Field(alias="registrationPort")
    ] = None
    log_alerts_enabled: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="logAlertsEnabled"), pydantic.Field(alias="logAlertsEnabled")
    ] = None
    log_alerts_to: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="logAlertsTo"), pydantic.Field(alias="logAlertsTo")
    ] = None
    log_alerts_subject: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="logAlertsSubject"), pydantic.Field(alias="logAlertsSubject")
    ] = None
    _content: typing.List[XmlContent] = pydantic.PrivateAttr(default_factory=list)
    _comments_before: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)
    _comments_after: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)

    def to_xml(self, *, xml_declaration: bool = True) -> str:
        """
        Serializes this object as a `<email>` XML element, prefixed with the XML declaration unless `xml_declaration` is False.
        """
        return serialize_xml_element(
            name="email",
            namespace="http://bbn.com/marti/xml/config",
            attributes=[
                XmlAttribute(name="host", value=self.host),
                XmlAttribute(name="port", value=self.port),
                XmlAttribute(name="username", value=self.username),
                XmlAttribute(name="password", value=self.password),
                XmlAttribute(name="from", value=self.from_),
                XmlAttribute(name="supportName", value=self.support_name),
                XmlAttribute(name="supportEmail", value=self.support_email),
                XmlAttribute(name="registrationPort", value=self.registration_port),
                XmlAttribute(name="logAlertsEnabled", value=self.log_alerts_enabled),
                XmlAttribute(name="logAlertsTo", value=self.log_alerts_to),
                XmlAttribute(name="logAlertsSubject", value=self.log_alerts_subject),
                *extra_xml_attributes(self),
            ],
            children=[
                XmlChild(name="whitelist", value=self.whitelist),
                XmlChild(name="logAlertsExtension", value=self.log_alerts_extension),
            ],
            content=order_xml_content(self._content),
            comments_before=self._comments_before,
            comments_after=self._comments_after,
            xml_declaration=xml_declaration,
        )

    def __str__(self) -> str:
        return self.to_xml()

    @classmethod
    def from_xml(cls, xml: typing.Union[str, XmlNode]) -> Email:
        """
        Parses a `<email>` XML element from a document string or a parsed node.

        Raises `ValueError` for malformed XML, an unexpected root element or invalid values. Unknown attributes are kept as extra attributes; text segments and child elements (declared or not) are preserved in document order.
        """
        node = parse_xml(xml, "email")
        content = xml_content(node, {}, skip={"whitelist", "logAlertsExtension"})
        model = build_xml_model(
            cls,
            dict(
                whitelist=xml_children(node, {"whitelist": str}, optional=True),
                log_alerts_extension=xml_children(node, {"logAlertsExtension": str}, optional=True),
                host=xml_attribute(node, "host"),
                port=xml_attribute(node, "port"),
                username=xml_attribute(node, "username"),
                password=xml_attribute(node, "password"),
                from_=xml_attribute(node, "from"),
                support_name=xml_attribute(node, "supportName"),
                support_email=xml_attribute(node, "supportEmail"),
                registration_port=xml_attribute(node, "registrationPort"),
                log_alerts_enabled=xml_attribute(node, "logAlertsEnabled"),
                log_alerts_to=xml_attribute(node, "logAlertsTo"),
                log_alerts_subject=xml_attribute(node, "logAlertsSubject"),
            ),
            node,
            {
                "host",
                "port",
                "username",
                "password",
                "from",
                "supportName",
                "supportEmail",
                "registrationPort",
                "logAlertsEnabled",
                "logAlertsTo",
                "logAlertsSubject",
            },
        )
        model._content[:] = content
        return model

    def add_child(self, child: XmlElement) -> Email:
        """
        Appends an arbitrary child element (one the schema does not define) after the content added so far and returns this element.
        """
        self._content.append(child)
        return self

    def add_text(self, text: str) -> Email:
        """
        Appends a text segment after the children added so far and returns this element, so text and child elements can be interleaved.
        """
        self._content.append(text)
        return self

    def comment(self, text: str) -> Email:
        """
        Appends an XML comment (`<!--text-->`) inside this element, after the content added so far, and returns this element.
        """
        self._content.append(XmlComment(text))
        return self

    def comment_before(self, text: str) -> Email:
        """
        Adds an XML comment rendered immediately before this element (as a sibling in its parent, or before the root element) and returns this element.
        """
        self._comments_before.append(XmlComment(text))
        return self

    def comment_after(self, text: str) -> Email:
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

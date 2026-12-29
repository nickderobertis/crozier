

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
from .auth_server import AuthServer
from .client import Client


class Oauth(UniversalBaseModel):
    client: typing.Optional[typing.List[Client]] = None
    auth_server: typing_extensions.Annotated[
        typing.Optional[typing.List[AuthServer]], FieldMetadata(alias="authServer"), pydantic.Field(alias="authServer")
    ] = None
    oauth_add_anonymous: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="oauthAddAnonymous"), pydantic.Field(alias="oauthAddAnonymous")
    ] = None
    oauth_use_group_cache: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="oauthUseGroupCache"), pydantic.Field(alias="oauthUseGroupCache")
    ] = None
    login_with_email: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="loginWithEmail"), pydantic.Field(alias="loginWithEmail")
    ] = None
    use_tak_server_login_page: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="useTakServerLoginPage"),
        pydantic.Field(alias="useTakServerLoginPage"),
    ] = None
    read_only_group: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="readOnlyGroup"), pydantic.Field(alias="readOnlyGroup")
    ] = None
    read_group_suffix: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="readGroupSuffix"), pydantic.Field(alias="readGroupSuffix")
    ] = None
    write_group_suffix: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="writeGroupSuffix"), pydantic.Field(alias="writeGroupSuffix")
    ] = None
    groups_claim: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="groupsClaim"), pydantic.Field(alias="groupsClaim")
    ] = None
    username_claim: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="usernameClaim"), pydantic.Field(alias="usernameClaim")
    ] = None
    scope_claim: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="scopeClaim"), pydantic.Field(alias="scopeClaim")
    ] = None
    webtak_scope: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="webtakScope"), pydantic.Field(alias="webtakScope")
    ] = None
    groupprefix: typing.Optional[str] = None
    allow_uri_query_parameter: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allowUriQueryParameter"),
        pydantic.Field(alias="allowUriQueryParameter"),
    ] = None
    _content: typing.List[XmlContent] = pydantic.PrivateAttr(default_factory=list)
    _comments_before: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)
    _comments_after: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)

    def to_xml(self, *, xml_declaration: bool = True) -> str:
        """
        Serializes this object as a `<oauth>` XML element, prefixed with the XML declaration unless `xml_declaration` is False.
        """
        return serialize_xml_element(
            name="oauth",
            namespace="http://bbn.com/marti/xml/config",
            attributes=[
                XmlAttribute(name="oauthAddAnonymous", value=self.oauth_add_anonymous),
                XmlAttribute(name="oauthUseGroupCache", value=self.oauth_use_group_cache),
                XmlAttribute(name="loginWithEmail", value=self.login_with_email),
                XmlAttribute(name="useTakServerLoginPage", value=self.use_tak_server_login_page),
                XmlAttribute(name="readOnlyGroup", value=self.read_only_group),
                XmlAttribute(name="readGroupSuffix", value=self.read_group_suffix),
                XmlAttribute(name="writeGroupSuffix", value=self.write_group_suffix),
                XmlAttribute(name="groupsClaim", value=self.groups_claim),
                XmlAttribute(name="usernameClaim", value=self.username_claim),
                XmlAttribute(name="scopeClaim", value=self.scope_claim),
                XmlAttribute(name="webtakScope", value=self.webtak_scope),
                XmlAttribute(name="groupprefix", value=self.groupprefix),
                XmlAttribute(name="allowUriQueryParameter", value=self.allow_uri_query_parameter),
                *extra_xml_attributes(self),
            ],
            children=[
                XmlChild(name="client", value=self.client),
                XmlChild(name="authServer", value=self.auth_server),
            ],
            content=order_xml_content(self._content),
            comments_before=self._comments_before,
            comments_after=self._comments_after,
            xml_declaration=xml_declaration,
        )

    def __str__(self) -> str:
        return self.to_xml()

    @classmethod
    def from_xml(cls, xml: typing.Union[str, XmlNode]) -> Oauth:
        """
        Parses a `<oauth>` XML element from a document string or a parsed node.

        Raises `ValueError` for malformed XML, an unexpected root element or invalid values. Unknown attributes are kept as extra attributes; text segments and child elements (declared or not) are preserved in document order.
        """
        node = parse_xml(xml, "oauth")
        content = xml_content(node, {}, skip={"client", "authServer"})
        model = build_xml_model(
            cls,
            dict(
                client=xml_children(node, {"client": str}, optional=True),
                auth_server=xml_children(node, {"authServer": str}, optional=True),
                oauth_add_anonymous=xml_attribute(node, "oauthAddAnonymous"),
                oauth_use_group_cache=xml_attribute(node, "oauthUseGroupCache"),
                login_with_email=xml_attribute(node, "loginWithEmail"),
                use_tak_server_login_page=xml_attribute(node, "useTakServerLoginPage"),
                read_only_group=xml_attribute(node, "readOnlyGroup"),
                read_group_suffix=xml_attribute(node, "readGroupSuffix"),
                write_group_suffix=xml_attribute(node, "writeGroupSuffix"),
                groups_claim=xml_attribute(node, "groupsClaim"),
                username_claim=xml_attribute(node, "usernameClaim"),
                scope_claim=xml_attribute(node, "scopeClaim"),
                webtak_scope=xml_attribute(node, "webtakScope"),
                groupprefix=xml_attribute(node, "groupprefix"),
                allow_uri_query_parameter=xml_attribute(node, "allowUriQueryParameter"),
            ),
            node,
            {
                "oauthAddAnonymous",
                "oauthUseGroupCache",
                "loginWithEmail",
                "useTakServerLoginPage",
                "readOnlyGroup",
                "readGroupSuffix",
                "writeGroupSuffix",
                "groupsClaim",
                "usernameClaim",
                "scopeClaim",
                "webtakScope",
                "groupprefix",
                "allowUriQueryParameter",
            },
        )
        model._content[:] = content
        return model

    def add_child(self, child: XmlElement) -> Oauth:
        """
        Appends an arbitrary child element (one the schema does not define) after the content added so far and returns this element.
        """
        self._content.append(child)
        return self

    def add_text(self, text: str) -> Oauth:
        """
        Appends a text segment after the children added so far and returns this element, so text and child elements can be interleaved.
        """
        self._content.append(text)
        return self

    def comment(self, text: str) -> Oauth:
        """
        Appends an XML comment (`<!--text-->`) inside this element, after the content added so far, and returns this element.
        """
        self._content.append(XmlComment(text))
        return self

    def comment_before(self, text: str) -> Oauth:
        """
        Adds an XML comment rendered immediately before this element (as a sibling in its parent, or before the root element) and returns this element.
        """
        self._comments_before.append(XmlComment(text))
        return self

    def comment_after(self, text: str) -> Oauth:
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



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
    check_xml_extra_attributes,
    extra_xml_attributes,
    order_xml_content,
    parse_xml,
    serialize_xml_element,
    xml_attribute,
    xml_child,
    xml_content,
    xml_content_item,
)
from .file import File
from .ldap import Ldap
from .oauth import Oauth


class Auth(UniversalBaseModel):
    ldap: typing.Optional[Ldap] = None
    file: typing.Optional[File] = None
    oauth: typing.Optional[Oauth] = None
    x509groups: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="x509Groups"), pydantic.Field(alias="x509Groups")
    ] = None
    x509groups_default_rdn: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="x509GroupsDefaultRDN"), pydantic.Field(alias="x509GroupsDefaultRDN")
    ] = None
    x509add_anonymous: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="x509AddAnonymous"), pydantic.Field(alias="x509AddAnonymous")
    ] = None
    x509use_group_cache: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="x509UseGroupCache"), pydantic.Field(alias="x509UseGroupCache")
    ] = None
    x509use_group_cache_default_active: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="x509UseGroupCacheDefaultActive"),
        pydantic.Field(alias="x509UseGroupCacheDefaultActive"),
    ] = None
    x509use_group_cache_default_updates_active: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="x509UseGroupCacheDefaultUpdatesActive"),
        pydantic.Field(alias="x509UseGroupCacheDefaultUpdatesActive"),
    ] = None
    x509use_group_cache_requires_active_group: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="x509UseGroupCacheRequiresActiveGroup"),
        pydantic.Field(alias="x509UseGroupCacheRequiresActiveGroup"),
    ] = None
    x509use_group_cache_requires_ext_key_usage: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="x509UseGroupCacheRequiresExtKeyUsage"),
        pydantic.Field(alias="x509UseGroupCacheRequiresExtKeyUsage"),
    ] = None
    x509check_revocation: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="x509CheckRevocation"), pydantic.Field(alias="x509CheckRevocation")
    ] = None
    x509token_auth: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="x509TokenAuth"), pydantic.Field(alias="x509TokenAuth")
    ] = None
    default: typing.Optional[str] = None
    dnusername_extractor_regex: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="dnusernameExtractorRegex"),
        pydantic.Field(alias="dnusernameExtractorRegex"),
    ] = None
    _content: typing.List[XmlContent] = pydantic.PrivateAttr(default_factory=list)
    _comments_before: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)
    _comments_after: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)

    def to_xml(self, *, xml_declaration: bool = True) -> str:
        """
        Serializes this object as a `<auth>` XML element, prefixed with the XML declaration unless `xml_declaration` is False.
        """
        return serialize_xml_element(
            name="auth",
            namespace="http://bbn.com/marti/xml/config",
            attributes=[
                XmlAttribute(name="x509groups", value=self.x509groups),
                XmlAttribute(name="x509groupsDefaultRDN", value=self.x509groups_default_rdn),
                XmlAttribute(name="x509addAnonymous", value=self.x509add_anonymous),
                XmlAttribute(name="x509useGroupCache", value=self.x509use_group_cache),
                XmlAttribute(name="x509useGroupCacheDefaultActive", value=self.x509use_group_cache_default_active),
                XmlAttribute(
                    name="x509useGroupCacheDefaultUpdatesActive", value=self.x509use_group_cache_default_updates_active
                ),
                XmlAttribute(
                    name="x509useGroupCacheRequiresActiveGroup", value=self.x509use_group_cache_requires_active_group
                ),
                XmlAttribute(
                    name="x509useGroupCacheRequiresExtKeyUsage", value=self.x509use_group_cache_requires_ext_key_usage
                ),
                XmlAttribute(name="x509checkRevocation", value=self.x509check_revocation),
                XmlAttribute(name="x509tokenAuth", value=self.x509token_auth),
                *extra_xml_attributes(self),
            ],
            children=[
                XmlChild(name="ldap", value=self.ldap),
                XmlChild(name="file", value=self.file),
                XmlChild(name="default", value=self.default),
                XmlChild(name="dnusernameExtractorRegex", value=self.dnusername_extractor_regex),
            ],
            content=order_xml_content(self._content, self.oauth),
            comments_before=self._comments_before,
            comments_after=self._comments_after,
            xml_declaration=xml_declaration,
        )

    def __str__(self) -> str:
        return self.to_xml()

    def __init__(
        self,
        *,
        ldap: typing.Optional[Ldap] = None,
        file: typing.Optional[File] = None,
        oauth: typing.Optional[Oauth] = None,
        x509groups: typing.Optional[bool] = None,
        x509groups_default_rdn: typing.Optional[bool] = None,
        x509add_anonymous: typing.Optional[bool] = None,
        x509use_group_cache: typing.Optional[bool] = None,
        x509use_group_cache_default_active: typing.Optional[bool] = None,
        x509use_group_cache_default_updates_active: typing.Optional[bool] = None,
        x509use_group_cache_requires_active_group: typing.Optional[bool] = None,
        x509use_group_cache_requires_ext_key_usage: typing.Optional[bool] = None,
        x509check_revocation: typing.Optional[bool] = None,
        x509token_auth: typing.Optional[bool] = None,
        default: typing.Optional[str] = None,
        dnusername_extractor_regex: typing.Optional[str] = None,
        **extra_attributes: str,
    ) -> None:
        """
        Parameters
        ----------
        ldap : typing.Optional[Ldap]

        file : typing.Optional[File]

        oauth : typing.Optional[Oauth]

        x509groups : typing.Optional[bool]

        x509groups_default_rdn : typing.Optional[bool]

        x509add_anonymous : typing.Optional[bool]

        x509use_group_cache : typing.Optional[bool]

        x509use_group_cache_default_active : typing.Optional[bool]

        x509use_group_cache_default_updates_active : typing.Optional[bool]

        x509use_group_cache_requires_active_group : typing.Optional[bool]

        x509use_group_cache_requires_ext_key_usage : typing.Optional[bool]

        x509check_revocation : typing.Optional[bool]

        x509token_auth : typing.Optional[bool]

        default : typing.Optional[str]

        dnusername_extractor_regex : typing.Optional[str]

        **extra_attributes : str
            Additional XML attributes not declared in the API definition.
        """
        super().__init__(
            **check_xml_extra_attributes(
                type(self),
                {
                    "x509groupsDefaultRDN": "x509groups_default_rdn",
                    "x509addAnonymous": "x509add_anonymous",
                    "x509useGroupCache": "x509use_group_cache",
                    "x509useGroupCacheDefaultActive": "x509use_group_cache_default_active",
                    "x509useGroupCacheDefaultUpdatesActive": "x509use_group_cache_default_updates_active",
                    "x509useGroupCacheRequiresActiveGroup": "x509use_group_cache_requires_active_group",
                    "x509useGroupCacheRequiresExtKeyUsage": "x509use_group_cache_requires_ext_key_usage",
                    "x509checkRevocation": "x509check_revocation",
                    "x509tokenAuth": "x509token_auth",
                },
                dict(
                    ldap=ldap,
                    file=file,
                    oauth=oauth,
                    x509groups=x509groups,
                    x509groups_default_rdn=x509groups_default_rdn,
                    x509add_anonymous=x509add_anonymous,
                    x509use_group_cache=x509use_group_cache,
                    x509use_group_cache_default_active=x509use_group_cache_default_active,
                    x509use_group_cache_default_updates_active=x509use_group_cache_default_updates_active,
                    x509use_group_cache_requires_active_group=x509use_group_cache_requires_active_group,
                    x509use_group_cache_requires_ext_key_usage=x509use_group_cache_requires_ext_key_usage,
                    x509check_revocation=x509check_revocation,
                    x509token_auth=x509token_auth,
                    default=default,
                    dnusername_extractor_regex=dnusername_extractor_regex,
                ),
                extra_attributes,
            )
        )
        self._content.extend(order_xml_content([], self.oauth))

    @classmethod
    def from_xml(cls, xml: typing.Union[str, XmlNode]) -> Auth:
        """
        Parses a `<auth>` XML element from a document string or a parsed node.

        Raises `ValueError` for malformed XML, an unexpected root element or invalid values. Unknown attributes are kept as extra attributes; text segments and child elements (declared or not) are preserved in document order.
        """
        node = parse_xml(xml, "auth")
        content = xml_content(node, {"oauth": Oauth}, skip={"ldap", "file", "default", "dnusernameExtractorRegex"})
        model = build_xml_model(
            cls,
            dict(
                ldap=xml_child(node, {"ldap": str}),
                file=xml_child(node, {"file": str}),
                oauth=xml_content_item(content, (Oauth,)),
                x509groups=xml_attribute(node, "x509groups"),
                x509groups_default_rdn=xml_attribute(node, "x509groupsDefaultRDN"),
                x509add_anonymous=xml_attribute(node, "x509addAnonymous"),
                x509use_group_cache=xml_attribute(node, "x509useGroupCache"),
                x509use_group_cache_default_active=xml_attribute(node, "x509useGroupCacheDefaultActive"),
                x509use_group_cache_default_updates_active=xml_attribute(node, "x509useGroupCacheDefaultUpdatesActive"),
                x509use_group_cache_requires_active_group=xml_attribute(node, "x509useGroupCacheRequiresActiveGroup"),
                x509use_group_cache_requires_ext_key_usage=xml_attribute(node, "x509useGroupCacheRequiresExtKeyUsage"),
                x509check_revocation=xml_attribute(node, "x509checkRevocation"),
                x509token_auth=xml_attribute(node, "x509tokenAuth"),
                default=xml_child(node, {"default": str}),
                dnusername_extractor_regex=xml_child(node, {"dnusernameExtractorRegex": str}),
            ),
            node,
            {
                "x509groups",
                "x509groupsDefaultRDN",
                "x509addAnonymous",
                "x509useGroupCache",
                "x509useGroupCacheDefaultActive",
                "x509useGroupCacheDefaultUpdatesActive",
                "x509useGroupCacheRequiresActiveGroup",
                "x509useGroupCacheRequiresExtKeyUsage",
                "x509checkRevocation",
                "x509tokenAuth",
            },
        )
        model._content[:] = content
        return model

    def add_child(self, child: XmlElement) -> Auth:
        """
        Appends an arbitrary child element (one the schema does not define) after the content added so far and returns this element.
        """
        self._content.append(child)
        return self

    def add_text(self, text: str) -> Auth:
        """
        Appends a text segment after the children added so far and returns this element, so text and child elements can be interleaved.
        """
        self._content.append(text)
        return self

    def comment(self, text: str) -> Auth:
        """
        Appends an XML comment (`<!--text-->`) inside this element, after the content added so far, and returns this element.
        """
        self._content.append(XmlComment(text))
        return self

    def comment_before(self, text: str) -> Auth:
        """
        Adds an XML comment rendered immediately before this element (as a sibling in its parent, or before the root element) and returns this element.
        """
        self._comments_before.append(XmlComment(text))
        return self

    def comment_after(self, text: str) -> Auth:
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

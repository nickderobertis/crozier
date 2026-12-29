

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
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
from .async_ import Async
from .auth import Auth
from .buffer import Buffer
from .certificate_signing import CertificateSigning
from .citrap import Citrap
from .cluster import Cluster
from .dissemination import Dissemination
from .docs import Docs
from .email import Email
from .federation import Federation
from .ferry import Ferry
from .filter import Filter
from .geocache import Geocache
from .locate import Locate
from .logging import Logging
from .network import Network
from .plugins import Plugins
from .profile import Profile
from .repeater import Repeater
from .repository import Repository
from .security import Security
from .submission import Submission
from .subscription import Subscription
from .vbm import Vbm
from .xmpp import Xmpp


class Configuration(UniversalBaseModel):
    network: Network
    auth: Auth
    submission: Submission
    subscription: Subscription
    repository: Repository
    repeater: Repeater
    filter: Filter
    buffer: Buffer
    dissemination: Dissemination
    certificate_signing: typing_extensions.Annotated[
        typing.Optional[CertificateSigning],
        FieldMetadata(alias="certificateSigning"),
        pydantic.Field(alias="certificateSigning"),
    ] = None
    logging: typing.Optional[Logging] = None
    security: Security
    ferry: typing.Optional[Ferry] = None
    async_: typing_extensions.Annotated[
        typing.Optional[Async], FieldMetadata(alias="async"), pydantic.Field(alias="async")
    ] = None
    federation: typing.Optional[Federation] = None
    geocache: typing.Optional[Geocache] = None
    citrap: typing.Optional[Citrap] = None
    xmpp: typing.Optional[Xmpp] = None
    plugins: typing.Optional[Plugins] = None
    cluster: typing.Optional[Cluster] = None
    docs: typing.Optional[Docs] = None
    email: typing.Optional[Email] = None
    locate: typing.Optional[Locate] = None
    vbm: typing.Optional[Vbm] = None
    profile: typing.Optional[Profile] = None
    force_low_concurrency: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="forceLowConcurrency"), pydantic.Field(alias="forceLowConcurrency")
    ] = None
    _content: typing.List[XmlContent] = pydantic.PrivateAttr(default_factory=list)
    _comments_before: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)
    _comments_after: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)

    def to_xml(self, *, xml_declaration: bool = True) -> str:
        """
        Serializes this object as a `<Configuration>` XML element, prefixed with the XML declaration unless `xml_declaration` is False.
        """
        return serialize_xml_element(
            name="Configuration",
            namespace="http://bbn.com/marti/xml/config",
            attributes=[
                XmlAttribute(name="forceLowConcurrency", value=self.force_low_concurrency),
                *extra_xml_attributes(self),
            ],
            children=[
                XmlChild(name="profile", value=self.profile),
            ],
            content=order_xml_content(
                self._content,
                self.network,
                self.auth,
                self.submission,
                self.subscription,
                self.repository,
                self.repeater,
                self.filter,
                self.buffer,
                self.dissemination,
                self.certificate_signing,
                self.logging,
                self.security,
                self.ferry,
                self.async_,
                self.federation,
                self.geocache,
                self.citrap,
                self.xmpp,
                self.plugins,
                self.cluster,
                self.docs,
                self.email,
                self.locate,
                self.vbm,
            ),
            comments_before=self._comments_before,
            comments_after=self._comments_after,
            xml_declaration=xml_declaration,
        )

    def __str__(self) -> str:
        return self.to_xml()

    def __init__(
        self,
        *,
        network: Network,
        auth: Auth,
        submission: Submission,
        subscription: Subscription,
        repository: Repository,
        repeater: Repeater,
        filter: Filter,
        buffer: Buffer,
        dissemination: Dissemination,
        certificate_signing: typing.Optional[CertificateSigning] = None,
        logging: typing.Optional[Logging] = None,
        security: Security,
        ferry: typing.Optional[Ferry] = None,
        async_: typing.Optional[Async] = None,
        federation: typing.Optional[Federation] = None,
        geocache: typing.Optional[Geocache] = None,
        citrap: typing.Optional[Citrap] = None,
        xmpp: typing.Optional[Xmpp] = None,
        plugins: typing.Optional[Plugins] = None,
        cluster: typing.Optional[Cluster] = None,
        docs: typing.Optional[Docs] = None,
        email: typing.Optional[Email] = None,
        locate: typing.Optional[Locate] = None,
        vbm: typing.Optional[Vbm] = None,
        profile: typing.Optional[Profile] = None,
        force_low_concurrency: typing.Optional[bool] = None,
        **extra_attributes: str,
    ) -> None:
        """
        Parameters
        ----------
        network : Network

        auth : Auth

        submission : Submission

        subscription : Subscription

        repository : Repository

        repeater : Repeater

        filter : Filter

        buffer : Buffer

        dissemination : Dissemination

        certificate_signing : typing.Optional[CertificateSigning]

        logging : typing.Optional[Logging]

        security : Security

        ferry : typing.Optional[Ferry]

        async_ : typing.Optional[Async]

        federation : typing.Optional[Federation]

        geocache : typing.Optional[Geocache]

        citrap : typing.Optional[Citrap]

        xmpp : typing.Optional[Xmpp]

        plugins : typing.Optional[Plugins]

        cluster : typing.Optional[Cluster]

        docs : typing.Optional[Docs]

        email : typing.Optional[Email]

        locate : typing.Optional[Locate]

        vbm : typing.Optional[Vbm]

        profile : typing.Optional[Profile]

        force_low_concurrency : typing.Optional[bool]

        **extra_attributes : str
            Additional XML attributes not declared in the API definition.
        """
        super().__init__(
            **check_xml_extra_attributes(
                type(self),
                {"forceLowConcurrency": "force_low_concurrency"},
                dict(
                    network=network,
                    auth=auth,
                    submission=submission,
                    subscription=subscription,
                    repository=repository,
                    repeater=repeater,
                    filter=filter,
                    buffer=buffer,
                    dissemination=dissemination,
                    certificate_signing=certificate_signing,
                    logging=logging,
                    security=security,
                    ferry=ferry,
                    async_=async_,
                    federation=federation,
                    geocache=geocache,
                    citrap=citrap,
                    xmpp=xmpp,
                    plugins=plugins,
                    cluster=cluster,
                    docs=docs,
                    email=email,
                    locate=locate,
                    vbm=vbm,
                    profile=profile,
                    force_low_concurrency=force_low_concurrency,
                ),
                extra_attributes,
            )
        )
        self._content.extend(
            order_xml_content(
                [],
                self.network,
                self.auth,
                self.submission,
                self.subscription,
                self.repository,
                self.repeater,
                self.filter,
                self.buffer,
                self.dissemination,
                self.certificate_signing,
                self.logging,
                self.security,
                self.ferry,
                self.async_,
                self.federation,
                self.geocache,
                self.citrap,
                self.xmpp,
                self.plugins,
                self.cluster,
                self.docs,
                self.email,
                self.locate,
                self.vbm,
            )
        )

    @classmethod
    def from_xml(cls, xml: typing.Union[str, XmlNode]) -> Configuration:
        """
        Parses a `<Configuration>` XML element from a document string or a parsed node.

        Raises `ValueError` for malformed XML, an unexpected root element or invalid values. Unknown attributes are kept as extra attributes; text segments and child elements (declared or not) are preserved in document order.
        """
        node = parse_xml(xml, "Configuration")
        content = xml_content(
            node,
            {
                "network": Network,
                "auth": Auth,
                "submission": Submission,
                "subscription": Subscription,
                "repository": Repository,
                "repeater": Repeater,
                "filter": Filter,
                "buffer": Buffer,
                "dissemination": Dissemination,
                "certificateSigning": CertificateSigning,
                "logging": Logging,
                "security": Security,
                "ferry": Ferry,
                "async": Async,
                "federation": Federation,
                "geocache": Geocache,
                "citrap": Citrap,
                "xmpp": Xmpp,
                "plugins": Plugins,
                "cluster": Cluster,
                "docs": Docs,
                "email": Email,
                "locate": Locate,
                "vbm": Vbm,
            },
            skip={"profile"},
        )
        model = build_xml_model(
            cls,
            dict(
                network=xml_content_item(content, (Network,)),
                auth=xml_content_item(content, (Auth,)),
                submission=xml_content_item(content, (Submission,)),
                subscription=xml_content_item(content, (Subscription,)),
                repository=xml_content_item(content, (Repository,)),
                repeater=xml_content_item(content, (Repeater,)),
                filter=xml_content_item(content, (Filter,)),
                buffer=xml_content_item(content, (Buffer,)),
                dissemination=xml_content_item(content, (Dissemination,)),
                certificate_signing=xml_content_item(content, (CertificateSigning,)),
                logging=xml_content_item(content, (Logging,)),
                security=xml_content_item(content, (Security,)),
                ferry=xml_content_item(content, (Ferry,)),
                async_=xml_content_item(content, (Async,)),
                federation=xml_content_item(content, (Federation,)),
                geocache=xml_content_item(content, (Geocache,)),
                citrap=xml_content_item(content, (Citrap,)),
                xmpp=xml_content_item(content, (Xmpp,)),
                plugins=xml_content_item(content, (Plugins,)),
                cluster=xml_content_item(content, (Cluster,)),
                docs=xml_content_item(content, (Docs,)),
                email=xml_content_item(content, (Email,)),
                locate=xml_content_item(content, (Locate,)),
                vbm=xml_content_item(content, (Vbm,)),
                profile=xml_child(node, {"profile": str}),
                force_low_concurrency=xml_attribute(node, "forceLowConcurrency"),
            ),
            node,
            {"forceLowConcurrency"},
        )
        model._content[:] = content
        return model

    def add_child(self, child: XmlElement) -> Configuration:
        """
        Appends an arbitrary child element (one the schema does not define) after the content added so far and returns this element.
        """
        self._content.append(child)
        return self

    def add_text(self, text: str) -> Configuration:
        """
        Appends a text segment after the children added so far and returns this element, so text and child elements can be interleaved.
        """
        self._content.append(text)
        return self

    def comment(self, text: str) -> Configuration:
        """
        Appends an XML comment (`<!--text-->`) inside this element, after the content added so far, and returns this element.
        """
        self._content.append(XmlComment(text))
        return self

    def comment_before(self, text: str) -> Configuration:
        """
        Adds an XML comment rendered immediately before this element (as a sibling in its parent, or before the root element) and returns this element.
        """
        self._comments_before.append(XmlComment(text))
        return self

    def comment_after(self, text: str) -> Configuration:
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


update_forward_refs(Configuration)

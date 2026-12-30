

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
from .attach_to import AttachTo
from .body import Body
from .dataform import Dataform
from .delay import Delay
from .displayed import Displayed
from .encryption import Encryption
from .error import Error
from .fallback import Fallback
from .from_ import From
from .html import Html
from .id import Id
from .invite import Invite
from .lang import Lang
from .markable import Markable
from .message_kind import MessageKind
from .message_type import MessageType
from .nick import Nick
from .occupant_id import OccupantId
from .oob import Oob
from .reactions import Reactions
from .reference import Reference
from .replace import Replace
from .reply import Reply
from .stanza_ids import StanzaIds
from .state import State
from .subject import Subject
from .thread import Thread
from .to import To


class Message(UniversalBaseModel):
    kind: typing.Optional[MessageKind] = pydantic.Field(default=None)
    """
    Which kind of stanza
    """

    type: typing.Optional[MessageType] = None
    to: typing.Optional[To] = None
    from_: typing_extensions.Annotated[
        typing.Optional[From], FieldMetadata(alias="from"), pydantic.Field(alias="from")
    ] = None
    id: typing.Optional[Id] = None
    lang: typing.Optional[Lang] = None
    body: typing.Optional[Body] = None
    subject: typing.Optional[Subject] = None
    thread: typing.Optional[Thread] = None
    invite: typing.Optional[Invite] = None
    state: typing.Optional[State] = None
    nick: typing.Optional[Nick] = None
    delay: typing.Optional[Delay] = None
    replace: typing.Optional[Replace] = None
    html: typing.Optional[Html] = None
    oob: typing.Optional[Oob] = None
    reactions: typing.Optional[Reactions] = None
    occupant_id: typing.Optional[OccupantId] = None
    attach_to: typing.Optional[AttachTo] = None
    fallback: typing.Optional[Fallback] = None
    stanza_ids: typing.Optional[StanzaIds] = None
    reference: typing.Optional[Reference] = None
    reply: typing.Optional[Reply] = None
    markable: typing.Optional[Markable] = None
    displayed: typing.Optional[Displayed] = None
    encryption: typing.Optional[Encryption] = None
    archive: typing.Optional["ArchiveResult"] = None
    dataform: typing.Optional[Dataform] = None
    forwarded: typing.Optional["Forwarded"] = None
    error: typing.Optional[Error] = None
    _content: typing.List[XmlContent] = pydantic.PrivateAttr(default_factory=list)
    _comments_before: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)
    _comments_after: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)

    def to_xml(self, *, xml_declaration: bool = True) -> str:
        """
        Serializes this object as a `<message>` XML element, prefixed with the XML declaration unless `xml_declaration` is False.
        """
        return serialize_xml_element(
            name="message",
            attributes=[
                XmlAttribute(name="type", value=self.type),
                XmlAttribute(name="to", value=self.to),
                XmlAttribute(name="from", value=self.from_),
                XmlAttribute(name="id", value=self.id),
                XmlAttribute(name="lang", value=self.lang),
                *extra_xml_attributes(self),
            ],
            children=[
                XmlChild(name="kind", value=self.kind),
                XmlChild(name="body", value=self.body),
                XmlChild(name="subject", value=self.subject),
                XmlChild(name="thread", value=self.thread),
                XmlChild(name="state", value=self.state),
                XmlChild(name="nick", value=self.nick),
                XmlChild(name="delay", value=self.delay),
                XmlChild(name="replace", value=self.replace),
                XmlChild(name="html", value=self.html),
                XmlChild(name="occupant-id", value=self.occupant_id),
                XmlChild(name="attach-to", value=self.attach_to),
                XmlChild(name="fallback", value=self.fallback),
                XmlChild(name="stanza_ids", value=self.stanza_ids),
                XmlChild(name="markable", value=self.markable),
                XmlChild(name="displayed", value=self.displayed),
                XmlChild(name="encryption", value=self.encryption),
                XmlChild(name="dataform", value=self.dataform),
                XmlChild(name="error", value=self.error),
            ],
            content=order_xml_content(
                self._content,
                self.invite,
                self.oob,
                self.reactions,
                self.reference,
                self.reply,
                self.archive,
                self.forwarded,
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
        kind: typing.Optional[MessageKind] = None,
        type: typing.Optional[MessageType] = None,
        to: typing.Optional[To] = None,
        from_: typing.Optional[From] = None,
        id: typing.Optional[Id] = None,
        lang: typing.Optional[Lang] = None,
        body: typing.Optional[Body] = None,
        subject: typing.Optional[Subject] = None,
        thread: typing.Optional[Thread] = None,
        invite: typing.Optional[Invite] = None,
        state: typing.Optional[State] = None,
        nick: typing.Optional[Nick] = None,
        delay: typing.Optional[Delay] = None,
        replace: typing.Optional[Replace] = None,
        html: typing.Optional[Html] = None,
        oob: typing.Optional[Oob] = None,
        reactions: typing.Optional[Reactions] = None,
        occupant_id: typing.Optional[OccupantId] = None,
        attach_to: typing.Optional[AttachTo] = None,
        fallback: typing.Optional[Fallback] = None,
        stanza_ids: typing.Optional[StanzaIds] = None,
        reference: typing.Optional[Reference] = None,
        reply: typing.Optional[Reply] = None,
        markable: typing.Optional[Markable] = None,
        displayed: typing.Optional[Displayed] = None,
        encryption: typing.Optional[Encryption] = None,
        archive: typing.Optional["ArchiveResult"] = None,
        dataform: typing.Optional[Dataform] = None,
        forwarded: typing.Optional["Forwarded"] = None,
        error: typing.Optional[Error] = None,
        **extra_attributes: str,
    ) -> None:
        """
        Parameters
        ----------
        kind : typing.Optional[MessageKind]
            Which kind of stanza

        type : typing.Optional[MessageType]

        to : typing.Optional[To]

        from_ : typing.Optional[From]

        id : typing.Optional[Id]

        lang : typing.Optional[Lang]

        body : typing.Optional[Body]

        subject : typing.Optional[Subject]

        thread : typing.Optional[Thread]

        invite : typing.Optional[Invite]

        state : typing.Optional[State]

        nick : typing.Optional[Nick]

        delay : typing.Optional[Delay]

        replace : typing.Optional[Replace]

        html : typing.Optional[Html]

        oob : typing.Optional[Oob]

        reactions : typing.Optional[Reactions]

        occupant_id : typing.Optional[OccupantId]

        attach_to : typing.Optional[AttachTo]

        fallback : typing.Optional[Fallback]

        stanza_ids : typing.Optional[StanzaIds]

        reference : typing.Optional[Reference]

        reply : typing.Optional[Reply]

        markable : typing.Optional[Markable]

        displayed : typing.Optional[Displayed]

        encryption : typing.Optional[Encryption]

        archive : typing.Optional["ArchiveResult"]

        dataform : typing.Optional[Dataform]

        forwarded : typing.Optional["Forwarded"]

        error : typing.Optional[Error]

        **extra_attributes : str
            Additional XML attributes not declared in the API definition.
        """
        super().__init__(
            **check_xml_extra_attributes(
                type(self),
                {"from": "from_"},
                dict(
                    kind=kind,
                    type=type,
                    to=to,
                    from_=from_,
                    id=id,
                    lang=lang,
                    body=body,
                    subject=subject,
                    thread=thread,
                    invite=invite,
                    state=state,
                    nick=nick,
                    delay=delay,
                    replace=replace,
                    html=html,
                    oob=oob,
                    reactions=reactions,
                    occupant_id=occupant_id,
                    attach_to=attach_to,
                    fallback=fallback,
                    stanza_ids=stanza_ids,
                    reference=reference,
                    reply=reply,
                    markable=markable,
                    displayed=displayed,
                    encryption=encryption,
                    archive=archive,
                    dataform=dataform,
                    forwarded=forwarded,
                    error=error,
                ),
                extra_attributes,
            )
        )
        self._content.extend(
            order_xml_content(
                [], self.invite, self.oob, self.reactions, self.reference, self.reply, self.archive, self.forwarded
            )
        )

    @classmethod
    def from_xml(cls, xml: typing.Union[str, XmlNode]) -> Message:
        """
        Parses a `<message>` XML element from a document string or a parsed node.

        Raises `ValueError` for malformed XML, an unexpected root element or invalid values. Unknown attributes are kept as extra attributes; text segments and child elements (declared or not) are preserved in document order.
        """
        node = parse_xml(xml, "message")
        content = xml_content(
            node,
            {
                "x": Oob,
                "Reactions": Reactions,
                "Reference": Reference,
                "reply": Reply,
                "result": ArchiveResult,
                "forwarded": Forwarded,
            },
            skip={
                "kind",
                "body",
                "subject",
                "thread",
                "state",
                "nick",
                "delay",
                "replace",
                "html",
                "occupant-id",
                "attach-to",
                "fallback",
                "stanza_ids",
                "markable",
                "displayed",
                "encryption",
                "dataform",
                "error",
            },
        )
        model = build_xml_model(
            cls,
            dict(
                kind=xml_child(node, {"kind": str}),
                type=xml_attribute(node, "type"),
                to=xml_attribute(node, "to"),
                from_=xml_attribute(node, "from"),
                id=xml_attribute(node, "id"),
                lang=xml_attribute(node, "lang"),
                body=xml_child(node, {"body": str}),
                subject=xml_child(node, {"subject": str}),
                thread=xml_child(node, {"thread": str}),
                invite=xml_content_item(content, (Invite,)),
                state=xml_child(node, {"state": str}),
                nick=xml_child(node, {"nick": str}),
                delay=xml_child(node, {"delay": str}),
                replace=xml_child(node, {"replace": str}),
                html=xml_child(node, {"html": str}),
                oob=xml_content_item(content, (Oob,)),
                reactions=xml_content_item(content, (Reactions,)),
                occupant_id=xml_child(node, {"occupant-id": str}),
                attach_to=xml_child(node, {"attach-to": str}),
                fallback=xml_child(node, {"fallback": str}),
                stanza_ids=xml_child(node, {"stanza_ids": str}),
                reference=xml_content_item(content, (Reference,)),
                reply=xml_content_item(content, (Reply,)),
                markable=xml_child(node, {"markable": str}),
                displayed=xml_child(node, {"displayed": str}),
                encryption=xml_child(node, {"encryption": str}),
                archive=xml_content_item(content, (ArchiveResult,)),
                dataform=xml_child(node, {"dataform": str}),
                forwarded=xml_content_item(content, (Forwarded,)),
                error=xml_child(node, {"error": str}),
            ),
            node,
            {"type", "to", "from", "id", "lang"},
        )
        model._content[:] = content
        return model

    def add_child(self, child: XmlElement) -> Message:
        """
        Appends an arbitrary child element (one the schema does not define) after the content added so far and returns this element.
        """
        self._content.append(child)
        return self

    def add_text(self, text: str) -> Message:
        """
        Appends a text segment after the children added so far and returns this element, so text and child elements can be interleaved.
        """
        self._content.append(text)
        return self

    def comment(self, text: str) -> Message:
        """
        Appends an XML comment (`<!--text-->`) inside this element, after the content added so far, and returns this element.
        """
        self._content.append(XmlComment(text))
        return self

    def comment_before(self, text: str) -> Message:
        """
        Adds an XML comment rendered immediately before this element (as a sibling in its parent, or before the root element) and returns this element.
        """
        self._comments_before.append(XmlComment(text))
        return self

    def comment_after(self, text: str) -> Message:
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


from .archive_result import ArchiveResult
from .forwarded import Forwarded

update_forward_refs(Message, ArchiveResult=ArchiveResult, Forwarded=Forwarded)

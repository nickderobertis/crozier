

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .attach_to import AttachTo
from .body import Body
from .caps import Caps
from .command import Command
from .dataform import Dataform
from .delay import Delay
from .disco import Disco
from .displayed import Displayed
from .encryption import Encryption
from .error import Error
from .extdisco import Extdisco
from .fallback import Fallback
from .from_ import From
from .gateway import Gateway
from .html import Html
from .id import Id
from .idle_since import IdleSince
from .invite import Invite
from .iq_type import IqType
from .items import Items
from .lang import Lang
from .lastactivity import Lastactivity
from .markable import Markable
from .message_type import MessageType
from .muc import Muc
from .nick import Nick
from .occupant_id import OccupantId
from .oob import Oob
from .payload import Payload
from .ping import Ping
from .presence_type import PresenceType
from .priority import Priority
from .reactions import Reactions
from .reference import Reference
from .register import Register
from .replace import Replace
from .reply import Reply
from .show import Show
from .stanza_ids import StanzaIds
from .state import State
from .stats import Stats
from .status import Status
from .subject import Subject
from .thread import Thread
from .to import To
from .upload_request import UploadRequest
from .upload_slot import UploadSlot
from .vcard_update import VcardUpdate
from .version import Version


class Stanza_Message(UniversalBaseModel):
    kind: typing.Literal["message"] = "message"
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

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Stanza_Presence(UniversalBaseModel):
    kind: typing.Literal["presence"] = "presence"
    type: typing.Optional[PresenceType] = None
    to: typing.Optional[To] = None
    from_: typing_extensions.Annotated[
        typing.Optional[From], FieldMetadata(alias="from"), pydantic.Field(alias="from")
    ] = None
    id: typing.Optional[Id] = None
    lang: typing.Optional[Lang] = None
    show: typing.Optional[Show] = None
    status: typing.Optional[Status] = None
    priority: typing.Optional[Priority] = None
    caps: typing.Optional[Caps] = None
    nick: typing.Optional[Nick] = None
    delay: typing.Optional[Delay] = None
    vcard_update: typing.Optional[VcardUpdate] = None
    idle_since: typing.Optional[IdleSince] = None
    muc: typing.Optional[Muc] = None
    error: typing.Optional[Error] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Stanza_Iq(UniversalBaseModel):
    kind: typing.Literal["iq"] = "iq"
    type: typing.Optional[IqType] = None
    to: typing.Optional[To] = None
    from_: typing_extensions.Annotated[
        typing.Optional[From], FieldMetadata(alias="from"), pydantic.Field(alias="from")
    ] = None
    id: typing.Optional[Id] = None
    lang: typing.Optional[Lang] = None
    ping: typing.Optional[Ping] = None
    version: typing.Optional[Version] = None
    lastactivity: typing.Optional[Lastactivity] = None
    disco: typing.Optional[Disco] = None
    items: typing.Optional[Items] = None
    command: typing.Optional[Command] = None
    stats: typing.Optional[Stats] = None
    payload: typing.Optional[Payload] = None
    gateway: typing.Optional[Gateway] = None
    register: typing.Optional[Register] = None
    extdisco: typing.Optional[Extdisco] = None
    upload_request: typing.Optional[UploadRequest] = None
    upload_slot: typing.Optional[UploadSlot] = None
    error: typing.Optional[Error] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


Stanza = typing_extensions.Annotated[
    typing.Union[Stanza_Message, Stanza_Presence, Stanza_Iq], pydantic.Field(discriminator="kind")
]
from .archive_result import ArchiveResult
from .forwarded import Forwarded

update_forward_refs(Stanza_Message, ArchiveResult=ArchiveResult, Forwarded=Forwarded)





import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .archive_query import ArchiveQuery
    from .archive_result import ArchiveResult
    from .attach_to import AttachTo
    from .body import Body
    from .caps import Caps
    from .command import Command
    from .command_action import CommandAction
    from .command_action_actions import CommandActionActions
    from .command_action_note import CommandActionNote
    from .command_action_note_type import CommandActionNoteType
    from .dataform import Dataform
    from .dataform_fields_item import DataformFieldsItem
    from .dataform_fields_item_value import DataformFieldsItemValue
    from .dataform_type import DataformType
    from .delay import Delay
    from .disco import Disco
    from .disco_extensions import DiscoExtensions
    from .disco_extensions_identities_item import DiscoExtensionsIdentitiesItem
    from .displayed import Displayed
    from .encryption import Encryption
    from .error import Error
    from .error_condition import ErrorCondition
    from .error_type import ErrorType
    from .extdisco import Extdisco
    from .extdisco_services_item import ExtdiscoServicesItem
    from .fallback import Fallback
    from .formdata import Formdata
    from .formdata_value import FormdataValue
    from .forwarded import Forwarded
    from .from_ import From
    from .gateway import Gateway
    from .html import Html
    from .id import Id
    from .idle_since import IdleSince
    from .invite import Invite
    from .iq import Iq
    from .iq_pong import IqPong
    from .iq_pong_type import IqPongType
    from .iq_result_version import IqResultVersion
    from .iq_result_version_type import IqResultVersionType
    from .iq_type import IqType
    from .items import Items
    from .items_zero_item import ItemsZeroItem
    from .kind import Kind
    from .lang import Lang
    from .lastactivity import Lastactivity
    from .markable import Markable
    from .message import Message
    from .message_kind import MessageKind
    from .message_type import MessageType
    from .muc import Muc
    from .muc_history import MucHistory
    from .nick import Nick
    from .oauth_scope import OauthScope
    from .occupant_id import OccupantId
    from .oob import Oob
    from .payload import Payload
    from .ping import Ping
    from .presence import Presence
    from .presence_type import PresenceType
    from .priority import Priority
    from .reactions import Reactions
    from .reference import Reference
    from .register import Register
    from .replace import Replace
    from .reply import Reply
    from .rsm import Rsm
    from .show import Show
    from .stanza import Stanza, Stanza_Iq, Stanza_Message, Stanza_Presence
    from .stanza_ids import StanzaIds
    from .stanza_ids_item import StanzaIdsItem
    from .state import State
    from .stats import Stats
    from .stats_item import StatsItem
    from .status import Status
    from .subject import Subject
    from .thread import Thread
    from .to import To
    from .type import Type
    from .upload_request import UploadRequest
    from .upload_slot import UploadSlot
    from .upload_slot_get import UploadSlotGet
    from .upload_slot_put import UploadSlotPut
    from .upload_slot_put_headers_item import UploadSlotPutHeadersItem
    from .upload_slot_put_headers_item_name import UploadSlotPutHeadersItemName
    from .vcard_update import VcardUpdate
    from .version import Version
_dynamic_imports: typing.Dict[str, str] = {
    "ArchiveQuery": ".archive_query",
    "ArchiveResult": ".archive_result",
    "AttachTo": ".attach_to",
    "Body": ".body",
    "Caps": ".caps",
    "Command": ".command",
    "CommandAction": ".command_action",
    "CommandActionActions": ".command_action_actions",
    "CommandActionNote": ".command_action_note",
    "CommandActionNoteType": ".command_action_note_type",
    "Dataform": ".dataform",
    "DataformFieldsItem": ".dataform_fields_item",
    "DataformFieldsItemValue": ".dataform_fields_item_value",
    "DataformType": ".dataform_type",
    "Delay": ".delay",
    "Disco": ".disco",
    "DiscoExtensions": ".disco_extensions",
    "DiscoExtensionsIdentitiesItem": ".disco_extensions_identities_item",
    "Displayed": ".displayed",
    "Encryption": ".encryption",
    "Error": ".error",
    "ErrorCondition": ".error_condition",
    "ErrorType": ".error_type",
    "Extdisco": ".extdisco",
    "ExtdiscoServicesItem": ".extdisco_services_item",
    "Fallback": ".fallback",
    "Formdata": ".formdata",
    "FormdataValue": ".formdata_value",
    "Forwarded": ".forwarded",
    "From": ".from_",
    "Gateway": ".gateway",
    "Html": ".html",
    "Id": ".id",
    "IdleSince": ".idle_since",
    "Invite": ".invite",
    "Iq": ".iq",
    "IqPong": ".iq_pong",
    "IqPongType": ".iq_pong_type",
    "IqResultVersion": ".iq_result_version",
    "IqResultVersionType": ".iq_result_version_type",
    "IqType": ".iq_type",
    "Items": ".items",
    "ItemsZeroItem": ".items_zero_item",
    "Kind": ".kind",
    "Lang": ".lang",
    "Lastactivity": ".lastactivity",
    "Markable": ".markable",
    "Message": ".message",
    "MessageKind": ".message_kind",
    "MessageType": ".message_type",
    "Muc": ".muc",
    "MucHistory": ".muc_history",
    "Nick": ".nick",
    "OauthScope": ".oauth_scope",
    "OccupantId": ".occupant_id",
    "Oob": ".oob",
    "Payload": ".payload",
    "Ping": ".ping",
    "Presence": ".presence",
    "PresenceType": ".presence_type",
    "Priority": ".priority",
    "Reactions": ".reactions",
    "Reference": ".reference",
    "Register": ".register",
    "Replace": ".replace",
    "Reply": ".reply",
    "Rsm": ".rsm",
    "Show": ".show",
    "Stanza": ".stanza",
    "StanzaIds": ".stanza_ids",
    "StanzaIdsItem": ".stanza_ids_item",
    "Stanza_Iq": ".stanza",
    "Stanza_Message": ".stanza",
    "Stanza_Presence": ".stanza",
    "State": ".state",
    "Stats": ".stats",
    "StatsItem": ".stats_item",
    "Status": ".status",
    "Subject": ".subject",
    "Thread": ".thread",
    "To": ".to",
    "Type": ".type",
    "UploadRequest": ".upload_request",
    "UploadSlot": ".upload_slot",
    "UploadSlotGet": ".upload_slot_get",
    "UploadSlotPut": ".upload_slot_put",
    "UploadSlotPutHeadersItem": ".upload_slot_put_headers_item",
    "UploadSlotPutHeadersItemName": ".upload_slot_put_headers_item_name",
    "VcardUpdate": ".vcard_update",
    "Version": ".version",
}


def __getattr__(attr_name: str) -> typing.Any:
    module_name = _dynamic_imports.get(attr_name)
    if module_name is None:
        raise AttributeError(f"No {attr_name} found in _dynamic_imports for module name -> {__name__}")
    try:
        module = import_module(module_name, __package__)
        if module_name == f".{attr_name}":
            return module
        else:
            return getattr(module, attr_name)
    except ImportError as e:
        raise ImportError(f"Failed to import {attr_name} from {module_name}: {e}") from e
    except AttributeError as e:
        raise AttributeError(f"Failed to get {attr_name} from {module_name}: {e}") from e


def __dir__():
    lazy_attrs = list(_dynamic_imports.keys())
    return sorted(lazy_attrs)


__all__ = [
    "ArchiveQuery",
    "ArchiveResult",
    "AttachTo",
    "Body",
    "Caps",
    "Command",
    "CommandAction",
    "CommandActionActions",
    "CommandActionNote",
    "CommandActionNoteType",
    "Dataform",
    "DataformFieldsItem",
    "DataformFieldsItemValue",
    "DataformType",
    "Delay",
    "Disco",
    "DiscoExtensions",
    "DiscoExtensionsIdentitiesItem",
    "Displayed",
    "Encryption",
    "Error",
    "ErrorCondition",
    "ErrorType",
    "Extdisco",
    "ExtdiscoServicesItem",
    "Fallback",
    "Formdata",
    "FormdataValue",
    "Forwarded",
    "From",
    "Gateway",
    "Html",
    "Id",
    "IdleSince",
    "Invite",
    "Iq",
    "IqPong",
    "IqPongType",
    "IqResultVersion",
    "IqResultVersionType",
    "IqType",
    "Items",
    "ItemsZeroItem",
    "Kind",
    "Lang",
    "Lastactivity",
    "Markable",
    "Message",
    "MessageKind",
    "MessageType",
    "Muc",
    "MucHistory",
    "Nick",
    "OauthScope",
    "OccupantId",
    "Oob",
    "Payload",
    "Ping",
    "Presence",
    "PresenceType",
    "Priority",
    "Reactions",
    "Reference",
    "Register",
    "Replace",
    "Reply",
    "Rsm",
    "Show",
    "Stanza",
    "StanzaIds",
    "StanzaIdsItem",
    "Stanza_Iq",
    "Stanza_Message",
    "Stanza_Presence",
    "State",
    "Stats",
    "StatsItem",
    "Status",
    "Subject",
    "Thread",
    "To",
    "Type",
    "UploadRequest",
    "UploadSlot",
    "UploadSlotGet",
    "UploadSlotPut",
    "UploadSlotPutHeadersItem",
    "UploadSlotPutHeadersItemName",
    "VcardUpdate",
    "Version",
]

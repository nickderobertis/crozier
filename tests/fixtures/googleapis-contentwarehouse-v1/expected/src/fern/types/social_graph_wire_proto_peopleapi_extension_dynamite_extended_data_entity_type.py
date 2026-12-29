

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SocialGraphWireProtoPeopleapiExtensionDynamiteExtendedDataEntityType(enum.StrEnum):
    UNKNOWN_ENTITY_TYPE = "UNKNOWN_ENTITY_TYPE"
    PERSON = "PERSON"
    GOOGLE_GROUP = "GOOGLE_GROUP"
    BOT = "BOT"

    def visit(
        self,
        unknown_entity_type: typing.Callable[[], T_Result],
        person: typing.Callable[[], T_Result],
        google_group: typing.Callable[[], T_Result],
        bot: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SocialGraphWireProtoPeopleapiExtensionDynamiteExtendedDataEntityType.UNKNOWN_ENTITY_TYPE:
            return unknown_entity_type()
        if self is SocialGraphWireProtoPeopleapiExtensionDynamiteExtendedDataEntityType.PERSON:
            return person()
        if self is SocialGraphWireProtoPeopleapiExtensionDynamiteExtendedDataEntityType.GOOGLE_GROUP:
            return google_group()
        if self is SocialGraphWireProtoPeopleapiExtensionDynamiteExtendedDataEntityType.BOT:
            return bot()

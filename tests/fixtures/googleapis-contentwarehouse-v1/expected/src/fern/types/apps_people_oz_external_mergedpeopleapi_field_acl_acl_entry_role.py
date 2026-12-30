

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleOzExternalMergedpeopleapiFieldAclAclEntryRole(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    READER = "READER"
    WRITER = "WRITER"
    OWNER = "OWNER"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        reader: typing.Callable[[], T_Result],
        writer: typing.Callable[[], T_Result],
        owner: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AppsPeopleOzExternalMergedpeopleapiFieldAclAclEntryRole.UNKNOWN:
            return unknown()
        if self is AppsPeopleOzExternalMergedpeopleapiFieldAclAclEntryRole.READER:
            return reader()
        if self is AppsPeopleOzExternalMergedpeopleapiFieldAclAclEntryRole.WRITER:
            return writer()
        if self is AppsPeopleOzExternalMergedpeopleapiFieldAclAclEntryRole.OWNER:
            return owner()

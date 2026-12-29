

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleOzExternalMergedpeopleapiFieldAclPredefinedAclEntryItem(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    OWNER = "OWNER"
    PUBLIC_READ = "PUBLIC_READ"
    DOMAIN_READ = "DOMAIN_READ"
    YOUR_CIRCLES_READ = "YOUR_CIRCLES_READ"
    EXTENDED_CIRCLES_READ = "EXTENDED_CIRCLES_READ"
    PRIVATE_READ = "PRIVATE_READ"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        owner: typing.Callable[[], T_Result],
        public_read: typing.Callable[[], T_Result],
        domain_read: typing.Callable[[], T_Result],
        your_circles_read: typing.Callable[[], T_Result],
        extended_circles_read: typing.Callable[[], T_Result],
        private_read: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AppsPeopleOzExternalMergedpeopleapiFieldAclPredefinedAclEntryItem.UNKNOWN:
            return unknown()
        if self is AppsPeopleOzExternalMergedpeopleapiFieldAclPredefinedAclEntryItem.OWNER:
            return owner()
        if self is AppsPeopleOzExternalMergedpeopleapiFieldAclPredefinedAclEntryItem.PUBLIC_READ:
            return public_read()
        if self is AppsPeopleOzExternalMergedpeopleapiFieldAclPredefinedAclEntryItem.DOMAIN_READ:
            return domain_read()
        if self is AppsPeopleOzExternalMergedpeopleapiFieldAclPredefinedAclEntryItem.YOUR_CIRCLES_READ:
            return your_circles_read()
        if self is AppsPeopleOzExternalMergedpeopleapiFieldAclPredefinedAclEntryItem.EXTENDED_CIRCLES_READ:
            return extended_circles_read()
        if self is AppsPeopleOzExternalMergedpeopleapiFieldAclPredefinedAclEntryItem.PRIVATE_READ:
            return private_read()

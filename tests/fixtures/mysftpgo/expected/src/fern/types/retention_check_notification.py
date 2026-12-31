

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RetentionCheckNotification(enum.StrEnum):
    """
    Options:
      * `Hook` - notify result using the defined hook. A "data_retention_hook" must be defined in your configuration file for this to work
      * `Email` - notify results by email. The admin starting the retention check must have an associated email address and the SMTP server must be configured for this to work
    """

    HOOK = "Hook"
    EMAIL = "Email"

    def visit(self, hook: typing.Callable[[], T_Result], email: typing.Callable[[], T_Result]) -> T_Result:
        if self is RetentionCheckNotification.HOOK:
            return hook()
        if self is RetentionCheckNotification.EMAIL:
            return email()

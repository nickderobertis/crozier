

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NetworkMode(enum.StrEnum):
    """
    `listed`: only the sites in `domains`. `package_managers`: the package managers and the sites. `ask`: any site, asking the person attending the session at its first contact with a site outside the package managers and the sites; a session nobody attends records a block instead. `open`: any site, without asking. A person's default is `ask`, an organization's `listed`.
    """

    LISTED = "listed"
    PACKAGE_MANAGERS = "package_managers"
    ASK = "ask"
    OPEN = "open"

    def visit(
        self,
        listed: typing.Callable[[], T_Result],
        package_managers: typing.Callable[[], T_Result],
        ask: typing.Callable[[], T_Result],
        open: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NetworkMode.LISTED:
            return listed()
        if self is NetworkMode.PACKAGE_MANAGERS:
            return package_managers()
        if self is NetworkMode.ASK:
            return ask()
        if self is NetworkMode.OPEN:
            return open()

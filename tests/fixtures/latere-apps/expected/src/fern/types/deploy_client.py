

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DeployClient(enum.StrEnum):
    """
    What created the deploy.
    """

    CLI = "cli"
    HARNESS = "harness"
    CONSOLE = "console"
    API = "api"
    PUSH = "push"

    def visit(
        self,
        cli: typing.Callable[[], T_Result],
        harness: typing.Callable[[], T_Result],
        console: typing.Callable[[], T_Result],
        api: typing.Callable[[], T_Result],
        push: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DeployClient.CLI:
            return cli()
        if self is DeployClient.HARNESS:
            return harness()
        if self is DeployClient.CONSOLE:
            return console()
        if self is DeployClient.API:
            return api()
        if self is DeployClient.PUSH:
            return push()

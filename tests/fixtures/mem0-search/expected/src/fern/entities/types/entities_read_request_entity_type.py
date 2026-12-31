

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class EntitiesReadRequestEntityType(enum.StrEnum):
    USER = "user"
    AGENT = "agent"
    APP = "app"
    RUN = "run"

    def visit(
        self,
        user: typing.Callable[[], T_Result],
        agent: typing.Callable[[], T_Result],
        app: typing.Callable[[], T_Result],
        run: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EntitiesReadRequestEntityType.USER:
            return user()
        if self is EntitiesReadRequestEntityType.AGENT:
            return agent()
        if self is EntitiesReadRequestEntityType.APP:
            return app()
        if self is EntitiesReadRequestEntityType.RUN:
            return run()

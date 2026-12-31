

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class EntitiesDeleteRequestEntityType(enum.StrEnum):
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
        if self is EntitiesDeleteRequestEntityType.USER:
            return user()
        if self is EntitiesDeleteRequestEntityType.AGENT:
            return agent()
        if self is EntitiesDeleteRequestEntityType.APP:
            return app()
        if self is EntitiesDeleteRequestEntityType.RUN:
            return run()

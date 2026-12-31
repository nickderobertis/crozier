

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class EntitiesListResponseItemType(enum.StrEnum):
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
        if self is EntitiesListResponseItemType.USER:
            return user()
        if self is EntitiesListResponseItemType.AGENT:
            return agent()
        if self is EntitiesListResponseItemType.APP:
            return app()
        if self is EntitiesListResponseItemType.RUN:
            return run()

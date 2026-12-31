

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EntityInputEntityType(enum.StrEnum):
    """
    The type of the entity
    """

    USER = "user"
    AGENT = "agent"
    RUN = "run"
    APP = "app"

    def visit(
        self,
        user: typing.Callable[[], T_Result],
        agent: typing.Callable[[], T_Result],
        run: typing.Callable[[], T_Result],
        app: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EntityInputEntityType.USER:
            return user()
        if self is EntityInputEntityType.AGENT:
            return agent()
        if self is EntityInputEntityType.RUN:
            return run()
        if self is EntityInputEntityType.APP:
            return app()

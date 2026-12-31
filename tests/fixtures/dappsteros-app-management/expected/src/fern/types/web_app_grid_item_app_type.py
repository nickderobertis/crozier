

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class WebAppGridItemAppType(enum.StrEnum):
    V2APP = "v2app"
    V1APP = "v1app"
    CONTAINER = "container"
    LINK = "link"

    def visit(
        self,
        v2app: typing.Callable[[], T_Result],
        v1app: typing.Callable[[], T_Result],
        container: typing.Callable[[], T_Result],
        link: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is WebAppGridItemAppType.V2APP:
            return v2app()
        if self is WebAppGridItemAppType.V1APP:
            return v1app()
        if self is WebAppGridItemAppType.CONTAINER:
            return container()
        if self is WebAppGridItemAppType.LINK:
            return link()

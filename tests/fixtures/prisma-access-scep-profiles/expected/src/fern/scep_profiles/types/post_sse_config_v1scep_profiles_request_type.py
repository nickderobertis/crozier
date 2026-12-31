

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PostSseConfigV1ScepProfilesRequestType(enum.StrEnum):
    CLOUD = "cloud"
    CONTAINER = "container"

    def visit(self, cloud: typing.Callable[[], T_Result], container: typing.Callable[[], T_Result]) -> T_Result:
        if self is PostSseConfigV1ScepProfilesRequestType.CLOUD:
            return cloud()
        if self is PostSseConfigV1ScepProfilesRequestType.CONTAINER:
            return container()

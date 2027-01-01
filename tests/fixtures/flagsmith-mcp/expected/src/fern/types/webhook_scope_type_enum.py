

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class WebhookScopeTypeEnum(enum.StrEnum):
    """
    * `organisation` - organisation
    * `environment` - environment
    """

    ORGANISATION = "organisation"
    ENVIRONMENT = "environment"

    def visit(
        self, organisation: typing.Callable[[], T_Result], environment: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is WebhookScopeTypeEnum.ORGANISATION:
            return organisation()
        if self is WebhookScopeTypeEnum.ENVIRONMENT:
            return environment()



import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProviderPublicationMutationResponseOperation(enum.StrEnum):
    PAUSE = "pause"
    RESUME = "resume"
    ROLLBACK = "rollback"
    UNPUBLISH = "unpublish"

    def visit(
        self,
        pause: typing.Callable[[], T_Result],
        resume: typing.Callable[[], T_Result],
        rollback: typing.Callable[[], T_Result],
        unpublish: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ProviderPublicationMutationResponseOperation.PAUSE:
            return pause()
        if self is ProviderPublicationMutationResponseOperation.RESUME:
            return resume()
        if self is ProviderPublicationMutationResponseOperation.ROLLBACK:
            return rollback()
        if self is ProviderPublicationMutationResponseOperation.UNPUBLISH:
            return unpublish()



import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PostV1AtsJobPostingsRequestContractType(enum.StrEnum):
    INDEFINITE = "indefinite"
    TEMPORARY = "temporary"
    FIXED_DISCONTINUED = "fixed_discontinued"
    INTERN = "intern"
    TRAINING = "training"

    def visit(
        self,
        indefinite: typing.Callable[[], T_Result],
        temporary: typing.Callable[[], T_Result],
        fixed_discontinued: typing.Callable[[], T_Result],
        intern: typing.Callable[[], T_Result],
        training: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PostV1AtsJobPostingsRequestContractType.INDEFINITE:
            return indefinite()
        if self is PostV1AtsJobPostingsRequestContractType.TEMPORARY:
            return temporary()
        if self is PostV1AtsJobPostingsRequestContractType.FIXED_DISCONTINUED:
            return fixed_discontinued()
        if self is PostV1AtsJobPostingsRequestContractType.INTERN:
            return intern()
        if self is PostV1AtsJobPostingsRequestContractType.TRAINING:
            return training()

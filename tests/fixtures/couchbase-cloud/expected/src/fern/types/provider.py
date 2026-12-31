

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Provider(enum.StrEnum):
    AWS = "aws"
    GCP = "gcp"
    AZURE = "azure"

    def visit(
        self,
        aws: typing.Callable[[], T_Result],
        gcp: typing.Callable[[], T_Result],
        azure: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is Provider.AWS:
            return aws()
        if self is Provider.GCP:
            return gcp()
        if self is Provider.AZURE:
            return azure()

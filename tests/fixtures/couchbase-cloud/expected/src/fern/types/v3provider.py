

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class V3Provider(enum.StrEnum):
    AWS = "aws"
    AZURE = "azure"
    GCP = "gcp"

    def visit(
        self,
        aws: typing.Callable[[], T_Result],
        azure: typing.Callable[[], T_Result],
        gcp: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is V3Provider.AWS:
            return aws()
        if self is V3Provider.AZURE:
            return azure()
        if self is V3Provider.GCP:
            return gcp()

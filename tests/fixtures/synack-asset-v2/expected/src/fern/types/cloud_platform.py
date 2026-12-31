

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CloudPlatform(enum.StrEnum):
    """
    Identifies cloud platform
    """

    AWS = "aws"
    AZURE = "azure"
    GCP = "gcp"

    def visit(
        self,
        aws: typing.Callable[[], T_Result],
        azure: typing.Callable[[], T_Result],
        gcp: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CloudPlatform.AWS:
            return aws()
        if self is CloudPlatform.AZURE:
            return azure()
        if self is CloudPlatform.GCP:
            return gcp()

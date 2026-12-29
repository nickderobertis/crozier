

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CloudProvider(enum.StrEnum):
    AWS = "AWS"
    GCP = "GCP"
    NGC = "NGC"
    AZURE = "AZURE"
    RC = "RC"
    COREWEAVE = "COREWEAVE"
    NEBIUS = "NEBIUS"
    UNASSIGNED = "UNASSIGNED"

    def visit(
        self,
        aws: typing.Callable[[], T_Result],
        gcp: typing.Callable[[], T_Result],
        ngc: typing.Callable[[], T_Result],
        azure: typing.Callable[[], T_Result],
        rc: typing.Callable[[], T_Result],
        coreweave: typing.Callable[[], T_Result],
        nebius: typing.Callable[[], T_Result],
        unassigned: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CloudProvider.AWS:
            return aws()
        if self is CloudProvider.GCP:
            return gcp()
        if self is CloudProvider.NGC:
            return ngc()
        if self is CloudProvider.AZURE:
            return azure()
        if self is CloudProvider.RC:
            return rc()
        if self is CloudProvider.COREWEAVE:
            return coreweave()
        if self is CloudProvider.NEBIUS:
            return nebius()
        if self is CloudProvider.UNASSIGNED:
            return unassigned()

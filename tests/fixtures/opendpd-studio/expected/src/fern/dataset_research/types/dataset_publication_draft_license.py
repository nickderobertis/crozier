

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class DatasetPublicationDraftLicense(enum.StrEnum):
    CC010 = "CC0-1.0"
    CC_BY40 = "CC-BY-4.0"

    def visit(self, cc010: typing.Callable[[], T_Result], cc_by40: typing.Callable[[], T_Result]) -> T_Result:
        if self is DatasetPublicationDraftLicense.CC010:
            return cc010()
        if self is DatasetPublicationDraftLicense.CC_BY40:
            return cc_by40()

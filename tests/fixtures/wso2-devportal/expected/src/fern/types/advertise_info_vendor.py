

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AdvertiseInfoVendor(enum.StrEnum):
    WSO2 = "WSO2"
    AWS = "AWS"

    def visit(self, wso2: typing.Callable[[], T_Result], aws: typing.Callable[[], T_Result]) -> T_Result:
        if self is AdvertiseInfoVendor.WSO2:
            return wso2()
        if self is AdvertiseInfoVendor.AWS:
            return aws()

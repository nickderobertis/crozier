

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleOzExternalMergedpeopleapiProductProfileFailureFailureType(enum.StrEnum):
    PRODUCT_PROFILE_FAILURE_TYPE_UNKNOWN = "PRODUCT_PROFILE_FAILURE_TYPE_UNKNOWN"
    RPC_FAILURE = "RPC_FAILURE"

    def visit(
        self,
        product_profile_failure_type_unknown: typing.Callable[[], T_Result],
        rpc_failure: typing.Callable[[], T_Result],
    ) -> T_Result:
        if (
            self
            is AppsPeopleOzExternalMergedpeopleapiProductProfileFailureFailureType.PRODUCT_PROFILE_FAILURE_TYPE_UNKNOWN
        ):
            return product_profile_failure_type_unknown()
        if self is AppsPeopleOzExternalMergedpeopleapiProductProfileFailureFailureType.RPC_FAILURE:
            return rpc_failure()

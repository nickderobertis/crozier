

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ThrottleConditionType(enum.StrEnum):
    HEADER_CONDITION = "HeaderCondition"
    IP_CONDITION = "IPCondition"
    JWT_CLAIMS_CONDITION = "JWTClaimsCondition"
    QUERY_PARAMETER_CONDITION = "QueryParameterCondition"

    def visit(
        self,
        header_condition: typing.Callable[[], T_Result],
        ip_condition: typing.Callable[[], T_Result],
        jwt_claims_condition: typing.Callable[[], T_Result],
        query_parameter_condition: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ThrottleConditionType.HEADER_CONDITION:
            return header_condition()
        if self is ThrottleConditionType.IP_CONDITION:
            return ip_condition()
        if self is ThrottleConditionType.JWT_CLAIMS_CONDITION:
            return jwt_claims_condition()
        if self is ThrottleConditionType.QUERY_PARAMETER_CONDITION:
            return query_parameter_condition()

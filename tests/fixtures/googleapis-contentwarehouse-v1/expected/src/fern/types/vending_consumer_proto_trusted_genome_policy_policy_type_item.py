

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VendingConsumerProtoTrustedGenomePolicyPolicyTypeItem(enum.StrEnum):
    UNKNOWN_POLICY_TYPE = "UNKNOWN_POLICY_TYPE"
    GOVERNMENT_COMMISSIONED = "GOVERNMENT_COMMISSIONED"
    APOLLO_APPROVED = "APOLLO_APPROVED"
    APOLLO_EXPRESS = "APOLLO_EXPRESS"

    def visit(
        self,
        unknown_policy_type: typing.Callable[[], T_Result],
        government_commissioned: typing.Callable[[], T_Result],
        apollo_approved: typing.Callable[[], T_Result],
        apollo_express: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VendingConsumerProtoTrustedGenomePolicyPolicyTypeItem.UNKNOWN_POLICY_TYPE:
            return unknown_policy_type()
        if self is VendingConsumerProtoTrustedGenomePolicyPolicyTypeItem.GOVERNMENT_COMMISSIONED:
            return government_commissioned()
        if self is VendingConsumerProtoTrustedGenomePolicyPolicyTypeItem.APOLLO_APPROVED:
            return apollo_approved()
        if self is VendingConsumerProtoTrustedGenomePolicyPolicyTypeItem.APOLLO_EXPRESS:
            return apollo_express()

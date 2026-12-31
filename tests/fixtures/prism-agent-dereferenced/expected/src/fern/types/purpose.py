

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Purpose(enum.StrEnum):
    """
    Purpose of the verification material in the DID Document
    """

    ASSERTION_METHOD = "assertionMethod"
    AUTHENTICATION = "authentication"
    CAPABILITY_DELEGATION = "capabilityDelegation"
    CAPABILITY_INVOCATION = "capabilityInvocation"
    KEY_AGREEMENT = "keyAgreement"

    def visit(
        self,
        assertion_method: typing.Callable[[], T_Result],
        authentication: typing.Callable[[], T_Result],
        capability_delegation: typing.Callable[[], T_Result],
        capability_invocation: typing.Callable[[], T_Result],
        key_agreement: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is Purpose.ASSERTION_METHOD:
            return assertion_method()
        if self is Purpose.AUTHENTICATION:
            return authentication()
        if self is Purpose.CAPABILITY_DELEGATION:
            return capability_delegation()
        if self is Purpose.CAPABILITY_INVOCATION:
            return capability_invocation()
        if self is Purpose.KEY_AGREEMENT:
            return key_agreement()

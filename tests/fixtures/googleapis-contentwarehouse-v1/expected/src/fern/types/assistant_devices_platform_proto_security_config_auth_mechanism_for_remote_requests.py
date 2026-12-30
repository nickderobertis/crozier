

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantDevicesPlatformProtoSecurityConfigAuthMechanismForRemoteRequests(enum.StrEnum):
    """
    Specifies auth mechanism to be used upon remote request for device action.
    """

    NONE = "NONE"
    ENABLED = "ENABLED"
    FINGERPRINT_OR_PASSWORD = "FINGERPRINT_OR_PASSWORD"
    PIN = "PIN"

    def visit(
        self,
        none: typing.Callable[[], T_Result],
        enabled: typing.Callable[[], T_Result],
        fingerprint_or_password: typing.Callable[[], T_Result],
        pin: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantDevicesPlatformProtoSecurityConfigAuthMechanismForRemoteRequests.NONE:
            return none()
        if self is AssistantDevicesPlatformProtoSecurityConfigAuthMechanismForRemoteRequests.ENABLED:
            return enabled()
        if self is AssistantDevicesPlatformProtoSecurityConfigAuthMechanismForRemoteRequests.FINGERPRINT_OR_PASSWORD:
            return fingerprint_or_password()
        if self is AssistantDevicesPlatformProtoSecurityConfigAuthMechanismForRemoteRequests.PIN:
            return pin()

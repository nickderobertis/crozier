

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LogstreamEndpointConfigurationS3AuthenticationType(enum.StrEnum):
    """
    What type of authentication to use for S3. Required if the destinationType is `s3`. Tailscale recommends using `rolearn`. See [Amazon documentation](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_common-scenarios_third-party.html).
    """

    ACCESSKEY = "accesskey"
    ROLEARN = "rolearn"

    def visit(self, accesskey: typing.Callable[[], T_Result], rolearn: typing.Callable[[], T_Result]) -> T_Result:
        if self is LogstreamEndpointConfigurationS3AuthenticationType.ACCESSKEY:
            return accesskey()
        if self is LogstreamEndpointConfigurationS3AuthenticationType.ROLEARN:
            return rolearn()

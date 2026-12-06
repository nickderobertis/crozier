

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ServiceTier(enum.StrEnum):
    """
    Specifies the latency tier to use for processing the request. This parameter is relevant for customers subscribed to the scale tier service:
      - If set to 'auto', and the Project is Scale tier enabled, the system
        will utilize scale tier credits until they are exhausted.
      - If set to 'auto', and the Project is not Scale tier enabled, the request will be processed using the default service tier with a lower uptime SLA and no latency guarentee.
      - If set to 'default', the request will be processed using the default service tier with a lower uptime SLA and no latency guarentee.
      - If set to 'flex', the request will be processed with the Flex Processing service tier. [Learn more](/docs/guides/flex-processing).
      - When not set, the default behavior is 'auto'.

      When this parameter is set, the response body will include the `service_tier` utilized.
    """

    AUTO = "auto"
    DEFAULT = "default"
    FLEX = "flex"

    def visit(
        self,
        auto: typing.Callable[[], T_Result],
        default: typing.Callable[[], T_Result],
        flex: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ServiceTier.AUTO:
            return auto()
        if self is ServiceTier.DEFAULT:
            return default()
        if self is ServiceTier.FLEX:
            return flex()

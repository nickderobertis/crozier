

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LogstreamEndpointConfigurationCompressionFormat(enum.StrEnum):
    """
    The compression algorithm with which to compress logs. `none` disables compression. Defaults to `none`.
    """

    ZSTD = "zstd"
    GZIP = "gzip"
    NONE = "none"

    def visit(
        self,
        zstd: typing.Callable[[], T_Result],
        gzip: typing.Callable[[], T_Result],
        none: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is LogstreamEndpointConfigurationCompressionFormat.ZSTD:
            return zstd()
        if self is LogstreamEndpointConfigurationCompressionFormat.GZIP:
            return gzip()
        if self is LogstreamEndpointConfigurationCompressionFormat.NONE:
            return none()

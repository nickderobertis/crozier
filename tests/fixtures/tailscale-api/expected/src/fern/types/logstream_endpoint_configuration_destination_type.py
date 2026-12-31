

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LogstreamEndpointConfigurationDestinationType(enum.StrEnum):
    """
    The type of system to which logs are being streamed.
    """

    SPLUNK = "splunk"
    ELASTIC = "elastic"
    PANTHER = "panther"
    CRIBL = "cribl"
    DATADOG = "datadog"
    AXIOM = "axiom"
    S3 = "s3"

    def visit(
        self,
        splunk: typing.Callable[[], T_Result],
        elastic: typing.Callable[[], T_Result],
        panther: typing.Callable[[], T_Result],
        cribl: typing.Callable[[], T_Result],
        datadog: typing.Callable[[], T_Result],
        axiom: typing.Callable[[], T_Result],
        s3: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is LogstreamEndpointConfigurationDestinationType.SPLUNK:
            return splunk()
        if self is LogstreamEndpointConfigurationDestinationType.ELASTIC:
            return elastic()
        if self is LogstreamEndpointConfigurationDestinationType.PANTHER:
            return panther()
        if self is LogstreamEndpointConfigurationDestinationType.CRIBL:
            return cribl()
        if self is LogstreamEndpointConfigurationDestinationType.DATADOG:
            return datadog()
        if self is LogstreamEndpointConfigurationDestinationType.AXIOM:
            return axiom()
        if self is LogstreamEndpointConfigurationDestinationType.S3:
            return s3()

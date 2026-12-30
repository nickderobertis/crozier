

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RepositoryErrorType(enum.StrEnum):
    """
    The type of error.
    """

    UNKNOWN = "UNKNOWN"
    NETWORK_ERROR = "NETWORK_ERROR"
    DNS_ERROR = "DNS_ERROR"
    CONNECTION_ERROR = "CONNECTION_ERROR"
    AUTHENTICATION_ERROR = "AUTHENTICATION_ERROR"
    AUTHORIZATION_ERROR = "AUTHORIZATION_ERROR"
    SERVER_ERROR = "SERVER_ERROR"
    QUOTA_EXCEEDED = "QUOTA_EXCEEDED"
    SERVICE_UNAVAILABLE = "SERVICE_UNAVAILABLE"
    CLIENT_ERROR = "CLIENT_ERROR"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        network_error: typing.Callable[[], T_Result],
        dns_error: typing.Callable[[], T_Result],
        connection_error: typing.Callable[[], T_Result],
        authentication_error: typing.Callable[[], T_Result],
        authorization_error: typing.Callable[[], T_Result],
        server_error: typing.Callable[[], T_Result],
        quota_exceeded: typing.Callable[[], T_Result],
        service_unavailable: typing.Callable[[], T_Result],
        client_error: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RepositoryErrorType.UNKNOWN:
            return unknown()
        if self is RepositoryErrorType.NETWORK_ERROR:
            return network_error()
        if self is RepositoryErrorType.DNS_ERROR:
            return dns_error()
        if self is RepositoryErrorType.CONNECTION_ERROR:
            return connection_error()
        if self is RepositoryErrorType.AUTHENTICATION_ERROR:
            return authentication_error()
        if self is RepositoryErrorType.AUTHORIZATION_ERROR:
            return authorization_error()
        if self is RepositoryErrorType.SERVER_ERROR:
            return server_error()
        if self is RepositoryErrorType.QUOTA_EXCEEDED:
            return quota_exceeded()
        if self is RepositoryErrorType.SERVICE_UNAVAILABLE:
            return service_unavailable()
        if self is RepositoryErrorType.CLIENT_ERROR:
            return client_error()

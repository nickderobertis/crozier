

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetSseConfigV1ScepProfilesRequestFolder(enum.StrEnum):
    SHARED = "Shared"
    MOBILE_USERS = "Mobile Users"
    REMOTE_NETWORKS = "Remote Networks"
    SERVICE_CONNECTIONS = "Service Connections"
    MOBILE_USERS_CONTAINER = "Mobile Users Container"
    MOBILE_USERS_EXPLICIT_PROXY = "Mobile Users Explicit Proxy"

    def visit(
        self,
        shared: typing.Callable[[], T_Result],
        mobile_users: typing.Callable[[], T_Result],
        remote_networks: typing.Callable[[], T_Result],
        service_connections: typing.Callable[[], T_Result],
        mobile_users_container: typing.Callable[[], T_Result],
        mobile_users_explicit_proxy: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetSseConfigV1ScepProfilesRequestFolder.SHARED:
            return shared()
        if self is GetSseConfigV1ScepProfilesRequestFolder.MOBILE_USERS:
            return mobile_users()
        if self is GetSseConfigV1ScepProfilesRequestFolder.REMOTE_NETWORKS:
            return remote_networks()
        if self is GetSseConfigV1ScepProfilesRequestFolder.SERVICE_CONNECTIONS:
            return service_connections()
        if self is GetSseConfigV1ScepProfilesRequestFolder.MOBILE_USERS_CONTAINER:
            return mobile_users_container()
        if self is GetSseConfigV1ScepProfilesRequestFolder.MOBILE_USERS_EXPLICIT_PROXY:
            return mobile_users_explicit_proxy()

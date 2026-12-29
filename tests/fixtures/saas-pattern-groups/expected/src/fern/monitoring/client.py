

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.action_context import ActionContext
from .raw_client import AsyncRawMonitoringClient, RawMonitoringClient
from .types.monitoring_auth_request_action import MonitoringAuthRequestAction
from .types.monitoring_auth_request_principal import MonitoringAuthRequestPrincipal
from .types.monitoring_auth_request_resource import MonitoringAuthRequestResource
from .types.monitoring_auth_response import MonitoringAuthResponse


OMIT = typing.cast(typing.Any, ...)


class MonitoringClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawMonitoringClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawMonitoringClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawMonitoringClient
        """
        return self._raw_client

    def ping(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Requires **read** permission

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            a string

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.monitoring.ping()
        """
        _response = self._raw_client.ping(request_options=request_options)
        return _response.data

    def config(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Requires **read** permission

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            a string

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.monitoring.config()
        """
        _response = self._raw_client.config(request_options=request_options)
        return _response.data

    def auth(
        self,
        *,
        principal: MonitoringAuthRequestPrincipal,
        action: MonitoringAuthRequestAction,
        context: ActionContext,
        resource: typing.Optional[MonitoringAuthRequestResource] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MonitoringAuthResponse:
        """
        Requires **auth** permission

        Parameters
        ----------
        principal : MonitoringAuthRequestPrincipal

        action : MonitoringAuthRequestAction

        context : ActionContext

        resource : typing.Optional[MonitoringAuthRequestResource]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MonitoringAuthResponse
            Success

        Examples
        --------
        from fern.monitoring import (
            MonitoringAuthRequestAction,
            MonitoringAuthRequestPrincipal,
        )

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.monitoring.auth(
            principal=MonitoringAuthRequestPrincipal(
                type="type",
                id="id",
            ),
            action=MonitoringAuthRequestAction(
                type="type",
                id="id",
            ),
            context={"key": "value"},
        )
        """
        _response = self._raw_client.auth(
            principal=principal, action=action, context=context, resource=resource, request_options=request_options
        )
        return _response.data


class AsyncMonitoringClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawMonitoringClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawMonitoringClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawMonitoringClient
        """
        return self._raw_client

    async def ping(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Requires **read** permission

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            a string

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.monitoring.ping()


        asyncio.run(main())
        """
        _response = await self._raw_client.ping(request_options=request_options)
        return _response.data

    async def config(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Requires **read** permission

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            a string

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.monitoring.config()


        asyncio.run(main())
        """
        _response = await self._raw_client.config(request_options=request_options)
        return _response.data

    async def auth(
        self,
        *,
        principal: MonitoringAuthRequestPrincipal,
        action: MonitoringAuthRequestAction,
        context: ActionContext,
        resource: typing.Optional[MonitoringAuthRequestResource] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MonitoringAuthResponse:
        """
        Requires **auth** permission

        Parameters
        ----------
        principal : MonitoringAuthRequestPrincipal

        action : MonitoringAuthRequestAction

        context : ActionContext

        resource : typing.Optional[MonitoringAuthRequestResource]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MonitoringAuthResponse
            Success

        Examples
        --------
        import asyncio

        from fern.monitoring import (
            MonitoringAuthRequestAction,
            MonitoringAuthRequestPrincipal,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.monitoring.auth(
                principal=MonitoringAuthRequestPrincipal(
                    type="type",
                    id="id",
                ),
                action=MonitoringAuthRequestAction(
                    type="type",
                    id="id",
                ),
                context={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.auth(
            principal=principal, action=action, context=context, resource=resource, request_options=request_options
        )
        return _response.data

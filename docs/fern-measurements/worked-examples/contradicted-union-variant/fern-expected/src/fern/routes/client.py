

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.route_state import RouteState
from .raw_client import AsyncRawRoutesClient, RawRoutesClient


OMIT = typing.cast(typing.Any, ...)


class RoutesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawRoutesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawRoutesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawRoutesClient
        """
        return self._raw_client

    def create_route(
        self, *, name: str, desired_state: RouteState, request_options: typing.Optional[RequestOptions] = None
    ) -> bool:
        """
        Parameters
        ----------
        name : str

        desired_state : RouteState

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        bool
            Created.

        Examples
        --------
        from fern import (
            Backend,
            FernApi,
            Ingress,
            StreamRouteState,
            StreamRouteStateRouteType,
        )

        client = FernApi()
        client.routes.create_route(
            name="lanes",
            desired_state=StreamRouteState(
                route_type=StreamRouteStateRouteType.STREAM,
                ingress=Ingress(
                    path="/api/lanes/",
                ),
                backend=Backend(
                    pool="first",
                ),
            ),
        )
        """
        _response = self._raw_client.create_route(
            name=name, desired_state=desired_state, request_options=request_options
        )
        return _response.data


class AsyncRoutesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawRoutesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawRoutesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawRoutesClient
        """
        return self._raw_client

    async def create_route(
        self, *, name: str, desired_state: RouteState, request_options: typing.Optional[RequestOptions] = None
    ) -> bool:
        """
        Parameters
        ----------
        name : str

        desired_state : RouteState

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        bool
            Created.

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            Backend,
            Ingress,
            StreamRouteState,
            StreamRouteStateRouteType,
        )

        client = AsyncFernApi()


        async def main() -> None:
            await client.routes.create_route(
                name="lanes",
                desired_state=StreamRouteState(
                    route_type=StreamRouteStateRouteType.STREAM,
                    ingress=Ingress(
                        path="/api/lanes/",
                    ),
                    backend=Backend(
                        pool="first",
                    ),
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_route(
            name=name, desired_state=desired_state, request_options=request_options
        )
        return _response.data

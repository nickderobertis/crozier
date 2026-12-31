

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.cluster_controller_list_response import ClusterControllerListResponse
from ..types.cluster_controller_response import ClusterControllerResponse
from .raw_client import AsyncRawClusterClient, RawClusterClient


OMIT = typing.cast(typing.Any, ...)


class ClusterClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawClusterClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawClusterClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawClusterClient
        """
        return self._raw_client

    def list_cluster_controllers(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ClusterControllerListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ClusterControllerListResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.cluster.list_cluster_controllers()
        """
        _response = self._raw_client.list_cluster_controllers(request_options=request_options)
        return _response.data

    def get_cluster_controller(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ClusterControllerResponse:
        """
        Parameters
        ----------
        uuid_ : str
            Cluster controller UUID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ClusterControllerResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.cluster.get_cluster_controller(
            uuid_="uuid",
        )
        """
        _response = self._raw_client.get_cluster_controller(uuid_, request_options=request_options)
        return _response.data

    def delete_cluster_controller(self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        uuid_ : str
            Cluster controller UUID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.cluster.delete_cluster_controller(
            uuid_="uuid",
        )
        """
        _response = self._raw_client.delete_cluster_controller(uuid_, request_options=request_options)
        return _response.data

    def update_cluster_controller(
        self, uuid_: str, *, host: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> ClusterControllerResponse:
        """
        Parameters
        ----------
        uuid_ : str
            Cluster controller UUID

        host : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ClusterControllerResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.cluster.update_cluster_controller(
            uuid_="uuid",
        )
        """
        _response = self._raw_client.update_cluster_controller(uuid_, host=host, request_options=request_options)
        return _response.data


class AsyncClusterClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawClusterClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawClusterClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawClusterClient
        """
        return self._raw_client

    async def list_cluster_controllers(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ClusterControllerListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ClusterControllerListResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.cluster.list_cluster_controllers()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_cluster_controllers(request_options=request_options)
        return _response.data

    async def get_cluster_controller(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ClusterControllerResponse:
        """
        Parameters
        ----------
        uuid_ : str
            Cluster controller UUID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ClusterControllerResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.cluster.get_cluster_controller(
                uuid_="uuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_cluster_controller(uuid_, request_options=request_options)
        return _response.data

    async def delete_cluster_controller(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        uuid_ : str
            Cluster controller UUID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.cluster.delete_cluster_controller(
                uuid_="uuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_cluster_controller(uuid_, request_options=request_options)
        return _response.data

    async def update_cluster_controller(
        self, uuid_: str, *, host: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> ClusterControllerResponse:
        """
        Parameters
        ----------
        uuid_ : str
            Cluster controller UUID

        host : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ClusterControllerResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.cluster.update_cluster_controller(
                uuid_="uuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_cluster_controller(uuid_, host=host, request_options=request_options)
        return _response.data

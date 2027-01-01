

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.dashboard import Dashboard
from ..types.dashboard_list import DashboardList
from ..types.dashboard_share_result import DashboardShareResult
from ..types.success import Success
from .raw_client import AsyncRawDashboardsClient, RawDashboardsClient


OMIT = typing.cast(typing.Any, ...)


class DashboardsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDashboardsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDashboardsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDashboardsClient
        """
        return self._raw_client

    def get_dashboards(self, *, request_options: typing.Optional[RequestOptions] = None) -> DashboardList:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DashboardList
            Configured dashboards

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.dashboards.get_dashboards()
        """
        _response = self._raw_client.get_dashboards(request_options=request_options)
        return _response.data

    def post_dashboards(
        self,
        *,
        name: str,
        layout_json: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Dashboard:
        """
        Parameters
        ----------
        name : str

        layout_json : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Dashboard
            Created dashboard

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.dashboards.post_dashboards(
            name="name",
        )
        """
        _response = self._raw_client.post_dashboards(
            name=name, layout_json=layout_json, request_options=request_options
        )
        return _response.data

    def get_dashboards_by_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Dashboard:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Dashboard
            Dashboard

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.dashboards.get_dashboards_by_id(
            id="id",
        )
        """
        _response = self._raw_client.get_dashboards_by_id(id, request_options=request_options)
        return _response.data

    def put_dashboards_by_id(
        self,
        id: str,
        *,
        name: typing.Optional[str] = OMIT,
        layout_json: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Dashboard:
        """
        Parameters
        ----------
        id : str

        name : typing.Optional[str]

        layout_json : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Dashboard
            Updated dashboard

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.dashboards.put_dashboards_by_id(
            id="id",
        )
        """
        _response = self._raw_client.put_dashboards_by_id(
            id, name=name, layout_json=layout_json, request_options=request_options
        )
        return _response.data

    def delete_dashboards_by_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Success:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Success
            Dashboard deleted

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.dashboards.delete_dashboards_by_id(
            id="id",
        )
        """
        _response = self._raw_client.delete_dashboards_by_id(id, request_options=request_options)
        return _response.data

    def post_dashboards_by_id_share(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DashboardShareResult:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DashboardShareResult
            Generated share token

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.dashboards.post_dashboards_by_id_share(
            id="id",
        )
        """
        _response = self._raw_client.post_dashboards_by_id_share(id, request_options=request_options)
        return _response.data

    def delete_dashboards_by_id_share(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Success:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Success
            Sharing disabled

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.dashboards.delete_dashboards_by_id_share(
            id="id",
        )
        """
        _response = self._raw_client.delete_dashboards_by_id_share(id, request_options=request_options)
        return _response.data


class AsyncDashboardsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDashboardsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDashboardsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDashboardsClient
        """
        return self._raw_client

    async def get_dashboards(self, *, request_options: typing.Optional[RequestOptions] = None) -> DashboardList:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DashboardList
            Configured dashboards

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.dashboards.get_dashboards()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_dashboards(request_options=request_options)
        return _response.data

    async def post_dashboards(
        self,
        *,
        name: str,
        layout_json: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Dashboard:
        """
        Parameters
        ----------
        name : str

        layout_json : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Dashboard
            Created dashboard

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.dashboards.post_dashboards(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_dashboards(
            name=name, layout_json=layout_json, request_options=request_options
        )
        return _response.data

    async def get_dashboards_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Dashboard:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Dashboard
            Dashboard

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.dashboards.get_dashboards_by_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_dashboards_by_id(id, request_options=request_options)
        return _response.data

    async def put_dashboards_by_id(
        self,
        id: str,
        *,
        name: typing.Optional[str] = OMIT,
        layout_json: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Dashboard:
        """
        Parameters
        ----------
        id : str

        name : typing.Optional[str]

        layout_json : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Dashboard
            Updated dashboard

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.dashboards.put_dashboards_by_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_dashboards_by_id(
            id, name=name, layout_json=layout_json, request_options=request_options
        )
        return _response.data

    async def delete_dashboards_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Success:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Success
            Dashboard deleted

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.dashboards.delete_dashboards_by_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_dashboards_by_id(id, request_options=request_options)
        return _response.data

    async def post_dashboards_by_id_share(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DashboardShareResult:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DashboardShareResult
            Generated share token

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.dashboards.post_dashboards_by_id_share(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_dashboards_by_id_share(id, request_options=request_options)
        return _response.data

    async def delete_dashboards_by_id_share(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Success:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Success
            Sharing disabled

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.dashboards.delete_dashboards_by_id_share(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_dashboards_by_id_share(id, request_options=request_options)
        return _response.data

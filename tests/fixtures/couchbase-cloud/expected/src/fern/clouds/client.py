

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.cloud import Cloud
from ..types.list_clouds_response import ListCloudsResponse
from .raw_client import AsyncRawCloudsClient, RawCloudsClient


class CloudsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCloudsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCloudsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCloudsClient
        """
        return self._raw_client

    def list(
        self,
        *,
        page: typing.Optional[int] = None,
        per_page: typing.Optional[int] = None,
        sort_by: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListCloudsResponse:
        """
        Returns a paginated list of clouds created by the tenant

        Parameters
        ----------
        page : typing.Optional[int]
            Sets how many results you would like to have on each page

        per_page : typing.Optional[int]
            Sets what page you would like to view

        sort_by : typing.Optional[str]
            Sets order of how you would like to sort results and also the key you would like to order by

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListCloudsResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.clouds.list(
            sort_by="name.desc",
        )
        """
        _response = self._raw_client.list(
            page=page, per_page=per_page, sort_by=sort_by, request_options=request_options
        )
        return _response.data

    def show(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Cloud:
        """
        Returns a single cloud by the ID

        Parameters
        ----------
        id : str
            Cloud IDA

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Cloud
            On success returns a Cloud details.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.clouds.show(
            id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
        )
        """
        _response = self._raw_client.show(id, request_options=request_options)
        return _response.data


class AsyncCloudsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCloudsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCloudsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCloudsClient
        """
        return self._raw_client

    async def list(
        self,
        *,
        page: typing.Optional[int] = None,
        per_page: typing.Optional[int] = None,
        sort_by: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListCloudsResponse:
        """
        Returns a paginated list of clouds created by the tenant

        Parameters
        ----------
        page : typing.Optional[int]
            Sets how many results you would like to have on each page

        per_page : typing.Optional[int]
            Sets what page you would like to view

        sort_by : typing.Optional[str]
            Sets order of how you would like to sort results and also the key you would like to order by

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListCloudsResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.clouds.list(
                sort_by="name.desc",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list(
            page=page, per_page=per_page, sort_by=sort_by, request_options=request_options
        )
        return _response.data

    async def show(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Cloud:
        """
        Returns a single cloud by the ID

        Parameters
        ----------
        id : str
            Cloud IDA

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Cloud
            On success returns a Cloud details.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.clouds.show(
                id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.show(id, request_options=request_options)
        return _response.data

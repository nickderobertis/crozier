

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.api_response_list_mission import ApiResponseListMission
from ..types.api_response_set_cop_hierarchy_node import ApiResponseSetCopHierarchyNode
from .raw_client import AsyncRawCopViewApiClient, RawCopViewApiClient


class CopViewApiClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCopViewApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCopViewApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCopViewApiClient
        """
        return self._raw_client

    def get_all_cop_missions(
        self,
        *,
        path: typing.Optional[str] = None,
        offset: typing.Optional[int] = None,
        size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseListMission:
        """
        Parameters
        ----------
        path : typing.Optional[str]

        offset : typing.Optional[int]

        size : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListMission
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.cop_view_api.get_all_cop_missions()
        """
        _response = self._raw_client.get_all_cop_missions(
            path=path, offset=offset, size=size, request_options=request_options
        )
        return _response.data

    def get_hierarchy(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseSetCopHierarchyNode:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseSetCopHierarchyNode
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.cop_view_api.get_hierarchy()
        """
        _response = self._raw_client.get_hierarchy(request_options=request_options)
        return _response.data


class AsyncCopViewApiClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCopViewApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCopViewApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCopViewApiClient
        """
        return self._raw_client

    async def get_all_cop_missions(
        self,
        *,
        path: typing.Optional[str] = None,
        offset: typing.Optional[int] = None,
        size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseListMission:
        """
        Parameters
        ----------
        path : typing.Optional[str]

        offset : typing.Optional[int]

        size : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListMission
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.cop_view_api.get_all_cop_missions()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_cop_missions(
            path=path, offset=offset, size=size, request_options=request_options
        )
        return _response.data

    async def get_hierarchy(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseSetCopHierarchyNode:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseSetCopHierarchyNode
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.cop_view_api.get_hierarchy()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_hierarchy(request_options=request_options)
        return _response.data

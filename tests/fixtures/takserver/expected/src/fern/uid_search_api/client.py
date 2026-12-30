

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.api_response_list_uid_result import ApiResponseListUidResult
from .raw_client import AsyncRawUidSearchApiClient, RawUidSearchApiClient


class UidSearchApiClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawUidSearchApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawUidSearchApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawUidSearchApiClient
        """
        return self._raw_client

    def get_uid_results(
        self, *, start_date: str, end_date: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseListUidResult:
        """
        Parameters
        ----------
        start_date : str

        end_date : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListUidResult
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.uid_search_api.get_uid_results(
            start_date="startDate",
            end_date="endDate",
        )
        """
        _response = self._raw_client.get_uid_results(
            start_date=start_date, end_date=end_date, request_options=request_options
        )
        return _response.data


class AsyncUidSearchApiClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawUidSearchApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawUidSearchApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawUidSearchApiClient
        """
        return self._raw_client

    async def get_uid_results(
        self, *, start_date: str, end_date: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseListUidResult:
        """
        Parameters
        ----------
        start_date : str

        end_date : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListUidResult
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.uid_search_api.get_uid_results(
                start_date="startDate",
                end_date="endDate",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_uid_results(
            start_date=start_date, end_date=end_date, request_options=request_options
        )
        return _response.data



import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.claim_result import ClaimResult
from ..types.claim_result_list_response import ClaimResultListResponse
from .raw_client import AsyncRawClaimResultsClient, RawClaimResultsClient


class ClaimResultsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawClaimResultsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawClaimResultsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawClaimResultsClient
        """
        return self._raw_client

    def list_claim_results(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ClaimResultListResponse:
        """
        Parameters
        ----------
        id : str
            Claim ID (ULID)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ClaimResultListResponse
            List of claim results

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.claim_results.list_claim_results(
            id="id",
        )
        """
        _response = self._raw_client.list_claim_results(id, request_options=request_options)
        return _response.data

    def get_claim_result(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> ClaimResult:
        """
        Parameters
        ----------
        id : str
            Result ID (ULID)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ClaimResult
            Claim result details

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.claim_results.get_claim_result(
            id="id",
        )
        """
        _response = self._raw_client.get_claim_result(id, request_options=request_options)
        return _response.data


class AsyncClaimResultsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawClaimResultsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawClaimResultsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawClaimResultsClient
        """
        return self._raw_client

    async def list_claim_results(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ClaimResultListResponse:
        """
        Parameters
        ----------
        id : str
            Claim ID (ULID)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ClaimResultListResponse
            List of claim results

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.claim_results.list_claim_results(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_claim_results(id, request_options=request_options)
        return _response.data

    async def get_claim_result(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ClaimResult:
        """
        Parameters
        ----------
        id : str
            Result ID (ULID)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ClaimResult
            Claim result details

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.claim_results.get_claim_result(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_claim_result(id, request_options=request_options)
        return _response.data

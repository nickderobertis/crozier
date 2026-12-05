

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawBallotsClient, RawBallotsClient


OMIT = typing.cast(typing.Any, ...)


class BallotsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawBallotsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawBallotsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawBallotsClient
        """
        return self._raw_client

    def approve_ballot(
        self,
        *,
        signer_id: str,
        ballot_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> bool:
        """
        Parameters
        ----------
        signer_id : str

        ballot_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        bool
            Approved.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.ballots.approve_ballot(
            signer_id="signer_id",
        )
        """
        _response = self._raw_client.approve_ballot(
            signer_id=signer_id, ballot_id=ballot_id, request_options=request_options
        )
        return _response.data


class AsyncBallotsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawBallotsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawBallotsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawBallotsClient
        """
        return self._raw_client

    async def approve_ballot(
        self,
        *,
        signer_id: str,
        ballot_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> bool:
        """
        Parameters
        ----------
        signer_id : str

        ballot_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        bool
            Approved.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.ballots.approve_ballot(
                signer_id="signer_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.approve_ballot(
            signer_id=signer_id, ballot_id=ballot_id, request_options=request_options
        )
        return _response.data

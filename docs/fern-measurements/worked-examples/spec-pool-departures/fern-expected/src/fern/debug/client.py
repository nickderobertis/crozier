

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.proof import Proof
from .raw_client import AsyncRawDebugClient, RawDebugClient


OMIT = typing.cast(typing.Any, ...)


class DebugClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDebugClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDebugClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDebugClient
        """
        return self._raw_client

    def validate_tx(
        self,
        *,
        fee: int,
        proofs: typing.Sequence[Proof],
        memo: typing.Optional[str] = OMIT,
        sender: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        fee : int

        proofs : typing.Sequence[Proof]

        memo : typing.Optional[str]

        sender : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.debug.validate_tx(
            fee=100,
            proofs=["proofs"],
        )
        """
        _response = self._raw_client.validate_tx(
            fee=fee, proofs=proofs, memo=memo, sender=sender, request_options=request_options
        )
        return _response.data


class AsyncDebugClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDebugClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDebugClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDebugClient
        """
        return self._raw_client

    async def validate_tx(
        self,
        *,
        fee: int,
        proofs: typing.Sequence[Proof],
        memo: typing.Optional[str] = OMIT,
        sender: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        fee : int

        proofs : typing.Sequence[Proof]

        memo : typing.Optional[str]

        sender : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.debug.validate_tx(
                fee=100,
                proofs=["proofs"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.validate_tx(
            fee=fee, proofs=proofs, memo=memo, sender=sender, request_options=request_options
        )
        return _response.data



import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.did_resolution_result import DidResolutionResult
from .raw_client import AsyncRawDidClient, RawDidClient


class DidClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDidClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDidClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDidClient
        """
        return self._raw_client

    def get_did(self, did_ref: str, *, request_options: typing.Optional[RequestOptions] = None) -> DidResolutionResult:
        """
        Resolve Prism DID to a W3C DID document representation.
        The response can be the [DID resolution result](https://w3c-ccg.github.io/did-resolution/#did-resolution-result)
        or [DID document representation](https://www.w3.org/TR/did-core/#representations) depending on the `Accept` request header.
        The response is implemented according to [resolver HTTP binding](https://w3c-ccg.github.io/did-resolution/#bindings-https) in the DID resolution spec.

        Parameters
        ----------
        did_ref : str
            Prism DID according to [the Prism DID method syntax](https://github.com/input-output-hk/prism-did-method-spec/blob/main/w3c-spec/PRISM-method.md#prism-did-method-syntax)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DidResolutionResult
            The resolution result or W3C DID document representation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.did.get_did(
            did_ref="did:prism:4a5b5cf0a513e83b598bbea25cd6196746747f361a73ef77068268bc9bd732ff",
        )
        """
        _response = self._raw_client.get_did(did_ref, request_options=request_options)
        return _response.data


class AsyncDidClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDidClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDidClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDidClient
        """
        return self._raw_client

    async def get_did(
        self, did_ref: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DidResolutionResult:
        """
        Resolve Prism DID to a W3C DID document representation.
        The response can be the [DID resolution result](https://w3c-ccg.github.io/did-resolution/#did-resolution-result)
        or [DID document representation](https://www.w3.org/TR/did-core/#representations) depending on the `Accept` request header.
        The response is implemented according to [resolver HTTP binding](https://w3c-ccg.github.io/did-resolution/#bindings-https) in the DID resolution spec.

        Parameters
        ----------
        did_ref : str
            Prism DID according to [the Prism DID method syntax](https://github.com/input-output-hk/prism-did-method-spec/blob/main/w3c-spec/PRISM-method.md#prism-did-method-syntax)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DidResolutionResult
            The resolution result or W3C DID document representation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.did.get_did(
                did_ref="did:prism:4a5b5cf0a513e83b598bbea25cd6196746747f361a73ef77068268bc9bd732ff",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_did(did_ref, request_options=request_options)
        return _response.data

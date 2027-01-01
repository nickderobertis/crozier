

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.api_response import ApiResponse
from ..types.dfsp_state_status import DfspStateStatus
from .raw_client import AsyncRawStatesClient, RawStatesClient


OMIT = typing.cast(typing.Any, ...)


class StatesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawStatesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawStatesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawStatesClient
        """
        return self._raw_client

    def upload_dfsp_states_status(
        self,
        dfsp_id: str,
        *,
        peer_jws: typing.Optional[DfspStateStatus] = OMIT,
        dfsp_jws: typing.Optional[DfspStateStatus] = OMIT,
        dfsp_ca: typing.Optional[DfspStateStatus] = OMIT,
        dfsp_server_cert: typing.Optional[DfspStateStatus] = OMIT,
        dfsp_client_cert: typing.Optional[DfspStateStatus] = OMIT,
        hub_ca: typing.Optional[DfspStateStatus] = OMIT,
        hub_cert: typing.Optional[DfspStateStatus] = OMIT,
        hub_client_cert: typing.Optional[DfspStateStatus] = OMIT,
        endpoint_config: typing.Optional[DfspStateStatus] = OMIT,
        upload_peer_jws: typing.Optional[DfspStateStatus] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponse:
        """
        Upload status of DFSP states

        Parameters
        ----------
        dfsp_id : str
            DFSP id

        peer_jws : typing.Optional[DfspStateStatus]

        dfsp_jws : typing.Optional[DfspStateStatus]

        dfsp_ca : typing.Optional[DfspStateStatus]

        dfsp_server_cert : typing.Optional[DfspStateStatus]

        dfsp_client_cert : typing.Optional[DfspStateStatus]

        hub_ca : typing.Optional[DfspStateStatus]

        hub_cert : typing.Optional[DfspStateStatus]

        hub_client_cert : typing.Optional[DfspStateStatus]

        endpoint_config : typing.Optional[DfspStateStatus]

        upload_peer_jws : typing.Optional[DfspStateStatus]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponse
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.states.upload_dfsp_states_status(
            dfsp_id="dfspId",
        )
        """
        _response = self._raw_client.upload_dfsp_states_status(
            dfsp_id,
            peer_jws=peer_jws,
            dfsp_jws=dfsp_jws,
            dfsp_ca=dfsp_ca,
            dfsp_server_cert=dfsp_server_cert,
            dfsp_client_cert=dfsp_client_cert,
            hub_ca=hub_ca,
            hub_cert=hub_cert,
            hub_client_cert=hub_client_cert,
            endpoint_config=endpoint_config,
            upload_peer_jws=upload_peer_jws,
            request_options=request_options,
        )
        return _response.data


class AsyncStatesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawStatesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawStatesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawStatesClient
        """
        return self._raw_client

    async def upload_dfsp_states_status(
        self,
        dfsp_id: str,
        *,
        peer_jws: typing.Optional[DfspStateStatus] = OMIT,
        dfsp_jws: typing.Optional[DfspStateStatus] = OMIT,
        dfsp_ca: typing.Optional[DfspStateStatus] = OMIT,
        dfsp_server_cert: typing.Optional[DfspStateStatus] = OMIT,
        dfsp_client_cert: typing.Optional[DfspStateStatus] = OMIT,
        hub_ca: typing.Optional[DfspStateStatus] = OMIT,
        hub_cert: typing.Optional[DfspStateStatus] = OMIT,
        hub_client_cert: typing.Optional[DfspStateStatus] = OMIT,
        endpoint_config: typing.Optional[DfspStateStatus] = OMIT,
        upload_peer_jws: typing.Optional[DfspStateStatus] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponse:
        """
        Upload status of DFSP states

        Parameters
        ----------
        dfsp_id : str
            DFSP id

        peer_jws : typing.Optional[DfspStateStatus]

        dfsp_jws : typing.Optional[DfspStateStatus]

        dfsp_ca : typing.Optional[DfspStateStatus]

        dfsp_server_cert : typing.Optional[DfspStateStatus]

        dfsp_client_cert : typing.Optional[DfspStateStatus]

        hub_ca : typing.Optional[DfspStateStatus]

        hub_cert : typing.Optional[DfspStateStatus]

        hub_client_cert : typing.Optional[DfspStateStatus]

        endpoint_config : typing.Optional[DfspStateStatus]

        upload_peer_jws : typing.Optional[DfspStateStatus]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponse
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.states.upload_dfsp_states_status(
                dfsp_id="dfspId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.upload_dfsp_states_status(
            dfsp_id,
            peer_jws=peer_jws,
            dfsp_jws=dfsp_jws,
            dfsp_ca=dfsp_ca,
            dfsp_server_cert=dfsp_server_cert,
            dfsp_client_cert=dfsp_client_cert,
            hub_ca=hub_ca,
            hub_cert=hub_cert,
            hub_client_cert=hub_client_cert,
            endpoint_config=endpoint_config,
            upload_peer_jws=upload_peer_jws,
            request_options=request_options,
        )
        return _response.data

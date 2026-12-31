

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.status_history_entry import StatusHistoryEntry
from .raw_client import AsyncRawStatusHistoryClient, RawStatusHistoryClient


class StatusHistoryClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawStatusHistoryClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawStatusHistoryClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawStatusHistoryClient
        """
        return self._raw_client

    def list4(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[StatusHistoryEntry]:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[StatusHistoryEntry]
            Successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.status_history.list4(
            municipality_id="municipalityId",
            namespace="namespace",
            errand_id="errandId",
        )
        """
        _response = self._raw_client.list4(municipality_id, namespace, errand_id, request_options=request_options)
        return _response.data


class AsyncStatusHistoryClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawStatusHistoryClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawStatusHistoryClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawStatusHistoryClient
        """
        return self._raw_client

    async def list4(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[StatusHistoryEntry]:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[StatusHistoryEntry]
            Successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.status_history.list4(
                municipality_id="municipalityId",
                namespace="namespace",
                errand_id="errandId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list4(municipality_id, namespace, errand_id, request_options=request_options)
        return _response.data

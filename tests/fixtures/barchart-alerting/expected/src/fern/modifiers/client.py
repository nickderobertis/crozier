

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawModifiersClient, RawModifiersClient
from .types.get_alert_modifiers_response_item import GetAlertModifiersResponseItem


class ModifiersClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawModifiersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawModifiersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawModifiersClient
        """
        return self._raw_client

    def retrieve_modifiers(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[GetAlertModifiersResponseItem]:
        """
        Retrieves a list of modifiers (for use in conjunction with properties).

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GetAlertModifiersResponseItem]
            A JSON document containing an array of modifiers, conforming to the modifier schema.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.modifiers.retrieve_modifiers()
        """
        _response = self._raw_client.retrieve_modifiers(request_options=request_options)
        return _response.data


class AsyncModifiersClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawModifiersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawModifiersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawModifiersClient
        """
        return self._raw_client

    async def retrieve_modifiers(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[GetAlertModifiersResponseItem]:
        """
        Retrieves a list of modifiers (for use in conjunction with properties).

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GetAlertModifiersResponseItem]
            A JSON document containing an array of modifiers, conforming to the modifier schema.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.modifiers.retrieve_modifiers()


        asyncio.run(main())
        """
        _response = await self._raw_client.retrieve_modifiers(request_options=request_options)
        return _response.data

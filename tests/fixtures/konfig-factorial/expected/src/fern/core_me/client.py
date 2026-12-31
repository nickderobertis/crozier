

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawCoreMeClient, RawCoreMeClient


class CoreMeClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCoreMeClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCoreMeClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCoreMeClient
        """
        return self._raw_client

    def get_information_about_current_user(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        After token grant, get information of the token holder

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_me.get_information_about_current_user()
        """
        _response = self._raw_client.get_information_about_current_user(request_options=request_options)
        return _response.data


class AsyncCoreMeClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCoreMeClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCoreMeClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCoreMeClient
        """
        return self._raw_client

    async def get_information_about_current_user(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        After token grant, get information of the token holder

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.core_me.get_information_about_current_user()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_information_about_current_user(request_options=request_options)
        return _response.data

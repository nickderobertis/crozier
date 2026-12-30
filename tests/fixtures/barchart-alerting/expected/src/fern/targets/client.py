

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.property import Property
from ..types.target import Target
from .raw_client import AsyncRawTargetsClient, RawTargetsClient


class TargetsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTargetsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTargetsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTargetsClient
        """
        return self._raw_client

    def retrieve_targets(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[Target]:
        """
        Retrieves a list of valid targets.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Target]
            A JSON document containing an array of targets, conforming to the target schema.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.targets.retrieve_targets()
        """
        _response = self._raw_client.retrieve_targets(request_options=request_options)
        return _response.data

    def retrieve_properties(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[Property]:
        """
        Retrieves a list of valid properties (of targets).

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Property]
            A JSON document containing an array of properties, conforming to the property schema.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.targets.retrieve_properties()
        """
        _response = self._raw_client.retrieve_properties(request_options=request_options)
        return _response.data


class AsyncTargetsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTargetsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTargetsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTargetsClient
        """
        return self._raw_client

    async def retrieve_targets(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[Target]:
        """
        Retrieves a list of valid targets.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Target]
            A JSON document containing an array of targets, conforming to the target schema.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.targets.retrieve_targets()


        asyncio.run(main())
        """
        _response = await self._raw_client.retrieve_targets(request_options=request_options)
        return _response.data

    async def retrieve_properties(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Property]:
        """
        Retrieves a list of valid properties (of targets).

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Property]
            A JSON document containing an array of properties, conforming to the property schema.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.targets.retrieve_properties()


        asyncio.run(main())
        """
        _response = await self._raw_client.retrieve_properties(request_options=request_options)
        return _response.data

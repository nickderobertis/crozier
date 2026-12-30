

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawValetudoEventsClient, RawValetudoEventsClient
from .types.put_api_v2events_id_interact_request_interaction import PutApiV2EventsIdInteractRequestInteraction


OMIT = typing.cast(typing.Any, ...)


class ValetudoEventsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawValetudoEventsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawValetudoEventsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawValetudoEventsClient
        """
        return self._raw_client

    def get_all_valetudo_events_that_are_currently_stored(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[typing.Dict[str, typing.Any]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[typing.Dict[str, typing.Any]]
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.valetudo_events.get_all_valetudo_events_that_are_currently_stored()
        """
        _response = self._raw_client.get_all_valetudo_events_that_are_currently_stored(request_options=request_options)
        return _response.data

    def get_valetudo_event_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        id : str
            ValetudoEvent ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.valetudo_events.get_valetudo_event_by_id(
            id="id",
        )
        """
        _response = self._raw_client.get_valetudo_event_by_id(id, request_options=request_options)
        return _response.data

    def interact_with_a_valetudo_event(
        self,
        id: str,
        *,
        interaction: typing.Optional[PutApiV2EventsIdInteractRequestInteraction] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        id : str
            ValetudoEvent ID

        interaction : typing.Optional[PutApiV2EventsIdInteractRequestInteraction]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.valetudo_events.interact_with_a_valetudo_event(
            id="id",
        )
        """
        _response = self._raw_client.interact_with_a_valetudo_event(
            id, interaction=interaction, request_options=request_options
        )
        return _response.data


class AsyncValetudoEventsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawValetudoEventsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawValetudoEventsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawValetudoEventsClient
        """
        return self._raw_client

    async def get_all_valetudo_events_that_are_currently_stored(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[typing.Dict[str, typing.Any]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[typing.Dict[str, typing.Any]]
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.valetudo_events.get_all_valetudo_events_that_are_currently_stored()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_valetudo_events_that_are_currently_stored(
            request_options=request_options
        )
        return _response.data

    async def get_valetudo_event_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        id : str
            ValetudoEvent ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.valetudo_events.get_valetudo_event_by_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_valetudo_event_by_id(id, request_options=request_options)
        return _response.data

    async def interact_with_a_valetudo_event(
        self,
        id: str,
        *,
        interaction: typing.Optional[PutApiV2EventsIdInteractRequestInteraction] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        id : str
            ValetudoEvent ID

        interaction : typing.Optional[PutApiV2EventsIdInteractRequestInteraction]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.valetudo_events.interact_with_a_valetudo_event(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.interact_with_a_valetudo_event(
            id, interaction=interaction, request_options=request_options
        )
        return _response.data

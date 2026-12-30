

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.lamp import Lamp
from ..types.receipt import Receipt
from .raw_client import AsyncRawLampsClient, RawLampsClient


OMIT = typing.cast(typing.Any, ...)


class LampsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawLampsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawLampsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawLampsClient
        """
        return self._raw_client

    def check_lamps(
        self, *, request: typing.Sequence[Lamp], request_options: typing.Optional[RequestOptions] = None
    ) -> Receipt:
        """
        Parameters
        ----------
        request : typing.Sequence[Lamp]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Receipt
            Done.

        Examples
        --------
        from fern import FernApi, Lamp

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.lamps.check_lamps(
            request=[
                Lamp(
                    colour="colour",
                )
            ],
        )
        """
        _response = self._raw_client.check_lamps(request=request, request_options=request_options)
        return _response.data

    def replace_anything(
        self, *, request: typing.Sequence[typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> Receipt:
        """
        Parameters
        ----------
        request : typing.Sequence[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Receipt
            Done.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.lamps.replace_anything(
            request=[],
        )
        """
        _response = self._raw_client.replace_anything(request=request, request_options=request_options)
        return _response.data

    def update_lamp(
        self,
        lamp_id: str,
        *,
        colour: str,
        size: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Receipt:
        """
        Parameters
        ----------
        lamp_id : str

        colour : str

        size : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Receipt
            Done.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.lamps.update_lamp(
            lamp_id="lampId",
            colour="colour",
        )
        """
        _response = self._raw_client.update_lamp(lamp_id, colour=colour, size=size, request_options=request_options)
        return _response.data

    def note_lamp(
        self,
        lamp_id: str,
        *,
        note: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        colour: typing.Optional[str] = OMIT,
        size: typing.Optional[int] = OMIT,
        links: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Receipt:
        """
        Parameters
        ----------
        lamp_id : str

        note : typing.Optional[str]

        id : typing.Optional[str]

        colour : typing.Optional[str]

        size : typing.Optional[int]

        links : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Receipt
            Done.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.lamps.note_lamp(
            lamp_id="lampId",
        )
        """
        _response = self._raw_client.note_lamp(
            lamp_id, note=note, id=id, colour=colour, size=size, links=links, request_options=request_options
        )
        return _response.data


class AsyncLampsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawLampsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawLampsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawLampsClient
        """
        return self._raw_client

    async def check_lamps(
        self, *, request: typing.Sequence[Lamp], request_options: typing.Optional[RequestOptions] = None
    ) -> Receipt:
        """
        Parameters
        ----------
        request : typing.Sequence[Lamp]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Receipt
            Done.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, Lamp

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.lamps.check_lamps(
                request=[
                    Lamp(
                        colour="colour",
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.check_lamps(request=request, request_options=request_options)
        return _response.data

    async def replace_anything(
        self, *, request: typing.Sequence[typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> Receipt:
        """
        Parameters
        ----------
        request : typing.Sequence[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Receipt
            Done.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.lamps.replace_anything(
                request=[],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.replace_anything(request=request, request_options=request_options)
        return _response.data

    async def update_lamp(
        self,
        lamp_id: str,
        *,
        colour: str,
        size: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Receipt:
        """
        Parameters
        ----------
        lamp_id : str

        colour : str

        size : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Receipt
            Done.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.lamps.update_lamp(
                lamp_id="lampId",
                colour="colour",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_lamp(
            lamp_id, colour=colour, size=size, request_options=request_options
        )
        return _response.data

    async def note_lamp(
        self,
        lamp_id: str,
        *,
        note: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        colour: typing.Optional[str] = OMIT,
        size: typing.Optional[int] = OMIT,
        links: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Receipt:
        """
        Parameters
        ----------
        lamp_id : str

        note : typing.Optional[str]

        id : typing.Optional[str]

        colour : typing.Optional[str]

        size : typing.Optional[int]

        links : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Receipt
            Done.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.lamps.note_lamp(
                lamp_id="lampId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.note_lamp(
            lamp_id, note=note, id=id, colour=colour, size=size, links=links, request_options=request_options
        )
        return _response.data

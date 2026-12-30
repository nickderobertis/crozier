

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.action_response import ActionResponse
from .raw_client import AsyncRawMoodsClient, RawMoodsClient


OMIT = typing.cast(typing.Any, ...)


class MoodsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawMoodsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawMoodsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawMoodsClient
        """
        return self._raw_client

    def create_mood(
        self,
        home_id: str,
        *,
        name: str,
        device_ids: typing.Sequence[str],
        mood_id: typing.Optional[str] = OMIT,
        icon: typing.Optional[str] = OMIT,
        room_id: typing.Optional[str] = OMIT,
        group_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ActionResponse:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        name : str

        device_ids : typing.Sequence[str]

        mood_id : typing.Optional[str]

        icon : typing.Optional[str]

        room_id : typing.Optional[str]

        group_ids : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.moods.create_mood(
            home_id="homeId",
            name="Hjemme",
            icon="home",
            room_id="redacted-room-id",
            device_ids=["redacted-device-id"],
            group_ids=["groupIds"],
        )
        """
        _response = self._raw_client.create_mood(
            home_id,
            name=name,
            device_ids=device_ids,
            mood_id=mood_id,
            icon=icon,
            room_id=room_id,
            group_ids=group_ids,
            request_options=request_options,
        )
        return _response.data

    def delete_mood(
        self, home_id: str, mood_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Destructive operation; listed from the app client, not exercised by this integration.

        Parameters
        ----------
        home_id : str
            Eva home identifier.

        mood_id : str
            Eva mood identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.moods.delete_mood(
            home_id="homeId",
            mood_id="moodId",
        )
        """
        _response = self._raw_client.delete_mood(home_id, mood_id, request_options=request_options)
        return _response.data

    def update_mood(
        self,
        home_id: str,
        mood_id_: str,
        *,
        name: str,
        device_ids: typing.Sequence[str],
        mood_id: typing.Optional[str] = OMIT,
        icon: typing.Optional[str] = OMIT,
        room_id: typing.Optional[str] = OMIT,
        group_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ActionResponse:
        """
        Observed edit route used by the Eva app. Read the current home first,
        preserve the complete mood object, change only the intended fields,
        and send JSON with PATCH. A successful response is normally HTTP 202
        and may contain an actionId; it is asynchronous, so GET the home again
        before treating the edit as persisted. The body changes mood metadata
        and membership, while the observed value-persistence flow is to set
        live device attributes first and then send this complete mood object.
        A tested CTM Lyng dimmer retained its current on and dimLevel values on
        a later activation. The server-side snapshot format is not returned by
        this API and is not an official contract.

        Parameters
        ----------
        home_id : str
            Eva home identifier.

        mood_id_ : str
            Eva mood identifier.

        name : str

        device_ids : typing.Sequence[str]

        mood_id : typing.Optional[str]

        icon : typing.Optional[str]

        room_id : typing.Optional[str]

        group_ids : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.moods.update_mood(
            home_id="homeId",
            mood_id_="moodId",
            name="Hjemme",
            icon="home",
            room_id="redacted-room-id",
            device_ids=["redacted-device-id"],
            group_ids=["groupIds"],
        )
        """
        _response = self._raw_client.update_mood(
            home_id,
            mood_id_,
            name=name,
            device_ids=device_ids,
            mood_id=mood_id,
            icon=icon,
            room_id=room_id,
            group_ids=group_ids,
            request_options=request_options,
        )
        return _response.data

    def activate_mood(
        self, home_id: str, mood_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Apply an existing saved mood. Activation is separate from editing:
        PATCH the mood first, verify it with GET /homes/{homeId}, then POST
        this route. The current integration exposes this operation as a Home
        Assistant scene.

        Parameters
        ----------
        home_id : str
            Eva home identifier.

        mood_id : str
            Eva mood identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.moods.activate_mood(
            home_id="homeId",
            mood_id="moodId",
        )
        """
        _response = self._raw_client.activate_mood(home_id, mood_id, request_options=request_options)
        return _response.data

    def create_room_mood(
        self,
        home_id: str,
        room_id_: str,
        *,
        name: str,
        device_ids: typing.Sequence[str],
        mood_id: typing.Optional[str] = OMIT,
        icon: typing.Optional[str] = OMIT,
        room_id: typing.Optional[str] = OMIT,
        group_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ActionResponse:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        room_id_ : str
            Eva room identifier.

        name : str

        device_ids : typing.Sequence[str]

        mood_id : typing.Optional[str]

        icon : typing.Optional[str]

        room_id : typing.Optional[str]

        group_ids : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.moods.create_room_mood(
            home_id="homeId",
            room_id_="roomId",
            name="Hjemme",
            icon="home",
            room_id="redacted-room-id",
            device_ids=["redacted-device-id"],
            group_ids=["groupIds"],
        )
        """
        _response = self._raw_client.create_room_mood(
            home_id,
            room_id_,
            name=name,
            device_ids=device_ids,
            mood_id=mood_id,
            icon=icon,
            room_id=room_id,
            group_ids=group_ids,
            request_options=request_options,
        )
        return _response.data

    def remove_device_from_mood(
        self, home_id: str, mood_id: str, device_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        mood_id : str
            Eva mood identifier.

        device_id : str
            Eva device identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.moods.remove_device_from_mood(
            home_id="homeId",
            mood_id="moodId",
            device_id="deviceId",
        )
        """
        _response = self._raw_client.remove_device_from_mood(
            home_id, mood_id, device_id, request_options=request_options
        )
        return _response.data


class AsyncMoodsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawMoodsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawMoodsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawMoodsClient
        """
        return self._raw_client

    async def create_mood(
        self,
        home_id: str,
        *,
        name: str,
        device_ids: typing.Sequence[str],
        mood_id: typing.Optional[str] = OMIT,
        icon: typing.Optional[str] = OMIT,
        room_id: typing.Optional[str] = OMIT,
        group_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ActionResponse:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        name : str

        device_ids : typing.Sequence[str]

        mood_id : typing.Optional[str]

        icon : typing.Optional[str]

        room_id : typing.Optional[str]

        group_ids : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.moods.create_mood(
                home_id="homeId",
                name="Hjemme",
                icon="home",
                room_id="redacted-room-id",
                device_ids=["redacted-device-id"],
                group_ids=["groupIds"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_mood(
            home_id,
            name=name,
            device_ids=device_ids,
            mood_id=mood_id,
            icon=icon,
            room_id=room_id,
            group_ids=group_ids,
            request_options=request_options,
        )
        return _response.data

    async def delete_mood(
        self, home_id: str, mood_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Destructive operation; listed from the app client, not exercised by this integration.

        Parameters
        ----------
        home_id : str
            Eva home identifier.

        mood_id : str
            Eva mood identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.moods.delete_mood(
                home_id="homeId",
                mood_id="moodId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_mood(home_id, mood_id, request_options=request_options)
        return _response.data

    async def update_mood(
        self,
        home_id: str,
        mood_id_: str,
        *,
        name: str,
        device_ids: typing.Sequence[str],
        mood_id: typing.Optional[str] = OMIT,
        icon: typing.Optional[str] = OMIT,
        room_id: typing.Optional[str] = OMIT,
        group_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ActionResponse:
        """
        Observed edit route used by the Eva app. Read the current home first,
        preserve the complete mood object, change only the intended fields,
        and send JSON with PATCH. A successful response is normally HTTP 202
        and may contain an actionId; it is asynchronous, so GET the home again
        before treating the edit as persisted. The body changes mood metadata
        and membership, while the observed value-persistence flow is to set
        live device attributes first and then send this complete mood object.
        A tested CTM Lyng dimmer retained its current on and dimLevel values on
        a later activation. The server-side snapshot format is not returned by
        this API and is not an official contract.

        Parameters
        ----------
        home_id : str
            Eva home identifier.

        mood_id_ : str
            Eva mood identifier.

        name : str

        device_ids : typing.Sequence[str]

        mood_id : typing.Optional[str]

        icon : typing.Optional[str]

        room_id : typing.Optional[str]

        group_ids : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.moods.update_mood(
                home_id="homeId",
                mood_id_="moodId",
                name="Hjemme",
                icon="home",
                room_id="redacted-room-id",
                device_ids=["redacted-device-id"],
                group_ids=["groupIds"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_mood(
            home_id,
            mood_id_,
            name=name,
            device_ids=device_ids,
            mood_id=mood_id,
            icon=icon,
            room_id=room_id,
            group_ids=group_ids,
            request_options=request_options,
        )
        return _response.data

    async def activate_mood(
        self, home_id: str, mood_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Apply an existing saved mood. Activation is separate from editing:
        PATCH the mood first, verify it with GET /homes/{homeId}, then POST
        this route. The current integration exposes this operation as a Home
        Assistant scene.

        Parameters
        ----------
        home_id : str
            Eva home identifier.

        mood_id : str
            Eva mood identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.moods.activate_mood(
                home_id="homeId",
                mood_id="moodId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.activate_mood(home_id, mood_id, request_options=request_options)
        return _response.data

    async def create_room_mood(
        self,
        home_id: str,
        room_id_: str,
        *,
        name: str,
        device_ids: typing.Sequence[str],
        mood_id: typing.Optional[str] = OMIT,
        icon: typing.Optional[str] = OMIT,
        room_id: typing.Optional[str] = OMIT,
        group_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ActionResponse:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        room_id_ : str
            Eva room identifier.

        name : str

        device_ids : typing.Sequence[str]

        mood_id : typing.Optional[str]

        icon : typing.Optional[str]

        room_id : typing.Optional[str]

        group_ids : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.moods.create_room_mood(
                home_id="homeId",
                room_id_="roomId",
                name="Hjemme",
                icon="home",
                room_id="redacted-room-id",
                device_ids=["redacted-device-id"],
                group_ids=["groupIds"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_room_mood(
            home_id,
            room_id_,
            name=name,
            device_ids=device_ids,
            mood_id=mood_id,
            icon=icon,
            room_id=room_id,
            group_ids=group_ids,
            request_options=request_options,
        )
        return _response.data

    async def remove_device_from_mood(
        self, home_id: str, mood_id: str, device_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        mood_id : str
            Eva mood identifier.

        device_id : str
            Eva device identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.moods.remove_device_from_mood(
                home_id="homeId",
                mood_id="moodId",
                device_id="deviceId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_device_from_mood(
            home_id, mood_id, device_id, request_options=request_options
        )
        return _response.data

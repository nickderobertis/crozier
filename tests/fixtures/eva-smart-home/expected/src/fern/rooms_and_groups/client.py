

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.action_response import ActionResponse
from ..types.generic_object import GenericObject
from .raw_client import AsyncRawRoomsAndGroupsClient, RawRoomsAndGroupsClient


OMIT = typing.cast(typing.Any, ...)


class RoomsAndGroupsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawRoomsAndGroupsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawRoomsAndGroupsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawRoomsAndGroupsClient
        """
        return self._raw_client

    def update_room_order(
        self, home_id: str, *, request: GenericObject, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        request : GenericObject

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
        client.rooms_and_groups.update_room_order(
            home_id="homeId",
            request={"key": "value"},
        )
        """
        _response = self._raw_client.update_room_order(home_id, request=request, request_options=request_options)
        return _response.data

    def create_room(
        self, home_id: str, *, request: GenericObject, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        request : GenericObject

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
        client.rooms_and_groups.create_room(
            home_id="homeId",
            request={"key": "value"},
        )
        """
        _response = self._raw_client.create_room(home_id, request=request, request_options=request_options)
        return _response.data

    def delete_room(
        self, home_id: str, room_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Destructive operation; listed from the app client, not exercised by this integration.

        Parameters
        ----------
        home_id : str
            Eva home identifier.

        room_id : str
            Eva room identifier.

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
        client.rooms_and_groups.delete_room(
            home_id="homeId",
            room_id="roomId",
        )
        """
        _response = self._raw_client.delete_room(home_id, room_id, request_options=request_options)
        return _response.data

    def update_room(
        self,
        home_id: str,
        room_id: str,
        *,
        request: GenericObject,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ActionResponse:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        room_id : str
            Eva room identifier.

        request : GenericObject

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
        client.rooms_and_groups.update_room(
            home_id="homeId",
            room_id="roomId",
            request={"key": "value"},
        )
        """
        _response = self._raw_client.update_room(home_id, room_id, request=request, request_options=request_options)
        return _response.data

    def create_group(
        self, home_id: str, *, request: GenericObject, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        request : GenericObject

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
        client.rooms_and_groups.create_group(
            home_id="homeId",
            request={"key": "value"},
        )
        """
        _response = self._raw_client.create_group(home_id, request=request, request_options=request_options)
        return _response.data

    def delete_group(
        self, home_id: str, group_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Destructive operation; listed from the app client, not exercised by this integration.

        Parameters
        ----------
        home_id : str
            Eva home identifier.

        group_id : str
            Eva group identifier.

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
        client.rooms_and_groups.delete_group(
            home_id="homeId",
            group_id="groupId",
        )
        """
        _response = self._raw_client.delete_group(home_id, group_id, request_options=request_options)
        return _response.data

    def update_group(
        self,
        home_id: str,
        group_id: str,
        *,
        request: GenericObject,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ActionResponse:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        group_id : str
            Eva group identifier.

        request : GenericObject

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
        client.rooms_and_groups.update_group(
            home_id="homeId",
            group_id="groupId",
            request={"key": "value"},
        )
        """
        _response = self._raw_client.update_group(home_id, group_id, request=request, request_options=request_options)
        return _response.data

    def update_group_attribute(
        self,
        home_id: str,
        group_id: str,
        name: str,
        value: str,
        *,
        request: GenericObject,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ActionResponse:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        group_id : str
            Eva group identifier.

        name : str
            Eva group attribute name.

        value : str
            Attribute value encoded as a path segment.

        request : GenericObject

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
        client.rooms_and_groups.update_group_attribute(
            home_id="homeId",
            group_id="groupId",
            name="name",
            value="value",
            request={"key": "value"},
        )
        """
        _response = self._raw_client.update_group_attribute(
            home_id, group_id, name, value, request=request, request_options=request_options
        )
        return _response.data


class AsyncRoomsAndGroupsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawRoomsAndGroupsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawRoomsAndGroupsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawRoomsAndGroupsClient
        """
        return self._raw_client

    async def update_room_order(
        self, home_id: str, *, request: GenericObject, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        request : GenericObject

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
            await client.rooms_and_groups.update_room_order(
                home_id="homeId",
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_room_order(home_id, request=request, request_options=request_options)
        return _response.data

    async def create_room(
        self, home_id: str, *, request: GenericObject, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        request : GenericObject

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
            await client.rooms_and_groups.create_room(
                home_id="homeId",
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_room(home_id, request=request, request_options=request_options)
        return _response.data

    async def delete_room(
        self, home_id: str, room_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Destructive operation; listed from the app client, not exercised by this integration.

        Parameters
        ----------
        home_id : str
            Eva home identifier.

        room_id : str
            Eva room identifier.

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
            await client.rooms_and_groups.delete_room(
                home_id="homeId",
                room_id="roomId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_room(home_id, room_id, request_options=request_options)
        return _response.data

    async def update_room(
        self,
        home_id: str,
        room_id: str,
        *,
        request: GenericObject,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ActionResponse:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        room_id : str
            Eva room identifier.

        request : GenericObject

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
            await client.rooms_and_groups.update_room(
                home_id="homeId",
                room_id="roomId",
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_room(
            home_id, room_id, request=request, request_options=request_options
        )
        return _response.data

    async def create_group(
        self, home_id: str, *, request: GenericObject, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        request : GenericObject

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
            await client.rooms_and_groups.create_group(
                home_id="homeId",
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_group(home_id, request=request, request_options=request_options)
        return _response.data

    async def delete_group(
        self, home_id: str, group_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Destructive operation; listed from the app client, not exercised by this integration.

        Parameters
        ----------
        home_id : str
            Eva home identifier.

        group_id : str
            Eva group identifier.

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
            await client.rooms_and_groups.delete_group(
                home_id="homeId",
                group_id="groupId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_group(home_id, group_id, request_options=request_options)
        return _response.data

    async def update_group(
        self,
        home_id: str,
        group_id: str,
        *,
        request: GenericObject,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ActionResponse:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        group_id : str
            Eva group identifier.

        request : GenericObject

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
            await client.rooms_and_groups.update_group(
                home_id="homeId",
                group_id="groupId",
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_group(
            home_id, group_id, request=request, request_options=request_options
        )
        return _response.data

    async def update_group_attribute(
        self,
        home_id: str,
        group_id: str,
        name: str,
        value: str,
        *,
        request: GenericObject,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ActionResponse:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        group_id : str
            Eva group identifier.

        name : str
            Eva group attribute name.

        value : str
            Attribute value encoded as a path segment.

        request : GenericObject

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
            await client.rooms_and_groups.update_group_attribute(
                home_id="homeId",
                group_id="groupId",
                name="name",
                value="value",
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_group_attribute(
            home_id, group_id, name, value, request=request, request_options=request_options
        )
        return _response.data

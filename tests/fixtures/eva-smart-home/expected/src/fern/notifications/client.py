

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.action_response import ActionResponse
from ..types.generic_object import GenericObject
from .raw_client import AsyncRawNotificationsClient, RawNotificationsClient


OMIT = typing.cast(typing.Any, ...)


class NotificationsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawNotificationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawNotificationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawNotificationsClient
        """
        return self._raw_client

    def get_notification_settings(
        self, home_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GenericObject:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GenericObject
            Successful response; exact shape varies by endpoint and app version.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.notifications.get_notification_settings(
            home_id="homeId",
        )
        """
        _response = self._raw_client.get_notification_settings(home_id, request_options=request_options)
        return _response.data

    def delete_notification_settings(
        self, home_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Destructive operation; listed from the app client, not exercised by this integration.

        Parameters
        ----------
        home_id : str
            Eva home identifier.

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
        client.notifications.delete_notification_settings(
            home_id="homeId",
        )
        """
        _response = self._raw_client.delete_notification_settings(home_id, request_options=request_options)
        return _response.data

    def update_notification_settings(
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
        client.notifications.update_notification_settings(
            home_id="homeId",
            request={"key": "value"},
        )
        """
        _response = self._raw_client.update_notification_settings(
            home_id, request=request, request_options=request_options
        )
        return _response.data

    def get_current_user_notification_settings(
        self, home_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GenericObject:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GenericObject
            Successful response; exact shape varies by endpoint and app version.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.notifications.get_current_user_notification_settings(
            home_id="homeId",
        )
        """
        _response = self._raw_client.get_current_user_notification_settings(home_id, request_options=request_options)
        return _response.data

    def delete_current_user_notification_settings(
        self, home_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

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
        client.notifications.delete_current_user_notification_settings(
            home_id="homeId",
        )
        """
        _response = self._raw_client.delete_current_user_notification_settings(home_id, request_options=request_options)
        return _response.data

    def update_current_user_notification_settings(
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
        client.notifications.update_current_user_notification_settings(
            home_id="homeId",
            request={"key": "value"},
        )
        """
        _response = self._raw_client.update_current_user_notification_settings(
            home_id, request=request, request_options=request_options
        )
        return _response.data

    def get_notification_setting_item(
        self, home_id: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GenericObject:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        id : str
            Eva notification setting item identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GenericObject
            Successful response; exact shape varies by endpoint and app version.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.notifications.get_notification_setting_item(
            home_id="homeId",
            id="id",
        )
        """
        _response = self._raw_client.get_notification_setting_item(home_id, id, request_options=request_options)
        return _response.data

    def update_notification_setting_item(
        self, home_id: str, id: str, *, request: GenericObject, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        id : str
            Eva notification setting item identifier.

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
        client.notifications.update_notification_setting_item(
            home_id="homeId",
            id="id",
            request={"key": "value"},
        )
        """
        _response = self._raw_client.update_notification_setting_item(
            home_id, id, request=request, request_options=request_options
        )
        return _response.data

    def register_notification_token(
        self, *, request: GenericObject, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Parameters
        ----------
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
        client.notifications.register_notification_token(
            request={"key": "value"},
        )
        """
        _response = self._raw_client.register_notification_token(request=request, request_options=request_options)
        return _response.data

    def delete_notification_token(
        self, *, request: GenericObject, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Parameters
        ----------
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
        client.notifications.delete_notification_token(
            request={"key": "value"},
        )
        """
        _response = self._raw_client.delete_notification_token(request=request, request_options=request_options)
        return _response.data


class AsyncNotificationsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawNotificationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawNotificationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawNotificationsClient
        """
        return self._raw_client

    async def get_notification_settings(
        self, home_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GenericObject:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GenericObject
            Successful response; exact shape varies by endpoint and app version.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.notifications.get_notification_settings(
                home_id="homeId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_notification_settings(home_id, request_options=request_options)
        return _response.data

    async def delete_notification_settings(
        self, home_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Destructive operation; listed from the app client, not exercised by this integration.

        Parameters
        ----------
        home_id : str
            Eva home identifier.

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
            await client.notifications.delete_notification_settings(
                home_id="homeId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_notification_settings(home_id, request_options=request_options)
        return _response.data

    async def update_notification_settings(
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
            await client.notifications.update_notification_settings(
                home_id="homeId",
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_notification_settings(
            home_id, request=request, request_options=request_options
        )
        return _response.data

    async def get_current_user_notification_settings(
        self, home_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GenericObject:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GenericObject
            Successful response; exact shape varies by endpoint and app version.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.notifications.get_current_user_notification_settings(
                home_id="homeId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_current_user_notification_settings(
            home_id, request_options=request_options
        )
        return _response.data

    async def delete_current_user_notification_settings(
        self, home_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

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
            await client.notifications.delete_current_user_notification_settings(
                home_id="homeId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_current_user_notification_settings(
            home_id, request_options=request_options
        )
        return _response.data

    async def update_current_user_notification_settings(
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
            await client.notifications.update_current_user_notification_settings(
                home_id="homeId",
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_current_user_notification_settings(
            home_id, request=request, request_options=request_options
        )
        return _response.data

    async def get_notification_setting_item(
        self, home_id: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GenericObject:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        id : str
            Eva notification setting item identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GenericObject
            Successful response; exact shape varies by endpoint and app version.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.notifications.get_notification_setting_item(
                home_id="homeId",
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_notification_setting_item(home_id, id, request_options=request_options)
        return _response.data

    async def update_notification_setting_item(
        self, home_id: str, id: str, *, request: GenericObject, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        id : str
            Eva notification setting item identifier.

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
            await client.notifications.update_notification_setting_item(
                home_id="homeId",
                id="id",
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_notification_setting_item(
            home_id, id, request=request, request_options=request_options
        )
        return _response.data

    async def register_notification_token(
        self, *, request: GenericObject, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Parameters
        ----------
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
            await client.notifications.register_notification_token(
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.register_notification_token(request=request, request_options=request_options)
        return _response.data

    async def delete_notification_token(
        self, *, request: GenericObject, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Parameters
        ----------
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
            await client.notifications.delete_notification_token(
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_notification_token(request=request, request_options=request_options)
        return _response.data

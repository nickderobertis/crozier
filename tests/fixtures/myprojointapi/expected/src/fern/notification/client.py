

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.notification import Notification
from .raw_client import AsyncRawNotificationClient, RawNotificationClient


OMIT = typing.cast(typing.Any, ...)


class NotificationClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawNotificationClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawNotificationClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawNotificationClient
        """
        return self._raw_client

    def _9aacdbd996a525f3783faa04cc2ce478(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Notification]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Notification]
            List of social notifications

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.notification._9aacdbd996a525f3783faa04cc2ce478()
        """
        _response = self._raw_client._9aacdbd996a525f3783faa04cc2ce478(request_options=request_options)
        return _response.data

    def a6b5f4bf913a3da6d969004cfc03931a(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Notification]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Notification]
            List of account notifications

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.notification.a6b5f4bf913a3da6d969004cfc03931a()
        """
        _response = self._raw_client.a6b5f4bf913a3da6d969004cfc03931a(request_options=request_options)
        return _response.data

    def ea8e2092737e64c53a8bbff6cbd00583(
        self,
        *,
        notification_ids: typing.Optional[typing.Sequence[int]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        notification_ids : typing.Optional[typing.Sequence[int]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.notification.ea8e2092737e64c53a8bbff6cbd00583()
        """
        _response = self._raw_client.ea8e2092737e64c53a8bbff6cbd00583(
            notification_ids=notification_ids, request_options=request_options
        )
        return _response.data


class AsyncNotificationClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawNotificationClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawNotificationClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawNotificationClient
        """
        return self._raw_client

    async def _9aacdbd996a525f3783faa04cc2ce478(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Notification]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Notification]
            List of social notifications

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.notification._9aacdbd996a525f3783faa04cc2ce478()


        asyncio.run(main())
        """
        _response = await self._raw_client._9aacdbd996a525f3783faa04cc2ce478(request_options=request_options)
        return _response.data

    async def a6b5f4bf913a3da6d969004cfc03931a(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Notification]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Notification]
            List of account notifications

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.notification.a6b5f4bf913a3da6d969004cfc03931a()


        asyncio.run(main())
        """
        _response = await self._raw_client.a6b5f4bf913a3da6d969004cfc03931a(request_options=request_options)
        return _response.data

    async def ea8e2092737e64c53a8bbff6cbd00583(
        self,
        *,
        notification_ids: typing.Optional[typing.Sequence[int]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        notification_ids : typing.Optional[typing.Sequence[int]]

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
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.notification.ea8e2092737e64c53a8bbff6cbd00583()


        asyncio.run(main())
        """
        _response = await self._raw_client.ea8e2092737e64c53a8bbff6cbd00583(
            notification_ids=notification_ids, request_options=request_options
        )
        return _response.data



import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.action_response import ActionResponse
from ..types.generic_object import GenericObject
from .raw_client import AsyncRawSupportClient, RawSupportClient


OMIT = typing.cast(typing.Any, ...)


class SupportClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSupportClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSupportClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSupportClient
        """
        return self._raw_client

    def list_support_homes(self, *, request_options: typing.Optional[RequestOptions] = None) -> GenericObject:
        """
        Parameters
        ----------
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
        client.support.list_support_homes()
        """
        _response = self._raw_client.list_support_homes(request_options=request_options)
        return _response.data

    def approve_support_access(
        self, home_id: str, email: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Account/household access operation; listed from the app client, not exercised by this integration.

        Parameters
        ----------
        home_id : str
            Eva home identifier.

        email : str
            URL-encoded email address.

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
        client.support.approve_support_access(
            home_id="homeId",
            email="email",
        )
        """
        _response = self._raw_client.approve_support_access(home_id, email, request_options=request_options)
        return _response.data

    def reject_support_access(
        self, home_id: str, email: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        email : str
            URL-encoded email address.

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
        client.support.reject_support_access(
            home_id="homeId",
            email="email",
        )
        """
        _response = self._raw_client.reject_support_access(home_id, email, request_options=request_options)
        return _response.data

    def request_support_access(
        self, home_id: str, number_of_minutes_of_access: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        number_of_minutes_of_access : int
            Requested support access duration in minutes.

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
        client.support.request_support_access(
            home_id="homeId",
            number_of_minutes_of_access=1,
        )
        """
        _response = self._raw_client.request_support_access(
            home_id, number_of_minutes_of_access, request_options=request_options
        )
        return _response.data

    def restart_zig_bee_coordinator(
        self, home_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Potentially disruptive operation; listed from the app client, not exercised by this integration.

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
        client.support.restart_zig_bee_coordinator(
            home_id="homeId",
        )
        """
        _response = self._raw_client.restart_zig_bee_coordinator(home_id, request_options=request_options)
        return _response.data

    def troubleshoot_home(
        self,
        home_id: str,
        bug_id: str,
        *,
        request: GenericObject,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ActionResponse:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        bug_id : str
            Eva troubleshooting/bug identifier.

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
        client.support.troubleshoot_home(
            home_id="homeId",
            bug_id="bugId",
            request={"key": "value"},
        )
        """
        _response = self._raw_client.troubleshoot_home(
            home_id, bug_id, request=request, request_options=request_options
        )
        return _response.data


class AsyncSupportClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSupportClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSupportClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSupportClient
        """
        return self._raw_client

    async def list_support_homes(self, *, request_options: typing.Optional[RequestOptions] = None) -> GenericObject:
        """
        Parameters
        ----------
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
            await client.support.list_support_homes()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_support_homes(request_options=request_options)
        return _response.data

    async def approve_support_access(
        self, home_id: str, email: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Account/household access operation; listed from the app client, not exercised by this integration.

        Parameters
        ----------
        home_id : str
            Eva home identifier.

        email : str
            URL-encoded email address.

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
            await client.support.approve_support_access(
                home_id="homeId",
                email="email",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.approve_support_access(home_id, email, request_options=request_options)
        return _response.data

    async def reject_support_access(
        self, home_id: str, email: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        email : str
            URL-encoded email address.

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
            await client.support.reject_support_access(
                home_id="homeId",
                email="email",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.reject_support_access(home_id, email, request_options=request_options)
        return _response.data

    async def request_support_access(
        self, home_id: str, number_of_minutes_of_access: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        number_of_minutes_of_access : int
            Requested support access duration in minutes.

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
            await client.support.request_support_access(
                home_id="homeId",
                number_of_minutes_of_access=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.request_support_access(
            home_id, number_of_minutes_of_access, request_options=request_options
        )
        return _response.data

    async def restart_zig_bee_coordinator(
        self, home_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Potentially disruptive operation; listed from the app client, not exercised by this integration.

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
            await client.support.restart_zig_bee_coordinator(
                home_id="homeId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.restart_zig_bee_coordinator(home_id, request_options=request_options)
        return _response.data

    async def troubleshoot_home(
        self,
        home_id: str,
        bug_id: str,
        *,
        request: GenericObject,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ActionResponse:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        bug_id : str
            Eva troubleshooting/bug identifier.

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
            await client.support.troubleshoot_home(
                home_id="homeId",
                bug_id="bugId",
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.troubleshoot_home(
            home_id, bug_id, request=request, request_options=request_options
        )
        return _response.data

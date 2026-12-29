

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.paginated_totp_device_list_list import PaginatedTotpDeviceListList
from ..types.response_totp_device_create import ResponseTotpDeviceCreate
from .raw_client import AsyncRawAuthMfaTotpDeviceClient, RawAuthMfaTotpDeviceClient


OMIT = typing.cast(typing.Any, ...)


class AuthMfaTotpDeviceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAuthMfaTotpDeviceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAuthMfaTotpDeviceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAuthMfaTotpDeviceClient
        """
        return self._raw_client

    def list_totp_devices(
        self,
        *,
        confirmed: typing.Optional[bool] = None,
        email: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        id: typing.Optional[str] = None,
        name: typing.Optional[str] = None,
        ordering: typing.Optional[str] = None,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PaginatedTotpDeviceListList:
        """
        List all totp devices for user account and descendant accounts.

        Parameters
        ----------
        confirmed : typing.Optional[bool]
            Filter by confirmed status.

        email : typing.Optional[str]
            Filter by user's email (case-insensitive, partial match).

        fields : typing.Optional[str]
            Comma-separated list of field names to include in the response.

        id : typing.Optional[str]
            Filter by id (accepts comma-separated values).

        name : typing.Optional[str]
            Filter by user's first name (case-insensitive, partial match).

        ordering : typing.Optional[str]
            Which field to use when ordering the results.

        page : typing.Optional[int]
            A page number within the paginated result set.

        page_size : typing.Optional[int]
            A numeric value that indicates the number of items per page.

        search : typing.Optional[str]
            A search term.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedTotpDeviceListList


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authorization="YOUR_AUTHORIZATION",
            token="YOUR_TOKEN",
        )
        client.auth_mfa_totp_device.list_totp_devices()
        """
        _response = self._raw_client.list_totp_devices(
            confirmed=confirmed,
            email=email,
            fields=fields,
            id=id,
            name=name,
            ordering=ordering,
            page=page,
            page_size=page_size,
            search=search,
            request_options=request_options,
        )
        return _response.data

    def create_totp_device(
        self, *, request: typing.Any, request_options: typing.Optional[RequestOptions] = None
    ) -> ResponseTotpDeviceCreate:
        """
        Create a new TOTP device for your account.

        Parameters
        ----------
        request : typing.Any

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseTotpDeviceCreate


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authorization="YOUR_AUTHORIZATION",
            token="YOUR_TOKEN",
        )
        client.auth_mfa_totp_device.create_totp_device(
            request={"key": "value"},
        )
        """
        _response = self._raw_client.create_totp_device(request=request, request_options=request_options)
        return _response.data


class AsyncAuthMfaTotpDeviceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAuthMfaTotpDeviceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAuthMfaTotpDeviceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAuthMfaTotpDeviceClient
        """
        return self._raw_client

    async def list_totp_devices(
        self,
        *,
        confirmed: typing.Optional[bool] = None,
        email: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        id: typing.Optional[str] = None,
        name: typing.Optional[str] = None,
        ordering: typing.Optional[str] = None,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PaginatedTotpDeviceListList:
        """
        List all totp devices for user account and descendant accounts.

        Parameters
        ----------
        confirmed : typing.Optional[bool]
            Filter by confirmed status.

        email : typing.Optional[str]
            Filter by user's email (case-insensitive, partial match).

        fields : typing.Optional[str]
            Comma-separated list of field names to include in the response.

        id : typing.Optional[str]
            Filter by id (accepts comma-separated values).

        name : typing.Optional[str]
            Filter by user's first name (case-insensitive, partial match).

        ordering : typing.Optional[str]
            Which field to use when ordering the results.

        page : typing.Optional[int]
            A page number within the paginated result set.

        page_size : typing.Optional[int]
            A numeric value that indicates the number of items per page.

        search : typing.Optional[str]
            A search term.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedTotpDeviceListList


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authorization="YOUR_AUTHORIZATION",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.auth_mfa_totp_device.list_totp_devices()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_totp_devices(
            confirmed=confirmed,
            email=email,
            fields=fields,
            id=id,
            name=name,
            ordering=ordering,
            page=page,
            page_size=page_size,
            search=search,
            request_options=request_options,
        )
        return _response.data

    async def create_totp_device(
        self, *, request: typing.Any, request_options: typing.Optional[RequestOptions] = None
    ) -> ResponseTotpDeviceCreate:
        """
        Create a new TOTP device for your account.

        Parameters
        ----------
        request : typing.Any

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseTotpDeviceCreate


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authorization="YOUR_AUTHORIZATION",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.auth_mfa_totp_device.create_totp_device(
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_totp_device(request=request, request_options=request_options)
        return _response.data



import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.deleted_object import DeletedObject
from ..types.email_address import EmailAddress
from .raw_client import AsyncRawEmailAddressesClient, RawEmailAddressesClient


OMIT = typing.cast(typing.Any, ...)


class EmailAddressesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawEmailAddressesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawEmailAddressesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawEmailAddressesClient
        """
        return self._raw_client

    def email_addresses_create_new_address(
        self,
        *,
        user_id: typing.Optional[str] = OMIT,
        email_address: typing.Optional[str] = OMIT,
        verified: typing.Optional[bool] = OMIT,
        primary: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EmailAddress:
        """
        Create a new email address

        Parameters
        ----------
        user_id : typing.Optional[str]
            The ID representing the user

        email_address : typing.Optional[str]
            The new email address. Must adhere to the RFC 5322 specification for email address format.

        verified : typing.Optional[bool]
            When created, the email address will be marked as verified.

        primary : typing.Optional[bool]
            Create this email address as the primary email address for the user.
            Default: false, unless it is the first email address.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EmailAddress
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.email_addresses.email_addresses_create_new_address()
        """
        _response = self._raw_client.email_addresses_create_new_address(
            user_id=user_id,
            email_address=email_address,
            verified=verified,
            primary=primary,
            request_options=request_options,
        )
        return _response.data

    def email_addresses_get_details(
        self, email_address_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EmailAddress:
        """
        Returns the details of an email address.

        Parameters
        ----------
        email_address_id : str
            The ID of the email address to retrieve

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EmailAddress
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.email_addresses.email_addresses_get_details(
            email_address_id="email_address_id",
        )
        """
        _response = self._raw_client.email_addresses_get_details(email_address_id, request_options=request_options)
        return _response.data

    def email_addresses_delete_by_id(
        self, email_address_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeletedObject:
        """
        Delete the email address with the given ID

        Parameters
        ----------
        email_address_id : str
            The ID of the email address to delete

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeletedObject
            Deleted Object

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.email_addresses.email_addresses_delete_by_id(
            email_address_id="email_address_id",
        )
        """
        _response = self._raw_client.email_addresses_delete_by_id(email_address_id, request_options=request_options)
        return _response.data

    def email_addresses_update_address(
        self,
        email_address_id: str,
        *,
        verified: typing.Optional[bool] = OMIT,
        primary: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EmailAddress:
        """
        Updates an email address.

        Parameters
        ----------
        email_address_id : str
            The ID of the email address to update

        verified : typing.Optional[bool]
            The email address will be marked as verified.

        primary : typing.Optional[bool]
            Set this email address as the primary email address for the user.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EmailAddress
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.email_addresses.email_addresses_update_address(
            email_address_id="email_address_id",
        )
        """
        _response = self._raw_client.email_addresses_update_address(
            email_address_id, verified=verified, primary=primary, request_options=request_options
        )
        return _response.data


class AsyncEmailAddressesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawEmailAddressesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawEmailAddressesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawEmailAddressesClient
        """
        return self._raw_client

    async def email_addresses_create_new_address(
        self,
        *,
        user_id: typing.Optional[str] = OMIT,
        email_address: typing.Optional[str] = OMIT,
        verified: typing.Optional[bool] = OMIT,
        primary: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EmailAddress:
        """
        Create a new email address

        Parameters
        ----------
        user_id : typing.Optional[str]
            The ID representing the user

        email_address : typing.Optional[str]
            The new email address. Must adhere to the RFC 5322 specification for email address format.

        verified : typing.Optional[bool]
            When created, the email address will be marked as verified.

        primary : typing.Optional[bool]
            Create this email address as the primary email address for the user.
            Default: false, unless it is the first email address.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EmailAddress
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.email_addresses.email_addresses_create_new_address()


        asyncio.run(main())
        """
        _response = await self._raw_client.email_addresses_create_new_address(
            user_id=user_id,
            email_address=email_address,
            verified=verified,
            primary=primary,
            request_options=request_options,
        )
        return _response.data

    async def email_addresses_get_details(
        self, email_address_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EmailAddress:
        """
        Returns the details of an email address.

        Parameters
        ----------
        email_address_id : str
            The ID of the email address to retrieve

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EmailAddress
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.email_addresses.email_addresses_get_details(
                email_address_id="email_address_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.email_addresses_get_details(
            email_address_id, request_options=request_options
        )
        return _response.data

    async def email_addresses_delete_by_id(
        self, email_address_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeletedObject:
        """
        Delete the email address with the given ID

        Parameters
        ----------
        email_address_id : str
            The ID of the email address to delete

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeletedObject
            Deleted Object

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.email_addresses.email_addresses_delete_by_id(
                email_address_id="email_address_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.email_addresses_delete_by_id(
            email_address_id, request_options=request_options
        )
        return _response.data

    async def email_addresses_update_address(
        self,
        email_address_id: str,
        *,
        verified: typing.Optional[bool] = OMIT,
        primary: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EmailAddress:
        """
        Updates an email address.

        Parameters
        ----------
        email_address_id : str
            The ID of the email address to update

        verified : typing.Optional[bool]
            The email address will be marked as verified.

        primary : typing.Optional[bool]
            Set this email address as the primary email address for the user.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EmailAddress
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.email_addresses.email_addresses_update_address(
                email_address_id="email_address_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.email_addresses_update_address(
            email_address_id, verified=verified, primary=primary, request_options=request_options
        )
        return _response.data

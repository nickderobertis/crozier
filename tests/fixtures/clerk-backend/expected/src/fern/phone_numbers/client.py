

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.deleted_object import DeletedObject
from ..types.phone_number import PhoneNumber
from .raw_client import AsyncRawPhoneNumbersClient, RawPhoneNumbersClient


OMIT = typing.cast(typing.Any, ...)


class PhoneNumbersClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawPhoneNumbersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawPhoneNumbersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawPhoneNumbersClient
        """
        return self._raw_client

    def phone_numbers_create_new_phone_number(
        self,
        *,
        user_id: typing.Optional[str] = OMIT,
        phone_number: typing.Optional[str] = OMIT,
        verified: typing.Optional[bool] = OMIT,
        primary: typing.Optional[bool] = OMIT,
        reserved_for_second_factor: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PhoneNumber:
        """
        Create a new phone number

        Parameters
        ----------
        user_id : typing.Optional[str]
            The ID representing the user

        phone_number : typing.Optional[str]
            The new phone number. Must adhere to the E.164 standard for phone number format.

        verified : typing.Optional[bool]
            When created, the phone number will be marked as verified.

        primary : typing.Optional[bool]
            Create this phone number as the primary phone number for the user.
            Default: false, unless it is the first phone number.

        reserved_for_second_factor : typing.Optional[bool]
            Create this phone number as reserved for multi-factor authentication.
            The phone number must also be verified.
            If there are no other reserved second factors, the phone number will be set as the default second factor.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PhoneNumber
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.phone_numbers.phone_numbers_create_new_phone_number()
        """
        _response = self._raw_client.phone_numbers_create_new_phone_number(
            user_id=user_id,
            phone_number=phone_number,
            verified=verified,
            primary=primary,
            reserved_for_second_factor=reserved_for_second_factor,
            request_options=request_options,
        )
        return _response.data

    def phone_numbers_get_details(
        self, phone_number_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PhoneNumber:
        """
        Returns the details of a phone number

        Parameters
        ----------
        phone_number_id : str
            The ID of the phone number to retrieve

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PhoneNumber
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.phone_numbers.phone_numbers_get_details(
            phone_number_id="phone_number_id",
        )
        """
        _response = self._raw_client.phone_numbers_get_details(phone_number_id, request_options=request_options)
        return _response.data

    def phone_numbers_delete_phone_number_by_id(
        self, phone_number_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeletedObject:
        """
        Delete the phone number with the given ID

        Parameters
        ----------
        phone_number_id : str
            The ID of the phone number to delete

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
        client.phone_numbers.phone_numbers_delete_phone_number_by_id(
            phone_number_id="phone_number_id",
        )
        """
        _response = self._raw_client.phone_numbers_delete_phone_number_by_id(
            phone_number_id, request_options=request_options
        )
        return _response.data

    def phone_numbers_update_details(
        self,
        phone_number_id: str,
        *,
        verified: typing.Optional[bool] = OMIT,
        primary: typing.Optional[bool] = OMIT,
        reserved_for_second_factor: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PhoneNumber:
        """
        Updates a phone number

        Parameters
        ----------
        phone_number_id : str
            The ID of the phone number to update

        verified : typing.Optional[bool]
            The phone number will be marked as verified.

        primary : typing.Optional[bool]
            Set this phone number as the primary phone number for the user.

        reserved_for_second_factor : typing.Optional[bool]
            Set this phone number as reserved for multi-factor authentication.
            The phone number must also be verified.
            If there are no other reserved second factors, the phone number will be set as the default second factor.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PhoneNumber
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.phone_numbers.phone_numbers_update_details(
            phone_number_id="phone_number_id",
        )
        """
        _response = self._raw_client.phone_numbers_update_details(
            phone_number_id,
            verified=verified,
            primary=primary,
            reserved_for_second_factor=reserved_for_second_factor,
            request_options=request_options,
        )
        return _response.data


class AsyncPhoneNumbersClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawPhoneNumbersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawPhoneNumbersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawPhoneNumbersClient
        """
        return self._raw_client

    async def phone_numbers_create_new_phone_number(
        self,
        *,
        user_id: typing.Optional[str] = OMIT,
        phone_number: typing.Optional[str] = OMIT,
        verified: typing.Optional[bool] = OMIT,
        primary: typing.Optional[bool] = OMIT,
        reserved_for_second_factor: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PhoneNumber:
        """
        Create a new phone number

        Parameters
        ----------
        user_id : typing.Optional[str]
            The ID representing the user

        phone_number : typing.Optional[str]
            The new phone number. Must adhere to the E.164 standard for phone number format.

        verified : typing.Optional[bool]
            When created, the phone number will be marked as verified.

        primary : typing.Optional[bool]
            Create this phone number as the primary phone number for the user.
            Default: false, unless it is the first phone number.

        reserved_for_second_factor : typing.Optional[bool]
            Create this phone number as reserved for multi-factor authentication.
            The phone number must also be verified.
            If there are no other reserved second factors, the phone number will be set as the default second factor.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PhoneNumber
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.phone_numbers.phone_numbers_create_new_phone_number()


        asyncio.run(main())
        """
        _response = await self._raw_client.phone_numbers_create_new_phone_number(
            user_id=user_id,
            phone_number=phone_number,
            verified=verified,
            primary=primary,
            reserved_for_second_factor=reserved_for_second_factor,
            request_options=request_options,
        )
        return _response.data

    async def phone_numbers_get_details(
        self, phone_number_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PhoneNumber:
        """
        Returns the details of a phone number

        Parameters
        ----------
        phone_number_id : str
            The ID of the phone number to retrieve

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PhoneNumber
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.phone_numbers.phone_numbers_get_details(
                phone_number_id="phone_number_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.phone_numbers_get_details(phone_number_id, request_options=request_options)
        return _response.data

    async def phone_numbers_delete_phone_number_by_id(
        self, phone_number_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeletedObject:
        """
        Delete the phone number with the given ID

        Parameters
        ----------
        phone_number_id : str
            The ID of the phone number to delete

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
            await client.phone_numbers.phone_numbers_delete_phone_number_by_id(
                phone_number_id="phone_number_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.phone_numbers_delete_phone_number_by_id(
            phone_number_id, request_options=request_options
        )
        return _response.data

    async def phone_numbers_update_details(
        self,
        phone_number_id: str,
        *,
        verified: typing.Optional[bool] = OMIT,
        primary: typing.Optional[bool] = OMIT,
        reserved_for_second_factor: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PhoneNumber:
        """
        Updates a phone number

        Parameters
        ----------
        phone_number_id : str
            The ID of the phone number to update

        verified : typing.Optional[bool]
            The phone number will be marked as verified.

        primary : typing.Optional[bool]
            Set this phone number as the primary phone number for the user.

        reserved_for_second_factor : typing.Optional[bool]
            Set this phone number as reserved for multi-factor authentication.
            The phone number must also be verified.
            If there are no other reserved second factors, the phone number will be set as the default second factor.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PhoneNumber
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.phone_numbers.phone_numbers_update_details(
                phone_number_id="phone_number_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.phone_numbers_update_details(
            phone_number_id,
            verified=verified,
            primary=primary,
            reserved_for_second_factor=reserved_for_second_factor,
            request_options=request_options,
        )
        return _response.data

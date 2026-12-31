

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.contact import Contact
from ..types.list_contacts_response import ListContactsResponse
from .raw_client import AsyncRawContactsClient, RawContactsClient


OMIT = typing.cast(typing.Any, ...)


class ContactsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawContactsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawContactsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawContactsClient
        """
        return self._raw_client

    def list_contacts(
        self,
        *,
        page_index: typing.Optional[float] = None,
        max: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListContactsResponse:
        """
        List the contacts with pagination

        Parameters
        ----------
        page_index : typing.Optional[float]
            page index

        max : typing.Optional[float]
            maximum number of elements per page (default 10)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListContactsResponse
            List of contacts retrieved successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.contacts.list_contacts()
        """
        _response = self._raw_client.list_contacts(page_index=page_index, max=max, request_options=request_options)
        return _response.data

    def create_contact(
        self,
        *,
        name: typing.Optional[str] = OMIT,
        phone: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Contact:
        """
        Adds a new contact to the system.

        Parameters
        ----------
        name : typing.Optional[str]
            The name of the contact.

        phone : typing.Optional[str]
            The phone number of the contact.

        id : typing.Optional[str]
            The unique ID of the contact.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Contact
            Contact created successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.contacts.create_contact()
        """
        _response = self._raw_client.create_contact(name=name, phone=phone, id=id, request_options=request_options)
        return _response.data

    def get_contact(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Contact:
        """
        Fetches details of a specific contact by ID.

        Parameters
        ----------
        id : str
            The unique ID of the contact.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Contact
            Contact retrieved successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.contacts.get_contact(
            id="id",
        )
        """
        _response = self._raw_client.get_contact(id, request_options=request_options)
        return _response.data

    def delete_contact(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Removes a specific contact by ID.

        Parameters
        ----------
        id : str
            The unique ID of the contact.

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
        client.contacts.delete_contact(
            id="id",
        )
        """
        _response = self._raw_client.delete_contact(id, request_options=request_options)
        return _response.data

    def update_contact(
        self,
        id_: str,
        *,
        name: typing.Optional[str] = OMIT,
        phone: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Contact:
        """
        Updates details of a specific contact.

        Parameters
        ----------
        id_ : str
            The unique ID of the contact.

        name : typing.Optional[str]
            The name of the contact.

        phone : typing.Optional[str]
            The phone number of the contact.

        id : typing.Optional[str]
            The unique ID of the contact.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Contact
            Contact updated successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.contacts.update_contact(
            id_="id",
        )
        """
        _response = self._raw_client.update_contact(id_, name=name, phone=phone, id=id, request_options=request_options)
        return _response.data


class AsyncContactsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawContactsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawContactsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawContactsClient
        """
        return self._raw_client

    async def list_contacts(
        self,
        *,
        page_index: typing.Optional[float] = None,
        max: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListContactsResponse:
        """
        List the contacts with pagination

        Parameters
        ----------
        page_index : typing.Optional[float]
            page index

        max : typing.Optional[float]
            maximum number of elements per page (default 10)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListContactsResponse
            List of contacts retrieved successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.contacts.list_contacts()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_contacts(
            page_index=page_index, max=max, request_options=request_options
        )
        return _response.data

    async def create_contact(
        self,
        *,
        name: typing.Optional[str] = OMIT,
        phone: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Contact:
        """
        Adds a new contact to the system.

        Parameters
        ----------
        name : typing.Optional[str]
            The name of the contact.

        phone : typing.Optional[str]
            The phone number of the contact.

        id : typing.Optional[str]
            The unique ID of the contact.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Contact
            Contact created successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.contacts.create_contact()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_contact(
            name=name, phone=phone, id=id, request_options=request_options
        )
        return _response.data

    async def get_contact(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Contact:
        """
        Fetches details of a specific contact by ID.

        Parameters
        ----------
        id : str
            The unique ID of the contact.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Contact
            Contact retrieved successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.contacts.get_contact(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_contact(id, request_options=request_options)
        return _response.data

    async def delete_contact(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Removes a specific contact by ID.

        Parameters
        ----------
        id : str
            The unique ID of the contact.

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
            await client.contacts.delete_contact(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_contact(id, request_options=request_options)
        return _response.data

    async def update_contact(
        self,
        id_: str,
        *,
        name: typing.Optional[str] = OMIT,
        phone: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Contact:
        """
        Updates details of a specific contact.

        Parameters
        ----------
        id_ : str
            The unique ID of the contact.

        name : typing.Optional[str]
            The name of the contact.

        phone : typing.Optional[str]
            The phone number of the contact.

        id : typing.Optional[str]
            The unique ID of the contact.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Contact
            Contact updated successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.contacts.update_contact(
                id_="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_contact(
            id_, name=name, phone=phone, id=id, request_options=request_options
        )
        return _response.data

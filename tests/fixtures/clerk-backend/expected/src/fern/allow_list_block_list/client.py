

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.allowlist_blocklist_list_allowed_identifiers_response import (
    AllowlistBlocklistListAllowedIdentifiersResponse,
)
from ..types.allowlist_identifier import AllowlistIdentifier
from ..types.blocklist_identifier import BlocklistIdentifier
from ..types.blocklist_identifiers import BlocklistIdentifiers
from ..types.deleted_object import DeletedObject
from .raw_client import AsyncRawAllowListBlockListClient, RawAllowListBlockListClient


OMIT = typing.cast(typing.Any, ...)


class AllowListBlockListClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAllowListBlockListClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAllowListBlockListClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAllowListBlockListClient
        """
        return self._raw_client

    def allowlist_blocklist_list_allowed_identifiers(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AllowlistBlocklistListAllowedIdentifiersResponse:
        """
        Get a list of all identifiers allowed to sign up to an instance

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AllowlistBlocklistListAllowedIdentifiersResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.allow_list_block_list.allowlist_blocklist_list_allowed_identifiers()
        """
        _response = self._raw_client.allowlist_blocklist_list_allowed_identifiers(request_options=request_options)
        return _response.data

    def allowlist_blocklist_add_identifier_to_allow_list(
        self,
        *,
        identifier: str,
        notify: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AllowlistIdentifier:
        """
        Create an identifier allowed to sign up to an instance

        Parameters
        ----------
        identifier : str
            The identifier to be added in the allow-list.
            This can be an email address, a phone number or a web3 wallet.

        notify : typing.Optional[bool]
            This flag denotes whether the given identifier will receive an invitation to join the application.
            Note that this only works for email address and phone number identifiers.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AllowlistIdentifier
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.allow_list_block_list.allowlist_blocklist_add_identifier_to_allow_list(
            identifier="identifier",
        )
        """
        _response = self._raw_client.allowlist_blocklist_add_identifier_to_allow_list(
            identifier=identifier, notify=notify, request_options=request_options
        )
        return _response.data

    def allowlist_blocklist_delete_identifier(
        self, identifier_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeletedObject:
        """
        Delete an identifier from the instance allow-list

        Parameters
        ----------
        identifier_id : str
            The ID of the identifier to delete from the allow-list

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
        client.allow_list_block_list.allowlist_blocklist_delete_identifier(
            identifier_id="identifier_id",
        )
        """
        _response = self._raw_client.allowlist_blocklist_delete_identifier(
            identifier_id, request_options=request_options
        )
        return _response.data

    def allowlist_blocklist_list_blocked_identifiers(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BlocklistIdentifiers:
        """
        Get a list of all identifiers which are not allowed to access an instance

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BlocklistIdentifiers
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.allow_list_block_list.allowlist_blocklist_list_blocked_identifiers()
        """
        _response = self._raw_client.allowlist_blocklist_list_blocked_identifiers(request_options=request_options)
        return _response.data

    def allowlist_blocklist_add_identifier(
        self, *, identifier: str, request_options: typing.Optional[RequestOptions] = None
    ) -> BlocklistIdentifier:
        """
        Create an identifier that is blocked from accessing an instance

        Parameters
        ----------
        identifier : str
            The identifier to be added in the block-list.
            This can be an email address, a phone number or a web3 wallet.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BlocklistIdentifier
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.allow_list_block_list.allowlist_blocklist_add_identifier(
            identifier="identifier",
        )
        """
        _response = self._raw_client.allowlist_blocklist_add_identifier(
            identifier=identifier, request_options=request_options
        )
        return _response.data

    def allowlist_blocklist_delete_identifier_from_blocklist(
        self, identifier_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeletedObject:
        """
        Delete an identifier from the instance block-list

        Parameters
        ----------
        identifier_id : str
            The ID of the identifier to delete from the block-list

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
        client.allow_list_block_list.allowlist_blocklist_delete_identifier_from_blocklist(
            identifier_id="identifier_id",
        )
        """
        _response = self._raw_client.allowlist_blocklist_delete_identifier_from_blocklist(
            identifier_id, request_options=request_options
        )
        return _response.data


class AsyncAllowListBlockListClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAllowListBlockListClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAllowListBlockListClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAllowListBlockListClient
        """
        return self._raw_client

    async def allowlist_blocklist_list_allowed_identifiers(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AllowlistBlocklistListAllowedIdentifiersResponse:
        """
        Get a list of all identifiers allowed to sign up to an instance

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AllowlistBlocklistListAllowedIdentifiersResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.allow_list_block_list.allowlist_blocklist_list_allowed_identifiers()


        asyncio.run(main())
        """
        _response = await self._raw_client.allowlist_blocklist_list_allowed_identifiers(request_options=request_options)
        return _response.data

    async def allowlist_blocklist_add_identifier_to_allow_list(
        self,
        *,
        identifier: str,
        notify: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AllowlistIdentifier:
        """
        Create an identifier allowed to sign up to an instance

        Parameters
        ----------
        identifier : str
            The identifier to be added in the allow-list.
            This can be an email address, a phone number or a web3 wallet.

        notify : typing.Optional[bool]
            This flag denotes whether the given identifier will receive an invitation to join the application.
            Note that this only works for email address and phone number identifiers.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AllowlistIdentifier
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.allow_list_block_list.allowlist_blocklist_add_identifier_to_allow_list(
                identifier="identifier",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.allowlist_blocklist_add_identifier_to_allow_list(
            identifier=identifier, notify=notify, request_options=request_options
        )
        return _response.data

    async def allowlist_blocklist_delete_identifier(
        self, identifier_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeletedObject:
        """
        Delete an identifier from the instance allow-list

        Parameters
        ----------
        identifier_id : str
            The ID of the identifier to delete from the allow-list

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
            await client.allow_list_block_list.allowlist_blocklist_delete_identifier(
                identifier_id="identifier_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.allowlist_blocklist_delete_identifier(
            identifier_id, request_options=request_options
        )
        return _response.data

    async def allowlist_blocklist_list_blocked_identifiers(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BlocklistIdentifiers:
        """
        Get a list of all identifiers which are not allowed to access an instance

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BlocklistIdentifiers
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.allow_list_block_list.allowlist_blocklist_list_blocked_identifiers()


        asyncio.run(main())
        """
        _response = await self._raw_client.allowlist_blocklist_list_blocked_identifiers(request_options=request_options)
        return _response.data

    async def allowlist_blocklist_add_identifier(
        self, *, identifier: str, request_options: typing.Optional[RequestOptions] = None
    ) -> BlocklistIdentifier:
        """
        Create an identifier that is blocked from accessing an instance

        Parameters
        ----------
        identifier : str
            The identifier to be added in the block-list.
            This can be an email address, a phone number or a web3 wallet.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BlocklistIdentifier
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.allow_list_block_list.allowlist_blocklist_add_identifier(
                identifier="identifier",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.allowlist_blocklist_add_identifier(
            identifier=identifier, request_options=request_options
        )
        return _response.data

    async def allowlist_blocklist_delete_identifier_from_blocklist(
        self, identifier_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeletedObject:
        """
        Delete an identifier from the instance block-list

        Parameters
        ----------
        identifier_id : str
            The ID of the identifier to delete from the block-list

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
            await client.allow_list_block_list.allowlist_blocklist_delete_identifier_from_blocklist(
                identifier_id="identifier_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.allowlist_blocklist_delete_identifier_from_blocklist(
            identifier_id, request_options=request_options
        )
        return _response.data



import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.api_response_integer import ApiResponseInteger
from ..types.api_response_sorted_set_ldap_group import ApiResponseSortedSetLdapGroup
from ..types.api_response_string import ApiResponseString
from .raw_client import AsyncRawLdapApiClient, RawLdapApiClient


class LdapApiClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawLdapApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawLdapApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawLdapApiClient
        """
        return self._raw_client

    def get_ldap_groups(
        self, *, group_name_filter: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseSortedSetLdapGroup:
        """
        Parameters
        ----------
        group_name_filter : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseSortedSetLdapGroup
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.ldap_api.get_ldap_groups(
            group_name_filter="groupNameFilter",
        )
        """
        _response = self._raw_client.get_ldap_groups(
            group_name_filter=group_name_filter, request_options=request_options
        )
        return _response.data

    def get_ldap_group_members(
        self,
        *,
        group_name_filter: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseInteger:
        """
        Parameters
        ----------
        group_name_filter : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseInteger
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.ldap_api.get_ldap_group_members(
            group_name_filter=["groupNameFilter"],
        )
        """
        _response = self._raw_client.get_ldap_group_members(
            group_name_filter=group_name_filter, request_options=request_options
        )
        return _response.data

    def get_group_prefix(self, *, request_options: typing.Optional[RequestOptions] = None) -> ApiResponseString:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseString
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.ldap_api.get_group_prefix()
        """
        _response = self._raw_client.get_group_prefix(request_options=request_options)
        return _response.data


class AsyncLdapApiClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawLdapApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawLdapApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawLdapApiClient
        """
        return self._raw_client

    async def get_ldap_groups(
        self, *, group_name_filter: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseSortedSetLdapGroup:
        """
        Parameters
        ----------
        group_name_filter : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseSortedSetLdapGroup
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.ldap_api.get_ldap_groups(
                group_name_filter="groupNameFilter",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_ldap_groups(
            group_name_filter=group_name_filter, request_options=request_options
        )
        return _response.data

    async def get_ldap_group_members(
        self,
        *,
        group_name_filter: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseInteger:
        """
        Parameters
        ----------
        group_name_filter : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseInteger
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.ldap_api.get_ldap_group_members(
                group_name_filter=["groupNameFilter"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_ldap_group_members(
            group_name_filter=group_name_filter, request_options=request_options
        )
        return _response.data

    async def get_group_prefix(self, *, request_options: typing.Optional[RequestOptions] = None) -> ApiResponseString:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseString
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.ldap_api.get_group_prefix()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_group_prefix(request_options=request_options)
        return _response.data

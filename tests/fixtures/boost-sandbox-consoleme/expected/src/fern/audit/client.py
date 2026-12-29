

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.web_response import WebResponse
from .raw_client import AsyncRawAuditClient, RawAuditClient


class AuditClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAuditClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAuditClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAuditClient
        """
        return self._raw_client

    def retrieve_a_list_of_iam_roles(
        self,
        *,
        page: typing.Optional[int] = None,
        count: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WebResponse:
        """
        Parameters
        ----------
        page : typing.Optional[int]

        count : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WebResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.audit.retrieve_a_list_of_iam_roles()
        """
        _response = self._raw_client.retrieve_a_list_of_iam_roles(
            page=page, count=count, request_options=request_options
        )
        return _response.data

    def retrieve_a_list_of_groups_with_access_to_the_specified_role(
        self, account_id: str, role_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WebResponse:
        """
        Parameters
        ----------
        account_id : str

        role_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WebResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.audit.retrieve_a_list_of_groups_with_access_to_the_specified_role(
            account_id="account_id",
            role_name="fake_account_admin",
        )
        """
        _response = self._raw_client.retrieve_a_list_of_groups_with_access_to_the_specified_role(
            account_id, role_name, request_options=request_options
        )
        return _response.data


class AsyncAuditClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAuditClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAuditClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAuditClient
        """
        return self._raw_client

    async def retrieve_a_list_of_iam_roles(
        self,
        *,
        page: typing.Optional[int] = None,
        count: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WebResponse:
        """
        Parameters
        ----------
        page : typing.Optional[int]

        count : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WebResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.audit.retrieve_a_list_of_iam_roles()


        asyncio.run(main())
        """
        _response = await self._raw_client.retrieve_a_list_of_iam_roles(
            page=page, count=count, request_options=request_options
        )
        return _response.data

    async def retrieve_a_list_of_groups_with_access_to_the_specified_role(
        self, account_id: str, role_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WebResponse:
        """
        Parameters
        ----------
        account_id : str

        role_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WebResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.audit.retrieve_a_list_of_groups_with_access_to_the_specified_role(
                account_id="account_id",
                role_name="fake_account_admin",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.retrieve_a_list_of_groups_with_access_to_the_specified_role(
            account_id, role_name, request_options=request_options
        )
        return _response.data

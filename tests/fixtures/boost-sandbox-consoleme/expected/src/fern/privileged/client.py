

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.create_clone_request_response import CreateCloneRequestResponse
from .raw_client import AsyncRawPrivilegedClient, RawPrivilegedClient
from .types.clone_role_request_model_options import CloneRoleRequestModelOptions


OMIT = typing.cast(typing.Any, ...)


class PrivilegedClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawPrivilegedClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawPrivilegedClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawPrivilegedClient
        """
        return self._raw_client

    def clone_a_role(
        self,
        *,
        account_id: str,
        role_name: str,
        dest_account_id: str,
        dest_role_name: str,
        options: CloneRoleRequestModelOptions,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateCloneRequestResponse:
        """
        Parameters
        ----------
        account_id : str

        role_name : str

        dest_account_id : str

        dest_role_name : str

        options : CloneRoleRequestModelOptions

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateCloneRequestResponse
            OK

        Examples
        --------
        from fern.privileged import CloneRoleRequestModelOptions

        from fern import FernApi

        client = FernApi()
        client.privileged.clone_a_role(
            account_id="account_id",
            role_name="role_name",
            dest_account_id="dest_account_id",
            dest_role_name="dest_role_name",
            options=CloneRoleRequestModelOptions(),
        )
        """
        _response = self._raw_client.clone_a_role(
            account_id=account_id,
            role_name=role_name,
            dest_account_id=dest_account_id,
            dest_role_name=dest_role_name,
            options=options,
            request_options=request_options,
        )
        return _response.data


class AsyncPrivilegedClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawPrivilegedClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawPrivilegedClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawPrivilegedClient
        """
        return self._raw_client

    async def clone_a_role(
        self,
        *,
        account_id: str,
        role_name: str,
        dest_account_id: str,
        dest_role_name: str,
        options: CloneRoleRequestModelOptions,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateCloneRequestResponse:
        """
        Parameters
        ----------
        account_id : str

        role_name : str

        dest_account_id : str

        dest_role_name : str

        options : CloneRoleRequestModelOptions

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateCloneRequestResponse
            OK

        Examples
        --------
        import asyncio

        from fern.privileged import CloneRoleRequestModelOptions

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.privileged.clone_a_role(
                account_id="account_id",
                role_name="role_name",
                dest_account_id="dest_account_id",
                dest_role_name="dest_role_name",
                options=CloneRoleRequestModelOptions(),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.clone_a_role(
            account_id=account_id,
            role_name=role_name,
            dest_account_id=dest_account_id,
            dest_role_name=dest_role_name,
            options=options,
            request_options=request_options,
        )
        return _response.data

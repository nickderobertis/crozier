

import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.role_ref import RoleRef
from ..types.service_account_list_response import ServiceAccountListResponse
from ..types.service_account_response import ServiceAccountResponse
from .raw_client import AsyncRawServiceAccountsClient, RawServiceAccountsClient


OMIT = typing.cast(typing.Any, ...)


class ServiceAccountsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawServiceAccountsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawServiceAccountsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawServiceAccountsClient
        """
        return self._raw_client

    def list_service_accounts(
        self, *, application_name: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> ServiceAccountListResponse:
        """
        Parameters
        ----------
        application_name : typing.Optional[str]
            Filter by application name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServiceAccountListResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.service_accounts.list_service_accounts()
        """
        _response = self._raw_client.list_service_accounts(
            application_name=application_name, request_options=request_options
        )
        return _response.data

    def create_service_account(
        self,
        *,
        name: str,
        application_name: str,
        role_ref: RoleRef,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ServiceAccountResponse:
        """
        Parameters
        ----------
        name : str

        application_name : str
            Application name this service account belongs to

        role_ref : RoleRef

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServiceAccountResponse
            Created

        Examples
        --------
        from fern import FernApi, RoleRef

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.service_accounts.create_service_account(
            name="name",
            application_name="applicationName",
            role_ref=RoleRef(
                kind="kind",
                name="name",
            ),
        )
        """
        _response = self._raw_client.create_service_account(
            name=name, application_name=application_name, role_ref=role_ref, request_options=request_options
        )
        return _response.data

    def create_service_account_from_yaml(
        self,
        *,
        serviceaccount: typing.Optional[core.File] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ServiceAccountResponse:
        """
        The YAML file must include metadata.applicationName (application name this service account belongs to),
        metadata.name (service account name), and roleRef with a name. Example:
        kind: ServiceAccount
        metadata:
          name: my-sa
          applicationName: my-app
        roleRef:
          kind: Role
          name: microservice

        Parameters
        ----------
        serviceaccount : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServiceAccountResponse
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.service_accounts.create_service_account_from_yaml()
        """
        _response = self._raw_client.create_service_account_from_yaml(
            serviceaccount=serviceaccount, request_options=request_options
        )
        return _response.data

    def get_service_account(
        self, app_name: str, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ServiceAccountResponse:
        """
        Parameters
        ----------
        app_name : str
            Application name

        name : str
            ServiceAccount name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServiceAccountResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.service_accounts.get_service_account(
            app_name="appName",
            name="name",
        )
        """
        _response = self._raw_client.get_service_account(app_name, name, request_options=request_options)
        return _response.data

    def delete_service_account(
        self, app_name: str, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        app_name : str
            Application name

        name : str
            ServiceAccount name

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
        client.service_accounts.delete_service_account(
            app_name="appName",
            name="name",
        )
        """
        _response = self._raw_client.delete_service_account(app_name, name, request_options=request_options)
        return _response.data

    def update_service_account(
        self,
        app_name: str,
        name_: str,
        *,
        name: str,
        application_name: str,
        role_ref: RoleRef,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ServiceAccountResponse:
        """
        Parameters
        ----------
        app_name : str
            Application name

        name_ : str
            ServiceAccount name

        name : str

        application_name : str
            Application name this service account belongs to

        role_ref : RoleRef

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServiceAccountResponse
            Success

        Examples
        --------
        from fern import FernApi, RoleRef

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.service_accounts.update_service_account(
            app_name="appName",
            name_="name",
            name="name",
            application_name="applicationName",
            role_ref=RoleRef(
                kind="kind",
                name="name",
            ),
        )
        """
        _response = self._raw_client.update_service_account(
            app_name,
            name_,
            name=name,
            application_name=application_name,
            role_ref=role_ref,
            request_options=request_options,
        )
        return _response.data

    def update_service_account_from_yaml(
        self,
        app_name: str,
        name: str,
        *,
        serviceaccount: typing.Optional[core.File] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ServiceAccountResponse:
        """
        Parameters
        ----------
        app_name : str
            Application name

        name : str
            ServiceAccount name

        serviceaccount : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServiceAccountResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.service_accounts.update_service_account_from_yaml(
            app_name="appName",
            name="name",
        )
        """
        _response = self._raw_client.update_service_account_from_yaml(
            app_name, name, serviceaccount=serviceaccount, request_options=request_options
        )
        return _response.data


class AsyncServiceAccountsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawServiceAccountsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawServiceAccountsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawServiceAccountsClient
        """
        return self._raw_client

    async def list_service_accounts(
        self, *, application_name: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> ServiceAccountListResponse:
        """
        Parameters
        ----------
        application_name : typing.Optional[str]
            Filter by application name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServiceAccountListResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.service_accounts.list_service_accounts()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_service_accounts(
            application_name=application_name, request_options=request_options
        )
        return _response.data

    async def create_service_account(
        self,
        *,
        name: str,
        application_name: str,
        role_ref: RoleRef,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ServiceAccountResponse:
        """
        Parameters
        ----------
        name : str

        application_name : str
            Application name this service account belongs to

        role_ref : RoleRef

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServiceAccountResponse
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, RoleRef

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.service_accounts.create_service_account(
                name="name",
                application_name="applicationName",
                role_ref=RoleRef(
                    kind="kind",
                    name="name",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_service_account(
            name=name, application_name=application_name, role_ref=role_ref, request_options=request_options
        )
        return _response.data

    async def create_service_account_from_yaml(
        self,
        *,
        serviceaccount: typing.Optional[core.File] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ServiceAccountResponse:
        """
        The YAML file must include metadata.applicationName (application name this service account belongs to),
        metadata.name (service account name), and roleRef with a name. Example:
        kind: ServiceAccount
        metadata:
          name: my-sa
          applicationName: my-app
        roleRef:
          kind: Role
          name: microservice

        Parameters
        ----------
        serviceaccount : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServiceAccountResponse
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.service_accounts.create_service_account_from_yaml()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_service_account_from_yaml(
            serviceaccount=serviceaccount, request_options=request_options
        )
        return _response.data

    async def get_service_account(
        self, app_name: str, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ServiceAccountResponse:
        """
        Parameters
        ----------
        app_name : str
            Application name

        name : str
            ServiceAccount name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServiceAccountResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.service_accounts.get_service_account(
                app_name="appName",
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_service_account(app_name, name, request_options=request_options)
        return _response.data

    async def delete_service_account(
        self, app_name: str, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        app_name : str
            Application name

        name : str
            ServiceAccount name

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
            await client.service_accounts.delete_service_account(
                app_name="appName",
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_service_account(app_name, name, request_options=request_options)
        return _response.data

    async def update_service_account(
        self,
        app_name: str,
        name_: str,
        *,
        name: str,
        application_name: str,
        role_ref: RoleRef,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ServiceAccountResponse:
        """
        Parameters
        ----------
        app_name : str
            Application name

        name_ : str
            ServiceAccount name

        name : str

        application_name : str
            Application name this service account belongs to

        role_ref : RoleRef

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServiceAccountResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, RoleRef

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.service_accounts.update_service_account(
                app_name="appName",
                name_="name",
                name="name",
                application_name="applicationName",
                role_ref=RoleRef(
                    kind="kind",
                    name="name",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_service_account(
            app_name,
            name_,
            name=name,
            application_name=application_name,
            role_ref=role_ref,
            request_options=request_options,
        )
        return _response.data

    async def update_service_account_from_yaml(
        self,
        app_name: str,
        name: str,
        *,
        serviceaccount: typing.Optional[core.File] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ServiceAccountResponse:
        """
        Parameters
        ----------
        app_name : str
            Application name

        name : str
            ServiceAccount name

        serviceaccount : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServiceAccountResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.service_accounts.update_service_account_from_yaml(
                app_name="appName",
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_service_account_from_yaml(
            app_name, name, serviceaccount=serviceaccount, request_options=request_options
        )
        return _response.data

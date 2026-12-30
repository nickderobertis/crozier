

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.database_token_description import DatabaseTokenDescription
from ..types.database_token_expires_at import DatabaseTokenExpiresAt
from ..types.database_token_permissions import DatabaseTokenPermissions
from ..types.uuid_v4 import UuidV4
from .raw_client import AsyncRawDatabaseTokensClient, RawDatabaseTokensClient
from .types.create_database_token_response import CreateDatabaseTokenResponse
from .types.get_database_token_response import GetDatabaseTokenResponse
from .types.get_database_tokens_response_item import GetDatabaseTokensResponseItem
from .types.update_database_token_response import UpdateDatabaseTokenResponse


OMIT = typing.cast(typing.Any, ...)


class DatabaseTokensClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDatabaseTokensClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDatabaseTokensClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDatabaseTokensClient
        """
        return self._raw_client

    def get_database_tokens(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[GetDatabaseTokensResponseItem]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GetDatabaseTokensResponseItem]
            The database tokens were successfully retrieved

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.database_tokens.get_database_tokens()
        """
        _response = self._raw_client.get_database_tokens(request_options=request_options)
        return _response.data

    def create_database_token(
        self,
        *,
        description: DatabaseTokenDescription,
        permissions: typing.Optional[DatabaseTokenPermissions] = OMIT,
        expires_at: typing.Optional[DatabaseTokenExpiresAt] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateDatabaseTokenResponse:
        """
        Create a database token for a cluster.

        The token returned on the `accessToken` property in the response can be used to authenticate query and write requests to the cluster.

        ### Notable behaviors

        - InfluxDB might take some time--from a few seconds to a few minutes--to activate and synchronize new tokens. If a new database token doesn't immediately work (you receive a `401 Unauthorized` error) for querying or writing, wait and then try your request again.

        - Token strings are viewable _only_ on token creation and aren't stored by InfluxDB; you can't recover a lost token.

        #### Store secure tokens in a secret store

        We recommend storing database tokens in a **secure secret store**.
        For example, see how to authenticate Telegraf using tokens in your OS secret store.

        If you lose a token, delete the token from InfluxDB and create a new one.

        Parameters
        ----------
        description : DatabaseTokenDescription

        permissions : typing.Optional[DatabaseTokenPermissions]

        expires_at : typing.Optional[DatabaseTokenExpiresAt]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateDatabaseTokenResponse
            The database token was successfully created

        Examples
        --------
        from fern import DatabaseTokenPermission, FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.database_tokens.create_database_token(
            description="Limited Access Token",
            permissions=[
                DatabaseTokenPermission(
                    action="read",
                    resource="DatabaseOne",
                ),
                DatabaseTokenPermission(
                    action="write",
                    resource="DatabaseTwo",
                ),
            ],
        )
        """
        _response = self._raw_client.create_database_token(
            description=description, permissions=permissions, expires_at=expires_at, request_options=request_options
        )
        return _response.data

    def get_database_token(
        self, token_id: UuidV4, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetDatabaseTokenResponse:
        """
        Parameters
        ----------
        token_id : UuidV4
            The ID of the database token to get

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetDatabaseTokenResponse
            The database token was successfully retrieved.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.database_tokens.get_database_token(
            token_id="11111111-1111-4111-8111-111111111111",
        )
        """
        _response = self._raw_client.get_database_token(token_id, request_options=request_options)
        return _response.data

    def delete_database_token(
        self, token_id: UuidV4, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        token_id : UuidV4
            The ID of the database token to delete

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
        client.database_tokens.delete_database_token(
            token_id="11111111-1111-4111-8111-111111111111",
        )
        """
        _response = self._raw_client.delete_database_token(token_id, request_options=request_options)
        return _response.data

    def update_database_token(
        self,
        token_id: UuidV4,
        *,
        description: typing.Optional[DatabaseTokenDescription] = OMIT,
        permissions: typing.Optional[DatabaseTokenPermissions] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateDatabaseTokenResponse:
        """
        Parameters
        ----------
        token_id : UuidV4
            The ID of the database token to update

        description : typing.Optional[DatabaseTokenDescription]

        permissions : typing.Optional[DatabaseTokenPermissions]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateDatabaseTokenResponse
            The database token was successfully updated

        Examples
        --------
        from fern import DatabaseTokenPermission, FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.database_tokens.update_database_token(
            token_id="11111111-1111-4111-8111-111111111111",
            description="Updated Limited Access Token",
            permissions=[
                DatabaseTokenPermission(
                    action="write",
                    resource="DatabaseOne",
                ),
                DatabaseTokenPermission(
                    action="read",
                    resource="DatabaseTwo",
                ),
                DatabaseTokenPermission(
                    action="write",
                    resource="DatabaseThree",
                ),
            ],
        )
        """
        _response = self._raw_client.update_database_token(
            token_id, description=description, permissions=permissions, request_options=request_options
        )
        return _response.data


class AsyncDatabaseTokensClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDatabaseTokensClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDatabaseTokensClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDatabaseTokensClient
        """
        return self._raw_client

    async def get_database_tokens(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[GetDatabaseTokensResponseItem]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GetDatabaseTokensResponseItem]
            The database tokens were successfully retrieved

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.database_tokens.get_database_tokens()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_database_tokens(request_options=request_options)
        return _response.data

    async def create_database_token(
        self,
        *,
        description: DatabaseTokenDescription,
        permissions: typing.Optional[DatabaseTokenPermissions] = OMIT,
        expires_at: typing.Optional[DatabaseTokenExpiresAt] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateDatabaseTokenResponse:
        """
        Create a database token for a cluster.

        The token returned on the `accessToken` property in the response can be used to authenticate query and write requests to the cluster.

        ### Notable behaviors

        - InfluxDB might take some time--from a few seconds to a few minutes--to activate and synchronize new tokens. If a new database token doesn't immediately work (you receive a `401 Unauthorized` error) for querying or writing, wait and then try your request again.

        - Token strings are viewable _only_ on token creation and aren't stored by InfluxDB; you can't recover a lost token.

        #### Store secure tokens in a secret store

        We recommend storing database tokens in a **secure secret store**.
        For example, see how to authenticate Telegraf using tokens in your OS secret store.

        If you lose a token, delete the token from InfluxDB and create a new one.

        Parameters
        ----------
        description : DatabaseTokenDescription

        permissions : typing.Optional[DatabaseTokenPermissions]

        expires_at : typing.Optional[DatabaseTokenExpiresAt]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateDatabaseTokenResponse
            The database token was successfully created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, DatabaseTokenPermission

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.database_tokens.create_database_token(
                description="Limited Access Token",
                permissions=[
                    DatabaseTokenPermission(
                        action="read",
                        resource="DatabaseOne",
                    ),
                    DatabaseTokenPermission(
                        action="write",
                        resource="DatabaseTwo",
                    ),
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_database_token(
            description=description, permissions=permissions, expires_at=expires_at, request_options=request_options
        )
        return _response.data

    async def get_database_token(
        self, token_id: UuidV4, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetDatabaseTokenResponse:
        """
        Parameters
        ----------
        token_id : UuidV4
            The ID of the database token to get

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetDatabaseTokenResponse
            The database token was successfully retrieved.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.database_tokens.get_database_token(
                token_id="11111111-1111-4111-8111-111111111111",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_database_token(token_id, request_options=request_options)
        return _response.data

    async def delete_database_token(
        self, token_id: UuidV4, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        token_id : UuidV4
            The ID of the database token to delete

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
            await client.database_tokens.delete_database_token(
                token_id="11111111-1111-4111-8111-111111111111",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_database_token(token_id, request_options=request_options)
        return _response.data

    async def update_database_token(
        self,
        token_id: UuidV4,
        *,
        description: typing.Optional[DatabaseTokenDescription] = OMIT,
        permissions: typing.Optional[DatabaseTokenPermissions] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateDatabaseTokenResponse:
        """
        Parameters
        ----------
        token_id : UuidV4
            The ID of the database token to update

        description : typing.Optional[DatabaseTokenDescription]

        permissions : typing.Optional[DatabaseTokenPermissions]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateDatabaseTokenResponse
            The database token was successfully updated

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, DatabaseTokenPermission

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.database_tokens.update_database_token(
                token_id="11111111-1111-4111-8111-111111111111",
                description="Updated Limited Access Token",
                permissions=[
                    DatabaseTokenPermission(
                        action="write",
                        resource="DatabaseOne",
                    ),
                    DatabaseTokenPermission(
                        action="read",
                        resource="DatabaseTwo",
                    ),
                    DatabaseTokenPermission(
                        action="write",
                        resource="DatabaseThree",
                    ),
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_database_token(
            token_id, description=description, permissions=permissions, request_options=request_options
        )
        return _response.data

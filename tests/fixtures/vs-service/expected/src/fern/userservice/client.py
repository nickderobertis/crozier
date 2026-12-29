

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.google_protobuf_empty import GoogleProtobufEmpty
from ..types.user_v1batch_get_users_response import UserV1BatchGetUsersResponse
from ..types.user_v1change_nickname_response import UserV1ChangeNicknameResponse
from ..types.user_v1search_users_response import UserV1SearchUsersResponse
from ..types.user_v1user import UserV1User
from .raw_client import AsyncRawUserserviceClient, RawUserserviceClient


OMIT = typing.cast(typing.Any, ...)


class UserserviceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawUserserviceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawUserserviceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawUserserviceClient
        """
        return self._raw_client

    def searchusers(
        self, *, query: str, request_options: typing.Optional[RequestOptions] = None
    ) -> UserV1SearchUsersResponse:
        """
        Errors:
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        query : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserV1SearchUsersResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.userservice.searchusers(
            query="query",
        )
        """
        _response = self._raw_client.searchusers(query=query, request_options=request_options)
        return _response.data

    def getuser(self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> UserV1User:
        """
        Errors:
           - NOT_FOUND (404): user not found
           - INTERNAL (500): database failure

        Parameters
        ----------
        user_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserV1User
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.userservice.getuser(
            user_id="user_id",
        )
        """
        _response = self._raw_client.getuser(user_id, request_options=request_options)
        return _response.data

    def updateavatar(
        self,
        user_id_path_param: str,
        *,
        avatar: str,
        user_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GoogleProtobufEmpty:
        """
        Avatar must be at most 3MB and exactly 512x512 pixels; converted to WebP internally.

         Errors:
           - INVALID_ARGUMENT (400): avatar is empty; exceeds 3MB; invalid dimensions (must be 512x512)
           - PERMISSION_DENIED (403): cannot update another user's avatar
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): image processing, storage, or SSO failure

        Parameters
        ----------
        user_id_path_param : str

        avatar : str

        user_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GoogleProtobufEmpty
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.userservice.updateavatar(
            user_id_path_param="user_id",
            avatar="avatar",
            user_id="user_id",
        )
        """
        _response = self._raw_client.updateavatar(
            user_id_path_param, avatar=avatar, user_id=user_id, request_options=request_options
        )
        return _response.data

    def changenickname(
        self,
        user_id_path_param: str,
        *,
        user_id: str,
        new_nickname: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UserV1ChangeNicknameResponse:
        """
        Nickname must be 1-15 alphanumeric/underscore/dash characters.
         Change is subject to a 6-month cooldown per user.

         Errors:
           - INVALID_ARGUMENT (400): invalid nickname format; new nickname same as current
           - PERMISSION_DENIED (403): cannot change another user's nickname
           - FAILED_PRECONDITION (400): nickname change on cooldown; response includes next allowed date
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        user_id_path_param : str

        user_id : str

        new_nickname : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserV1ChangeNicknameResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.userservice.changenickname(
            user_id_path_param="user_id",
            user_id="user_id",
            new_nickname="new_nickname",
        )
        """
        _response = self._raw_client.changenickname(
            user_id_path_param, user_id=user_id, new_nickname=new_nickname, request_options=request_options
        )
        return _response.data

    def batchgetusers(
        self,
        *,
        user_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UserV1BatchGetUsersResponse:
        """
        Returns only the users that were found; missing IDs are silently omitted.

         Errors:
           - INVALID_ARGUMENT (400): user_ids is empty or has more than 100 entries
           - INTERNAL (500): database failure

        Parameters
        ----------
        user_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            At least 1 and at most 100 user IDs.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserV1BatchGetUsersResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.userservice.batchgetusers(
            user_ids=["user_ids"],
        )
        """
        _response = self._raw_client.batchgetusers(user_ids=user_ids, request_options=request_options)
        return _response.data


class AsyncUserserviceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawUserserviceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawUserserviceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawUserserviceClient
        """
        return self._raw_client

    async def searchusers(
        self, *, query: str, request_options: typing.Optional[RequestOptions] = None
    ) -> UserV1SearchUsersResponse:
        """
        Errors:
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        query : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserV1SearchUsersResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.userservice.searchusers(
                query="query",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.searchusers(query=query, request_options=request_options)
        return _response.data

    async def getuser(self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> UserV1User:
        """
        Errors:
           - NOT_FOUND (404): user not found
           - INTERNAL (500): database failure

        Parameters
        ----------
        user_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserV1User
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.userservice.getuser(
                user_id="user_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.getuser(user_id, request_options=request_options)
        return _response.data

    async def updateavatar(
        self,
        user_id_path_param: str,
        *,
        avatar: str,
        user_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GoogleProtobufEmpty:
        """
        Avatar must be at most 3MB and exactly 512x512 pixels; converted to WebP internally.

         Errors:
           - INVALID_ARGUMENT (400): avatar is empty; exceeds 3MB; invalid dimensions (must be 512x512)
           - PERMISSION_DENIED (403): cannot update another user's avatar
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): image processing, storage, or SSO failure

        Parameters
        ----------
        user_id_path_param : str

        avatar : str

        user_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GoogleProtobufEmpty
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.userservice.updateavatar(
                user_id_path_param="user_id",
                avatar="avatar",
                user_id="user_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.updateavatar(
            user_id_path_param, avatar=avatar, user_id=user_id, request_options=request_options
        )
        return _response.data

    async def changenickname(
        self,
        user_id_path_param: str,
        *,
        user_id: str,
        new_nickname: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UserV1ChangeNicknameResponse:
        """
        Nickname must be 1-15 alphanumeric/underscore/dash characters.
         Change is subject to a 6-month cooldown per user.

         Errors:
           - INVALID_ARGUMENT (400): invalid nickname format; new nickname same as current
           - PERMISSION_DENIED (403): cannot change another user's nickname
           - FAILED_PRECONDITION (400): nickname change on cooldown; response includes next allowed date
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        user_id_path_param : str

        user_id : str

        new_nickname : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserV1ChangeNicknameResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.userservice.changenickname(
                user_id_path_param="user_id",
                user_id="user_id",
                new_nickname="new_nickname",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.changenickname(
            user_id_path_param, user_id=user_id, new_nickname=new_nickname, request_options=request_options
        )
        return _response.data

    async def batchgetusers(
        self,
        *,
        user_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UserV1BatchGetUsersResponse:
        """
        Returns only the users that were found; missing IDs are silently omitted.

         Errors:
           - INVALID_ARGUMENT (400): user_ids is empty or has more than 100 entries
           - INTERNAL (500): database failure

        Parameters
        ----------
        user_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            At least 1 and at most 100 user IDs.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserV1BatchGetUsersResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.userservice.batchgetusers(
                user_ids=["user_ids"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.batchgetusers(user_ids=user_ids, request_options=request_options)
        return _response.data

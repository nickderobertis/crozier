

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.group_name_model import GroupNameModel
from ..types.simple_group_with_users_model import SimpleGroupWithUsersModel
from ..types.simple_user_group_model import SimpleUserGroupModel
from ..types.user_password_model import UserPasswordModel
from ..types.username_model import UsernameModel
from .raw_client import AsyncRawFileUserAccountManagementApiClient, RawFileUserAccountManagementApiClient


OMIT = typing.cast(typing.Any, ...)


class FileUserAccountManagementApiClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawFileUserAccountManagementApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawFileUserAccountManagementApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawFileUserAccountManagementApiClient
        """
        return self._raw_client

    def update_groups_for_user(
        self,
        *,
        username: typing.Optional[str] = OMIT,
        group_list: typing.Optional[typing.Sequence[str]] = OMIT,
        group_list_in: typing.Optional[typing.Sequence[str]] = OMIT,
        group_list_out: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        username : typing.Optional[str]

        group_list : typing.Optional[typing.Sequence[str]]

        group_list_in : typing.Optional[typing.Sequence[str]]

        group_list_out : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.file_user_account_management_api.update_groups_for_user()
        """
        _response = self._raw_client.update_groups_for_user(
            username=username,
            group_list=group_list,
            group_list_in=group_list_in,
            group_list_out=group_list_out,
            request_options=request_options,
        )
        return _response.data

    def change_user_password(
        self,
        *,
        username: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        username : typing.Optional[str]

        password : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.file_user_account_management_api.change_user_password()
        """
        _response = self._raw_client.change_user_password(
            username=username, password=password, request_options=request_options
        )
        return _response.data

    def create_file_users_in_bulk(
        self,
        *,
        username_expression: typing.Optional[str] = OMIT,
        start_n: typing.Optional[int] = OMIT,
        end_n: typing.Optional[int] = OMIT,
        group_list: typing.Optional[typing.Sequence[str]] = OMIT,
        group_list_in: typing.Optional[typing.Sequence[str]] = OMIT,
        group_list_out: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[UserPasswordModel]:
        """
        Parameters
        ----------
        username_expression : typing.Optional[str]

        start_n : typing.Optional[int]

        end_n : typing.Optional[int]

        group_list : typing.Optional[typing.Sequence[str]]

        group_list_in : typing.Optional[typing.Sequence[str]]

        group_list_out : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[UserPasswordModel]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.file_user_account_management_api.create_file_users_in_bulk()
        """
        _response = self._raw_client.create_file_users_in_bulk(
            username_expression=username_expression,
            start_n=start_n,
            end_n=end_n,
            group_list=group_list,
            group_list_in=group_list_in,
            group_list_out=group_list_out,
            request_options=request_options,
        )
        return _response.data

    def create_or_update_file_user(
        self,
        *,
        username: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        group_list: typing.Optional[typing.Sequence[str]] = OMIT,
        group_list_in: typing.Optional[typing.Sequence[str]] = OMIT,
        group_list_out: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        username : typing.Optional[str]

        password : typing.Optional[str]

        group_list : typing.Optional[typing.Sequence[str]]

        group_list_in : typing.Optional[typing.Sequence[str]]

        group_list_out : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.file_user_account_management_api.create_or_update_file_user()
        """
        _response = self._raw_client.create_or_update_file_user(
            username=username,
            password=password,
            group_list=group_list,
            group_list_in=group_list_in,
            group_list_out=group_list_out,
            request_options=request_options,
        )
        return _response.data

    def get_users_in_group(
        self, group: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SimpleGroupWithUsersModel:
        """
        Parameters
        ----------
        group : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SimpleGroupWithUsersModel
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.file_user_account_management_api.get_users_in_group(
            group="group",
        )
        """
        _response = self._raw_client.get_users_in_group(group, request_options=request_options)
        return _response.data

    def get_all_users(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[UsernameModel]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[UsernameModel]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.file_user_account_management_api.get_all_users()
        """
        _response = self._raw_client.get_all_users(request_options=request_options)
        return _response.data

    def get_all_group_names(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[GroupNameModel]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GroupNameModel]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.file_user_account_management_api.get_all_group_names()
        """
        _response = self._raw_client.get_all_group_names(request_options=request_options)
        return _response.data

    def get_groups_for_users(
        self, username: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SimpleUserGroupModel:
        """
        Parameters
        ----------
        username : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SimpleUserGroupModel
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.file_user_account_management_api.get_groups_for_users(
            username="username",
        )
        """
        _response = self._raw_client.get_groups_for_users(username, request_options=request_options)
        return _response.data

    def delete_user(self, username: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        username : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.file_user_account_management_api.delete_user(
            username="username",
        )
        """
        _response = self._raw_client.delete_user(username, request_options=request_options)
        return _response.data


class AsyncFileUserAccountManagementApiClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawFileUserAccountManagementApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawFileUserAccountManagementApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFileUserAccountManagementApiClient
        """
        return self._raw_client

    async def update_groups_for_user(
        self,
        *,
        username: typing.Optional[str] = OMIT,
        group_list: typing.Optional[typing.Sequence[str]] = OMIT,
        group_list_in: typing.Optional[typing.Sequence[str]] = OMIT,
        group_list_out: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        username : typing.Optional[str]

        group_list : typing.Optional[typing.Sequence[str]]

        group_list_in : typing.Optional[typing.Sequence[str]]

        group_list_out : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.file_user_account_management_api.update_groups_for_user()


        asyncio.run(main())
        """
        _response = await self._raw_client.update_groups_for_user(
            username=username,
            group_list=group_list,
            group_list_in=group_list_in,
            group_list_out=group_list_out,
            request_options=request_options,
        )
        return _response.data

    async def change_user_password(
        self,
        *,
        username: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        username : typing.Optional[str]

        password : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.file_user_account_management_api.change_user_password()


        asyncio.run(main())
        """
        _response = await self._raw_client.change_user_password(
            username=username, password=password, request_options=request_options
        )
        return _response.data

    async def create_file_users_in_bulk(
        self,
        *,
        username_expression: typing.Optional[str] = OMIT,
        start_n: typing.Optional[int] = OMIT,
        end_n: typing.Optional[int] = OMIT,
        group_list: typing.Optional[typing.Sequence[str]] = OMIT,
        group_list_in: typing.Optional[typing.Sequence[str]] = OMIT,
        group_list_out: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[UserPasswordModel]:
        """
        Parameters
        ----------
        username_expression : typing.Optional[str]

        start_n : typing.Optional[int]

        end_n : typing.Optional[int]

        group_list : typing.Optional[typing.Sequence[str]]

        group_list_in : typing.Optional[typing.Sequence[str]]

        group_list_out : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[UserPasswordModel]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.file_user_account_management_api.create_file_users_in_bulk()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_file_users_in_bulk(
            username_expression=username_expression,
            start_n=start_n,
            end_n=end_n,
            group_list=group_list,
            group_list_in=group_list_in,
            group_list_out=group_list_out,
            request_options=request_options,
        )
        return _response.data

    async def create_or_update_file_user(
        self,
        *,
        username: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        group_list: typing.Optional[typing.Sequence[str]] = OMIT,
        group_list_in: typing.Optional[typing.Sequence[str]] = OMIT,
        group_list_out: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        username : typing.Optional[str]

        password : typing.Optional[str]

        group_list : typing.Optional[typing.Sequence[str]]

        group_list_in : typing.Optional[typing.Sequence[str]]

        group_list_out : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.file_user_account_management_api.create_or_update_file_user()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_or_update_file_user(
            username=username,
            password=password,
            group_list=group_list,
            group_list_in=group_list_in,
            group_list_out=group_list_out,
            request_options=request_options,
        )
        return _response.data

    async def get_users_in_group(
        self, group: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SimpleGroupWithUsersModel:
        """
        Parameters
        ----------
        group : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SimpleGroupWithUsersModel
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.file_user_account_management_api.get_users_in_group(
                group="group",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_users_in_group(group, request_options=request_options)
        return _response.data

    async def get_all_users(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[UsernameModel]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[UsernameModel]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.file_user_account_management_api.get_all_users()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_users(request_options=request_options)
        return _response.data

    async def get_all_group_names(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[GroupNameModel]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GroupNameModel]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.file_user_account_management_api.get_all_group_names()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_group_names(request_options=request_options)
        return _response.data

    async def get_groups_for_users(
        self, username: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SimpleUserGroupModel:
        """
        Parameters
        ----------
        username : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SimpleUserGroupModel
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.file_user_account_management_api.get_groups_for_users(
                username="username",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_groups_for_users(username, request_options=request_options)
        return _response.data

    async def delete_user(self, username: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        username : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.file_user_account_management_api.delete_user(
                username="username",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_user(username, request_options=request_options)
        return _response.data

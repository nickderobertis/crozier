

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.user import User
from .raw_client import AsyncRawUserClient, RawUserClient


class UserClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawUserClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawUserClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawUserClient
        """
        return self._raw_client

    def get_user_contact_configuration_value_by_key(
        self,
        *,
        key: str,
        contact_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        <b>Roles Required:</b> api-access,user<br>

        Parameters
        ----------
        key : str

        contact_id : typing.Optional[str]
            Target contact to fetch value for. Limited to self and contact user is aobo

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.user.get_user_contact_configuration_value_by_key(
            key="key",
        )
        """
        _response = self._raw_client.get_user_contact_configuration_value_by_key(
            key=key, contact_id=contact_id, request_options=request_options
        )
        return _response.data

    def set_user_contact_configuration_value_by_key(
        self, *, key: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        <b>Roles Required:</b> api-access,user<br>

        Parameters
        ----------
        key : str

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
            base_url="https://yourhost.com/path/to/api",
        )
        client.user.set_user_contact_configuration_value_by_key(
            key="key",
        )
        """
        _response = self._raw_client.set_user_contact_configuration_value_by_key(
            key=key, request_options=request_options
        )
        return _response.data

    def delete_user_contact_configuration_entry_by_key(
        self, *, key: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        <b>Roles Required:</b> api-access,user<br>

        Parameters
        ----------
        key : str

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
            base_url="https://yourhost.com/path/to/api",
        )
        client.user.delete_user_contact_configuration_entry_by_key(
            key="key",
        )
        """
        _response = self._raw_client.delete_user_contact_configuration_entry_by_key(
            key=key, request_options=request_options
        )
        return _response.data

    def get_global_configuration_value_by_key(
        self, *, key: str, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        <b>Roles Required:</b> api-access,user<br>

        Parameters
        ----------
        key : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.user.get_global_configuration_value_by_key(
            key="key",
        )
        """
        _response = self._raw_client.get_global_configuration_value_by_key(key=key, request_options=request_options)
        return _response.data

    def set_global_configuration_value_by_key(
        self, *, key: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        <b>Roles Required:</b> api-access,user<br>

        Parameters
        ----------
        key : str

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
            base_url="https://yourhost.com/path/to/api",
        )
        client.user.set_global_configuration_value_by_key(
            key="key",
        )
        """
        _response = self._raw_client.set_global_configuration_value_by_key(key=key, request_options=request_options)
        return _response.data

    def delete_global_configuration_value_by_key(
        self, *, key: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        <b>Roles Required:</b> api-access,user<br>

        Parameters
        ----------
        key : str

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
            base_url="https://yourhost.com/path/to/api",
        )
        client.user.delete_global_configuration_value_by_key(
            key="key",
        )
        """
        _response = self._raw_client.delete_global_configuration_value_by_key(key=key, request_options=request_options)
        return _response.data

    def find_global_configuration_direct_subnode_keys_for_given_key(
        self, *, key: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[str]:
        """
        <b>Roles Required:</b> api-access,user<br>

        Parameters
        ----------
        key : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.user.find_global_configuration_direct_subnode_keys_for_given_key(
            key="key",
        )
        """
        _response = self._raw_client.find_global_configuration_direct_subnode_keys_for_given_key(
            key=key, request_options=request_options
        )
        return _response.data

    def get_executive_doctors_working_for(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[str]:
        """
        <b>Roles Required:</b> api-access,user<br>Retrieves the contact ids of the executive doctors the current user is working for

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.user.get_executive_doctors_working_for()
        """
        _response = self._raw_client.get_executive_doctors_working_for(request_options=request_options)
        return _response.data

    def get_user_info(
        self,
        *,
        resolve_via_keycloak: typing.Optional[bool] = None,
        target_user_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> User:
        """
        <b>Roles Required:</b> api-access<br>Get User information

        Parameters
        ----------
        resolve_via_keycloak : typing.Optional[bool]
            If true resolve info via keycloak, by default resolves via token

        target_user_id : typing.Optional[str]
            Target user (only ict-administrator) (implies resolveViaKeycloak)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        User
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.user.get_user_info()
        """
        _response = self._raw_client.get_user_info(
            resolve_via_keycloak=resolve_via_keycloak, target_user_id=target_user_id, request_options=request_options
        )
        return _response.data


class AsyncUserClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawUserClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawUserClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawUserClient
        """
        return self._raw_client

    async def get_user_contact_configuration_value_by_key(
        self,
        *,
        key: str,
        contact_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        <b>Roles Required:</b> api-access,user<br>

        Parameters
        ----------
        key : str

        contact_id : typing.Optional[str]
            Target contact to fetch value for. Limited to self and contact user is aobo

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.user.get_user_contact_configuration_value_by_key(
                key="key",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_user_contact_configuration_value_by_key(
            key=key, contact_id=contact_id, request_options=request_options
        )
        return _response.data

    async def set_user_contact_configuration_value_by_key(
        self, *, key: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        <b>Roles Required:</b> api-access,user<br>

        Parameters
        ----------
        key : str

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.user.set_user_contact_configuration_value_by_key(
                key="key",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_user_contact_configuration_value_by_key(
            key=key, request_options=request_options
        )
        return _response.data

    async def delete_user_contact_configuration_entry_by_key(
        self, *, key: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        <b>Roles Required:</b> api-access,user<br>

        Parameters
        ----------
        key : str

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.user.delete_user_contact_configuration_entry_by_key(
                key="key",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_user_contact_configuration_entry_by_key(
            key=key, request_options=request_options
        )
        return _response.data

    async def get_global_configuration_value_by_key(
        self, *, key: str, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        <b>Roles Required:</b> api-access,user<br>

        Parameters
        ----------
        key : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.user.get_global_configuration_value_by_key(
                key="key",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_global_configuration_value_by_key(
            key=key, request_options=request_options
        )
        return _response.data

    async def set_global_configuration_value_by_key(
        self, *, key: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        <b>Roles Required:</b> api-access,user<br>

        Parameters
        ----------
        key : str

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.user.set_global_configuration_value_by_key(
                key="key",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_global_configuration_value_by_key(
            key=key, request_options=request_options
        )
        return _response.data

    async def delete_global_configuration_value_by_key(
        self, *, key: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        <b>Roles Required:</b> api-access,user<br>

        Parameters
        ----------
        key : str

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.user.delete_global_configuration_value_by_key(
                key="key",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_global_configuration_value_by_key(
            key=key, request_options=request_options
        )
        return _response.data

    async def find_global_configuration_direct_subnode_keys_for_given_key(
        self, *, key: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[str]:
        """
        <b>Roles Required:</b> api-access,user<br>

        Parameters
        ----------
        key : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.user.find_global_configuration_direct_subnode_keys_for_given_key(
                key="key",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.find_global_configuration_direct_subnode_keys_for_given_key(
            key=key, request_options=request_options
        )
        return _response.data

    async def get_executive_doctors_working_for(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[str]:
        """
        <b>Roles Required:</b> api-access,user<br>Retrieves the contact ids of the executive doctors the current user is working for

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.user.get_executive_doctors_working_for()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_executive_doctors_working_for(request_options=request_options)
        return _response.data

    async def get_user_info(
        self,
        *,
        resolve_via_keycloak: typing.Optional[bool] = None,
        target_user_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> User:
        """
        <b>Roles Required:</b> api-access<br>Get User information

        Parameters
        ----------
        resolve_via_keycloak : typing.Optional[bool]
            If true resolve info via keycloak, by default resolves via token

        target_user_id : typing.Optional[str]
            Target user (only ict-administrator) (implies resolveViaKeycloak)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        User
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.user.get_user_info()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_user_info(
            resolve_via_keycloak=resolve_via_keycloak, target_user_id=target_user_id, request_options=request_options
        )
        return _response.data



import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.account_detail import AccountDetail
from ..types.account_list import AccountList
from ..types.basic_result import BasicResult
from ..types.email_info import EmailInfo
from .raw_client import AsyncRawAccountManagementClient, RawAccountManagementClient


OMIT = typing.cast(typing.Any, ...)


class AccountManagementClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAccountManagementClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAccountManagementClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAccountManagementClient
        """
        return self._raw_client

    def admin_account_get(
        self, *, q: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AccountList:
        """
        Lists all available (internal and external) accounts. An
        optional query parameter can be used to narrow the list down
        by username. It is a simple substring search in the username
        property.

        Parameters
        ----------
        q : typing.Optional[str]
            A query string

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AccountList
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )
        client.account_management.admin_account_get()
        """
        _response = self._raw_client.admin_account_get(q=q, request_options=request_options)
        return _response.data

    def admin_account_post(
        self,
        *,
        login: str,
        state: str,
        admin: bool,
        password: str,
        email: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BasicResult:
        """
        Creates a new account. The account is marked as internal and
        the provided password is used when authenticating. Sharry
        supports external authentication, these accounts however,
        cannot be directly created. They are created on demand.

        The username and password properties are mandatory. The others
        are optional or have a sensible default.

        Parameters
        ----------
        login : str

        state : str

        admin : bool

        password : str

        email : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BasicResult
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )
        client.account_management.admin_account_post(
            login="login",
            state="state",
            admin=True,
            password="password",
        )
        """
        _response = self._raw_client.admin_account_post(
            login=login, state=state, admin=admin, password=password, email=email, request_options=request_options
        )
        return _response.data

    def admin_ccount_id_get(
        self, account_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AccountDetail:
        """
        Returns details about the account with the given id. Note that
        the id is *not* the username, but the account-id.

        Parameters
        ----------
        account_id : str
            A account identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AccountDetail
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )
        client.account_management.admin_ccount_id_get(
            account_id="accountId",
        )
        """
        _response = self._raw_client.admin_ccount_id_get(account_id, request_options=request_options)
        return _response.data

    def admin_account_id_post(
        self,
        account_id: str,
        *,
        state: str,
        admin: bool,
        email: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BasicResult:
        """
        Modifies an existing account. It is only possible to modify
        `state`, `email` and the `admin` property.

        If the `email` property is not supplied, an existing email is
        removed from the account.

        The password can be changed for an account. If it is `null` or
        empty, it is left unchanged. Also, if the account is not
        internal, a given password is ignored.

        Parameters
        ----------
        account_id : str
            A account identifier

        state : str

        admin : bool

        email : typing.Optional[str]

        password : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BasicResult
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )
        client.account_management.admin_account_id_post(
            account_id="accountId",
            state="state",
            admin=True,
        )
        """
        _response = self._raw_client.admin_account_id_post(
            account_id, state=state, admin=admin, email=email, password=password, request_options=request_options
        )
        return _response.data

    def admin_account_id_delete(
        self, account_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BasicResult:
        """
        Deletes the account and all its related data.

        Parameters
        ----------
        account_id : str
            A account identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BasicResult
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )
        client.account_management.admin_account_id_delete(
            account_id="accountId",
        )
        """
        _response = self._raw_client.admin_account_id_delete(account_id, request_options=request_options)
        return _response.data

    def sec_settings_email_get(self, *, request_options: typing.Optional[RequestOptions] = None) -> EmailInfo:
        """
        Allows the current user to get their e-mail address.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EmailInfo
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )
        client.account_management.sec_settings_email_get()
        """
        _response = self._raw_client.sec_settings_email_get(request_options=request_options)
        return _response.data

    def sec_settings_email_post(
        self, *, email: str, request_options: typing.Optional[RequestOptions] = None
    ) -> BasicResult:
        """
        Allows the current user to change their e-mail address.

        Parameters
        ----------
        email : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BasicResult
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )
        client.account_management.sec_settings_email_post(
            email="email",
        )
        """
        _response = self._raw_client.sec_settings_email_post(email=email, request_options=request_options)
        return _response.data

    def sec_settings_email_delete(self, *, request_options: typing.Optional[RequestOptions] = None) -> BasicResult:
        """
        Allows the current user to remove their e-mail address.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BasicResult
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )
        client.account_management.sec_settings_email_delete()
        """
        _response = self._raw_client.sec_settings_email_delete(request_options=request_options)
        return _response.data

    def sec_settings_password_get(self, *, request_options: typing.Optional[RequestOptions] = None) -> BasicResult:
        """
        Returns wether the current account is available for a password
        change. If this returns `false`, the POST request to this url
        will always fail.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BasicResult
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )
        client.account_management.sec_settings_password_get()
        """
        _response = self._raw_client.sec_settings_password_get(request_options=request_options)
        return _response.data

    def sec_settings_password_post(
        self, *, old_password: str, new_password: str, request_options: typing.Optional[RequestOptions] = None
    ) -> BasicResult:
        """
        Allows users to change their password. This is only valid for
        internal accounts.

        Parameters
        ----------
        old_password : str

        new_password : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BasicResult
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )
        client.account_management.sec_settings_password_post(
            old_password="oldPassword",
            new_password="newPassword",
        )
        """
        _response = self._raw_client.sec_settings_password_post(
            old_password=old_password, new_password=new_password, request_options=request_options
        )
        return _response.data


class AsyncAccountManagementClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAccountManagementClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAccountManagementClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAccountManagementClient
        """
        return self._raw_client

    async def admin_account_get(
        self, *, q: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AccountList:
        """
        Lists all available (internal and external) accounts. An
        optional query parameter can be used to narrow the list down
        by username. It is a simple substring search in the username
        property.

        Parameters
        ----------
        q : typing.Optional[str]
            A query string

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AccountList
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.account_management.admin_account_get()


        asyncio.run(main())
        """
        _response = await self._raw_client.admin_account_get(q=q, request_options=request_options)
        return _response.data

    async def admin_account_post(
        self,
        *,
        login: str,
        state: str,
        admin: bool,
        password: str,
        email: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BasicResult:
        """
        Creates a new account. The account is marked as internal and
        the provided password is used when authenticating. Sharry
        supports external authentication, these accounts however,
        cannot be directly created. They are created on demand.

        The username and password properties are mandatory. The others
        are optional or have a sensible default.

        Parameters
        ----------
        login : str

        state : str

        admin : bool

        password : str

        email : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BasicResult
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.account_management.admin_account_post(
                login="login",
                state="state",
                admin=True,
                password="password",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.admin_account_post(
            login=login, state=state, admin=admin, password=password, email=email, request_options=request_options
        )
        return _response.data

    async def admin_ccount_id_get(
        self, account_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AccountDetail:
        """
        Returns details about the account with the given id. Note that
        the id is *not* the username, but the account-id.

        Parameters
        ----------
        account_id : str
            A account identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AccountDetail
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.account_management.admin_ccount_id_get(
                account_id="accountId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.admin_ccount_id_get(account_id, request_options=request_options)
        return _response.data

    async def admin_account_id_post(
        self,
        account_id: str,
        *,
        state: str,
        admin: bool,
        email: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BasicResult:
        """
        Modifies an existing account. It is only possible to modify
        `state`, `email` and the `admin` property.

        If the `email` property is not supplied, an existing email is
        removed from the account.

        The password can be changed for an account. If it is `null` or
        empty, it is left unchanged. Also, if the account is not
        internal, a given password is ignored.

        Parameters
        ----------
        account_id : str
            A account identifier

        state : str

        admin : bool

        email : typing.Optional[str]

        password : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BasicResult
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.account_management.admin_account_id_post(
                account_id="accountId",
                state="state",
                admin=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.admin_account_id_post(
            account_id, state=state, admin=admin, email=email, password=password, request_options=request_options
        )
        return _response.data

    async def admin_account_id_delete(
        self, account_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BasicResult:
        """
        Deletes the account and all its related data.

        Parameters
        ----------
        account_id : str
            A account identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BasicResult
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.account_management.admin_account_id_delete(
                account_id="accountId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.admin_account_id_delete(account_id, request_options=request_options)
        return _response.data

    async def sec_settings_email_get(self, *, request_options: typing.Optional[RequestOptions] = None) -> EmailInfo:
        """
        Allows the current user to get their e-mail address.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EmailInfo
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.account_management.sec_settings_email_get()


        asyncio.run(main())
        """
        _response = await self._raw_client.sec_settings_email_get(request_options=request_options)
        return _response.data

    async def sec_settings_email_post(
        self, *, email: str, request_options: typing.Optional[RequestOptions] = None
    ) -> BasicResult:
        """
        Allows the current user to change their e-mail address.

        Parameters
        ----------
        email : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BasicResult
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.account_management.sec_settings_email_post(
                email="email",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sec_settings_email_post(email=email, request_options=request_options)
        return _response.data

    async def sec_settings_email_delete(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BasicResult:
        """
        Allows the current user to remove their e-mail address.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BasicResult
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.account_management.sec_settings_email_delete()


        asyncio.run(main())
        """
        _response = await self._raw_client.sec_settings_email_delete(request_options=request_options)
        return _response.data

    async def sec_settings_password_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BasicResult:
        """
        Returns wether the current account is available for a password
        change. If this returns `false`, the POST request to this url
        will always fail.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BasicResult
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.account_management.sec_settings_password_get()


        asyncio.run(main())
        """
        _response = await self._raw_client.sec_settings_password_get(request_options=request_options)
        return _response.data

    async def sec_settings_password_post(
        self, *, old_password: str, new_password: str, request_options: typing.Optional[RequestOptions] = None
    ) -> BasicResult:
        """
        Allows users to change their password. This is only valid for
        internal accounts.

        Parameters
        ----------
        old_password : str

        new_password : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BasicResult
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.account_management.sec_settings_password_post(
                old_password="oldPassword",
                new_password="newPassword",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sec_settings_password_post(
            old_password=old_password, new_password=new_password, request_options=request_options
        )
        return _response.data

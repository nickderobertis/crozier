

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.action_response import ActionResponse
from ..types.generic_object import GenericObject
from .raw_client import AsyncRawUsersClient, RawUsersClient


OMIT = typing.cast(typing.Any, ...)


class UsersClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawUsersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawUsersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawUsersClient
        """
        return self._raw_client

    def get_user(self, username: str, *, request_options: typing.Optional[RequestOptions] = None) -> GenericObject:
        """
        Parameters
        ----------
        username : str
            Eva username.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GenericObject
            Successful response; exact shape varies by endpoint and app version.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.users.get_user(
            username="username",
        )
        """
        _response = self._raw_client.get_user(username, request_options=request_options)
        return _response.data

    def update_user(
        self, username: str, *, request: GenericObject, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Parameters
        ----------
        username : str
            Eva username.

        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.users.update_user(
            username="username",
            request={"key": "value"},
        )
        """
        _response = self._raw_client.update_user(username, request=request, request_options=request_options)
        return _response.data

    def authenticate_user(
        self,
        *,
        username: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GenericObject:
        """
        The exact response and token/session behavior is app-version dependent.

        Parameters
        ----------
        username : typing.Optional[str]

        password : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GenericObject
            Successful response; exact shape varies by endpoint and app version.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.users.authenticate_user()
        """
        _response = self._raw_client.authenticate_user(
            username=username, password=password, request_options=request_options
        )
        return _response.data

    def create_user(
        self, *, request: GenericObject, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Parameters
        ----------
        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.users.create_user(
            request={"key": "value"},
        )
        """
        _response = self._raw_client.create_user(request=request, request_options=request_options)
        return _response.data

    def resend_user_verification_email(
        self, email: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Parameters
        ----------
        email : str
            URL-encoded email address.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.users.resend_user_verification_email(
            email="email",
        )
        """
        _response = self._raw_client.resend_user_verification_email(email, request_options=request_options)
        return _response.data

    def send_password_reset_mail(
        self, username: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Parameters
        ----------
        username : str
            Eva username.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.users.send_password_reset_mail(
            username="username",
        )
        """
        _response = self._raw_client.send_password_reset_mail(username, request_options=request_options)
        return _response.data

    def update_password(
        self, username: str, *, request: GenericObject, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Parameters
        ----------
        username : str
            Eva username.

        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.users.update_password(
            username="username",
            request={"key": "value"},
        )
        """
        _response = self._raw_client.update_password(username, request=request, request_options=request_options)
        return _response.data

    def remove_home_user(
        self, home_id: str, email: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Destructive operation; listed from the app client, not exercised by this integration.

        Parameters
        ----------
        home_id : str
            Eva home identifier.

        email : str
            URL-encoded email address.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.users.remove_home_user(
            home_id="homeId",
            email="email",
        )
        """
        _response = self._raw_client.remove_home_user(home_id, email, request_options=request_options)
        return _response.data

    def update_home_user(
        self,
        home_id: str,
        email: str,
        *,
        request: GenericObject,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ActionResponse:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        email : str
            URL-encoded email address.

        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.users.update_home_user(
            home_id="homeId",
            email="email",
            request={"key": "value"},
        )
        """
        _response = self._raw_client.update_home_user(home_id, email, request=request, request_options=request_options)
        return _response.data

    def add_home_user(
        self, home_id: str, *, request: GenericObject, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.users.add_home_user(
            home_id="homeId",
            request={"key": "value"},
        )
        """
        _response = self._raw_client.add_home_user(home_id, request=request, request_options=request_options)
        return _response.data

    def update_home_user_pin(
        self,
        home_id: str,
        email: str,
        *,
        request: GenericObject,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ActionResponse:
        """
        The current app annotation was observed without a leading slash; normalized here as an OpenAPI path.

        Parameters
        ----------
        home_id : str
            Eva home identifier.

        email : str
            URL-encoded email address.

        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.users.update_home_user_pin(
            home_id="homeId",
            email="email",
            request={"key": "value"},
        )
        """
        _response = self._raw_client.update_home_user_pin(
            home_id, email, request=request, request_options=request_options
        )
        return _response.data

    def transfer_home(
        self, home_id: str, *, request: GenericObject, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Destructive/account-impacting operation; listed from the app client, not exercised by this integration.

        Parameters
        ----------
        home_id : str
            Eva home identifier.

        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.users.transfer_home(
            home_id="homeId",
            request={"key": "value"},
        )
        """
        _response = self._raw_client.transfer_home(home_id, request=request, request_options=request_options)
        return _response.data

    def delete_current_user(self, *, request_options: typing.Optional[RequestOptions] = None) -> ActionResponse:
        """
        Destructive account operation; listed from the app client, not exercised by this integration.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.users.delete_current_user()
        """
        _response = self._raw_client.delete_current_user(request_options=request_options)
        return _response.data


class AsyncUsersClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawUsersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawUsersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawUsersClient
        """
        return self._raw_client

    async def get_user(
        self, username: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GenericObject:
        """
        Parameters
        ----------
        username : str
            Eva username.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GenericObject
            Successful response; exact shape varies by endpoint and app version.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.users.get_user(
                username="username",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_user(username, request_options=request_options)
        return _response.data

    async def update_user(
        self, username: str, *, request: GenericObject, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Parameters
        ----------
        username : str
            Eva username.

        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.users.update_user(
                username="username",
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_user(username, request=request, request_options=request_options)
        return _response.data

    async def authenticate_user(
        self,
        *,
        username: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GenericObject:
        """
        The exact response and token/session behavior is app-version dependent.

        Parameters
        ----------
        username : typing.Optional[str]

        password : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GenericObject
            Successful response; exact shape varies by endpoint and app version.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.users.authenticate_user()


        asyncio.run(main())
        """
        _response = await self._raw_client.authenticate_user(
            username=username, password=password, request_options=request_options
        )
        return _response.data

    async def create_user(
        self, *, request: GenericObject, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Parameters
        ----------
        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.users.create_user(
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_user(request=request, request_options=request_options)
        return _response.data

    async def resend_user_verification_email(
        self, email: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Parameters
        ----------
        email : str
            URL-encoded email address.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.users.resend_user_verification_email(
                email="email",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.resend_user_verification_email(email, request_options=request_options)
        return _response.data

    async def send_password_reset_mail(
        self, username: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Parameters
        ----------
        username : str
            Eva username.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.users.send_password_reset_mail(
                username="username",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.send_password_reset_mail(username, request_options=request_options)
        return _response.data

    async def update_password(
        self, username: str, *, request: GenericObject, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Parameters
        ----------
        username : str
            Eva username.

        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.users.update_password(
                username="username",
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_password(username, request=request, request_options=request_options)
        return _response.data

    async def remove_home_user(
        self, home_id: str, email: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Destructive operation; listed from the app client, not exercised by this integration.

        Parameters
        ----------
        home_id : str
            Eva home identifier.

        email : str
            URL-encoded email address.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.users.remove_home_user(
                home_id="homeId",
                email="email",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_home_user(home_id, email, request_options=request_options)
        return _response.data

    async def update_home_user(
        self,
        home_id: str,
        email: str,
        *,
        request: GenericObject,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ActionResponse:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        email : str
            URL-encoded email address.

        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.users.update_home_user(
                home_id="homeId",
                email="email",
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_home_user(
            home_id, email, request=request, request_options=request_options
        )
        return _response.data

    async def add_home_user(
        self, home_id: str, *, request: GenericObject, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.users.add_home_user(
                home_id="homeId",
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_home_user(home_id, request=request, request_options=request_options)
        return _response.data

    async def update_home_user_pin(
        self,
        home_id: str,
        email: str,
        *,
        request: GenericObject,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ActionResponse:
        """
        The current app annotation was observed without a leading slash; normalized here as an OpenAPI path.

        Parameters
        ----------
        home_id : str
            Eva home identifier.

        email : str
            URL-encoded email address.

        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.users.update_home_user_pin(
                home_id="homeId",
                email="email",
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_home_user_pin(
            home_id, email, request=request, request_options=request_options
        )
        return _response.data

    async def transfer_home(
        self, home_id: str, *, request: GenericObject, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Destructive/account-impacting operation; listed from the app client, not exercised by this integration.

        Parameters
        ----------
        home_id : str
            Eva home identifier.

        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.users.transfer_home(
                home_id="homeId",
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.transfer_home(home_id, request=request, request_options=request_options)
        return _response.data

    async def delete_current_user(self, *, request_options: typing.Optional[RequestOptions] = None) -> ActionResponse:
        """
        Destructive account operation; listed from the app client, not exercised by this integration.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.users.delete_current_user()


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_current_user(request_options=request_options)
        return _response.data

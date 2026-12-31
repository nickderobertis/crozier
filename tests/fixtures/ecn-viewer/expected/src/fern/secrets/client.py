

import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.secret_list_response import SecretListResponse
from ..types.secret_response import SecretResponse
from .raw_client import AsyncRawSecretsClient, RawSecretsClient
from .types.secret_create_type import SecretCreateType


OMIT = typing.cast(typing.Any, ...)


class SecretsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSecretsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSecretsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSecretsClient
        """
        return self._raw_client

    def list_secrets(self, *, request_options: typing.Optional[RequestOptions] = None) -> SecretListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SecretListResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.secrets.list_secrets()
        """
        _response = self._raw_client.list_secrets(request_options=request_options)
        return _response.data

    def create_secret(
        self,
        *,
        name: str,
        type: SecretCreateType,
        data: typing.Dict[str, typing.Any],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SecretResponse:
        """
        Parameters
        ----------
        name : str

        type : SecretCreateType

        data : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SecretResponse
            Created

        Examples
        --------
        from fern.secrets import SecretCreateType

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.secrets.create_secret(
            name="name",
            type=SecretCreateType.OPAQUE,
            data={"key": "value"},
        )
        """
        _response = self._raw_client.create_secret(name=name, type=type, data=data, request_options=request_options)
        return _response.data

    def get_secret(self, name: str, *, request_options: typing.Optional[RequestOptions] = None) -> SecretResponse:
        """
        Parameters
        ----------
        name : str
            Secret name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SecretResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.secrets.get_secret(
            name="name",
        )
        """
        _response = self._raw_client.get_secret(name, request_options=request_options)
        return _response.data

    def delete_secret(self, name: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        name : str
            Secret name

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
        client.secrets.delete_secret(
            name="name",
        )
        """
        _response = self._raw_client.delete_secret(name, request_options=request_options)
        return _response.data

    def update_secret(
        self, name: str, *, data: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> SecretResponse:
        """
        Parameters
        ----------
        name : str
            Secret name

        data : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SecretResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.secrets.update_secret(
            name="name",
            data={"key": "value"},
        )
        """
        _response = self._raw_client.update_secret(name, data=data, request_options=request_options)
        return _response.data

    def create_secret_from_yaml(
        self, *, secret: typing.Optional[core.File] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> SecretResponse:
        """
        Parameters
        ----------
        secret : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SecretResponse
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.secrets.create_secret_from_yaml()
        """
        _response = self._raw_client.create_secret_from_yaml(secret=secret, request_options=request_options)
        return _response.data

    def update_secret_from_yaml(
        self,
        name: str,
        *,
        secret: typing.Optional[core.File] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SecretResponse:
        """
        Parameters
        ----------
        name : str
            Secret name

        secret : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SecretResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.secrets.update_secret_from_yaml(
            name="name",
        )
        """
        _response = self._raw_client.update_secret_from_yaml(name, secret=secret, request_options=request_options)
        return _response.data


class AsyncSecretsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSecretsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSecretsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSecretsClient
        """
        return self._raw_client

    async def list_secrets(self, *, request_options: typing.Optional[RequestOptions] = None) -> SecretListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SecretListResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.secrets.list_secrets()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_secrets(request_options=request_options)
        return _response.data

    async def create_secret(
        self,
        *,
        name: str,
        type: SecretCreateType,
        data: typing.Dict[str, typing.Any],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SecretResponse:
        """
        Parameters
        ----------
        name : str

        type : SecretCreateType

        data : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SecretResponse
            Created

        Examples
        --------
        import asyncio

        from fern.secrets import SecretCreateType

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.secrets.create_secret(
                name="name",
                type=SecretCreateType.OPAQUE,
                data={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_secret(
            name=name, type=type, data=data, request_options=request_options
        )
        return _response.data

    async def get_secret(self, name: str, *, request_options: typing.Optional[RequestOptions] = None) -> SecretResponse:
        """
        Parameters
        ----------
        name : str
            Secret name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SecretResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.secrets.get_secret(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_secret(name, request_options=request_options)
        return _response.data

    async def delete_secret(self, name: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        name : str
            Secret name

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
            await client.secrets.delete_secret(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_secret(name, request_options=request_options)
        return _response.data

    async def update_secret(
        self, name: str, *, data: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> SecretResponse:
        """
        Parameters
        ----------
        name : str
            Secret name

        data : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SecretResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.secrets.update_secret(
                name="name",
                data={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_secret(name, data=data, request_options=request_options)
        return _response.data

    async def create_secret_from_yaml(
        self, *, secret: typing.Optional[core.File] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> SecretResponse:
        """
        Parameters
        ----------
        secret : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SecretResponse
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.secrets.create_secret_from_yaml()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_secret_from_yaml(secret=secret, request_options=request_options)
        return _response.data

    async def update_secret_from_yaml(
        self,
        name: str,
        *,
        secret: typing.Optional[core.File] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SecretResponse:
        """
        Parameters
        ----------
        name : str
            Secret name

        secret : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SecretResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.secrets.update_secret_from_yaml(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_secret_from_yaml(name, secret=secret, request_options=request_options)
        return _response.data

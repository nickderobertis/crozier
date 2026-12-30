

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.json_value import JsonValue
from ..types.worker_env_decryption_response import WorkerEnvDecryptionResponse
from ..types.worker_env_list_response import WorkerEnvListResponse
from ..types.worker_env_response import WorkerEnvResponse
from .raw_client import AsyncRawWorkerEnvClient, RawWorkerEnvClient


OMIT = typing.cast(typing.Any, ...)


class WorkerEnvClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawWorkerEnvClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawWorkerEnvClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawWorkerEnvClient
        """
        return self._raw_client

    def ankole_web_worker_env_controller_decrypt_for_agent(
        self, agent_uid: str, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WorkerEnvDecryptionResponse:
        """
        Parameters
        ----------
        agent_uid : str


        name : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkerEnvDecryptionResponse
            Decrypted value

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.worker_env.ankole_web_worker_env_controller_decrypt_for_agent(
            agent_uid="agent_uid",
            name="name",
        )
        """
        _response = self._raw_client.ankole_web_worker_env_controller_decrypt_for_agent(
            agent_uid, name, request_options=request_options
        )
        return _response.data

    def ankole_web_worker_env_controller_decrypt(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WorkerEnvDecryptionResponse:
        """
        Parameters
        ----------
        name : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkerEnvDecryptionResponse
            Decrypted value

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.worker_env.ankole_web_worker_env_controller_decrypt(
            name="name",
        )
        """
        _response = self._raw_client.ankole_web_worker_env_controller_decrypt(name, request_options=request_options)
        return _response.data

    def ankole_web_worker_env_controller_show(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WorkerEnvResponse:
        """
        Parameters
        ----------
        name : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkerEnvResponse
            Worker env entry

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.worker_env.ankole_web_worker_env_controller_show(
            name="name",
        )
        """
        _response = self._raw_client.ankole_web_worker_env_controller_show(name, request_options=request_options)
        return _response.data

    def ankole_web_worker_env_controller_update(
        self,
        name: str,
        *,
        description: typing.Optional[str] = OMIT,
        secret: typing.Optional[bool] = OMIT,
        value: typing.Optional[JsonValue] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WorkerEnvResponse:
        """
        Parameters
        ----------
        name : str


        description : typing.Optional[str]

        secret : typing.Optional[bool]

        value : typing.Optional[JsonValue]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkerEnvResponse
            Worker env entry

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.worker_env.ankole_web_worker_env_controller_update(
            name="name",
        )
        """
        _response = self._raw_client.ankole_web_worker_env_controller_update(
            name, description=description, secret=secret, value=value, request_options=request_options
        )
        return _response.data

    def ankole_web_worker_env_controller_delete(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WorkerEnvResponse:
        """
        Parameters
        ----------
        name : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkerEnvResponse
            Worker env entry

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.worker_env.ankole_web_worker_env_controller_delete(
            name="name",
        )
        """
        _response = self._raw_client.ankole_web_worker_env_controller_delete(name, request_options=request_options)
        return _response.data

    def ankole_web_worker_env_controller_index(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WorkerEnvListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkerEnvListResponse
            Worker env entries

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.worker_env.ankole_web_worker_env_controller_index()
        """
        _response = self._raw_client.ankole_web_worker_env_controller_index(request_options=request_options)
        return _response.data

    def ankole_web_worker_env_controller_index_for_agent(
        self, agent_uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WorkerEnvListResponse:
        """
        Parameters
        ----------
        agent_uid : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkerEnvListResponse
            Worker env entries

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.worker_env.ankole_web_worker_env_controller_index_for_agent(
            agent_uid="agent_uid",
        )
        """
        _response = self._raw_client.ankole_web_worker_env_controller_index_for_agent(
            agent_uid, request_options=request_options
        )
        return _response.data

    def ankole_web_worker_env_controller_update_for_agent(
        self,
        agent_uid: str,
        name: str,
        *,
        description: typing.Optional[str] = OMIT,
        secret: typing.Optional[bool] = OMIT,
        value: typing.Optional[JsonValue] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WorkerEnvResponse:
        """
        Parameters
        ----------
        agent_uid : str


        name : str


        description : typing.Optional[str]

        secret : typing.Optional[bool]

        value : typing.Optional[JsonValue]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkerEnvResponse
            Worker env entry

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.worker_env.ankole_web_worker_env_controller_update_for_agent(
            agent_uid="agent_uid",
            name="name",
        )
        """
        _response = self._raw_client.ankole_web_worker_env_controller_update_for_agent(
            agent_uid, name, description=description, secret=secret, value=value, request_options=request_options
        )
        return _response.data

    def ankole_web_worker_env_controller_delete_for_agent(
        self, agent_uid: str, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WorkerEnvResponse:
        """
        Parameters
        ----------
        agent_uid : str


        name : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkerEnvResponse
            Worker env entry

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.worker_env.ankole_web_worker_env_controller_delete_for_agent(
            agent_uid="agent_uid",
            name="name",
        )
        """
        _response = self._raw_client.ankole_web_worker_env_controller_delete_for_agent(
            agent_uid, name, request_options=request_options
        )
        return _response.data


class AsyncWorkerEnvClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawWorkerEnvClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawWorkerEnvClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawWorkerEnvClient
        """
        return self._raw_client

    async def ankole_web_worker_env_controller_decrypt_for_agent(
        self, agent_uid: str, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WorkerEnvDecryptionResponse:
        """
        Parameters
        ----------
        agent_uid : str


        name : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkerEnvDecryptionResponse
            Decrypted value

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.worker_env.ankole_web_worker_env_controller_decrypt_for_agent(
                agent_uid="agent_uid",
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_worker_env_controller_decrypt_for_agent(
            agent_uid, name, request_options=request_options
        )
        return _response.data

    async def ankole_web_worker_env_controller_decrypt(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WorkerEnvDecryptionResponse:
        """
        Parameters
        ----------
        name : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkerEnvDecryptionResponse
            Decrypted value

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.worker_env.ankole_web_worker_env_controller_decrypt(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_worker_env_controller_decrypt(
            name, request_options=request_options
        )
        return _response.data

    async def ankole_web_worker_env_controller_show(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WorkerEnvResponse:
        """
        Parameters
        ----------
        name : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkerEnvResponse
            Worker env entry

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.worker_env.ankole_web_worker_env_controller_show(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_worker_env_controller_show(name, request_options=request_options)
        return _response.data

    async def ankole_web_worker_env_controller_update(
        self,
        name: str,
        *,
        description: typing.Optional[str] = OMIT,
        secret: typing.Optional[bool] = OMIT,
        value: typing.Optional[JsonValue] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WorkerEnvResponse:
        """
        Parameters
        ----------
        name : str


        description : typing.Optional[str]

        secret : typing.Optional[bool]

        value : typing.Optional[JsonValue]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkerEnvResponse
            Worker env entry

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.worker_env.ankole_web_worker_env_controller_update(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_worker_env_controller_update(
            name, description=description, secret=secret, value=value, request_options=request_options
        )
        return _response.data

    async def ankole_web_worker_env_controller_delete(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WorkerEnvResponse:
        """
        Parameters
        ----------
        name : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkerEnvResponse
            Worker env entry

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.worker_env.ankole_web_worker_env_controller_delete(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_worker_env_controller_delete(
            name, request_options=request_options
        )
        return _response.data

    async def ankole_web_worker_env_controller_index(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WorkerEnvListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkerEnvListResponse
            Worker env entries

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.worker_env.ankole_web_worker_env_controller_index()


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_worker_env_controller_index(request_options=request_options)
        return _response.data

    async def ankole_web_worker_env_controller_index_for_agent(
        self, agent_uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WorkerEnvListResponse:
        """
        Parameters
        ----------
        agent_uid : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkerEnvListResponse
            Worker env entries

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.worker_env.ankole_web_worker_env_controller_index_for_agent(
                agent_uid="agent_uid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_worker_env_controller_index_for_agent(
            agent_uid, request_options=request_options
        )
        return _response.data

    async def ankole_web_worker_env_controller_update_for_agent(
        self,
        agent_uid: str,
        name: str,
        *,
        description: typing.Optional[str] = OMIT,
        secret: typing.Optional[bool] = OMIT,
        value: typing.Optional[JsonValue] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WorkerEnvResponse:
        """
        Parameters
        ----------
        agent_uid : str


        name : str


        description : typing.Optional[str]

        secret : typing.Optional[bool]

        value : typing.Optional[JsonValue]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkerEnvResponse
            Worker env entry

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.worker_env.ankole_web_worker_env_controller_update_for_agent(
                agent_uid="agent_uid",
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_worker_env_controller_update_for_agent(
            agent_uid, name, description=description, secret=secret, value=value, request_options=request_options
        )
        return _response.data

    async def ankole_web_worker_env_controller_delete_for_agent(
        self, agent_uid: str, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WorkerEnvResponse:
        """
        Parameters
        ----------
        agent_uid : str


        name : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkerEnvResponse
            Worker env entry

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.worker_env.ankole_web_worker_env_controller_delete_for_agent(
                agent_uid="agent_uid",
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_worker_env_controller_delete_for_agent(
            agent_uid, name, request_options=request_options
        )
        return _response.data

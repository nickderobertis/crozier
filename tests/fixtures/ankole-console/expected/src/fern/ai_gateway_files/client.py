

import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawAiGatewayFilesClient, RawAiGatewayFilesClient
from .types.ankole_web_ai_gateway_files_controller_create_request_expires_after import (
    AnkoleWebAiGatewayFilesControllerCreateRequestExpiresAfter,
)
from .types.ankole_web_ai_gateway_files_controller_create_request_purpose import (
    AnkoleWebAiGatewayFilesControllerCreateRequestPurpose,
)
from .types.ankole_web_ai_gateway_files_controller_create_response import (
    AnkoleWebAiGatewayFilesControllerCreateResponse,
)
from .types.ankole_web_ai_gateway_files_controller_delete_response import (
    AnkoleWebAiGatewayFilesControllerDeleteResponse,
)
from .types.ankole_web_ai_gateway_files_controller_index_request_order import (
    AnkoleWebAiGatewayFilesControllerIndexRequestOrder,
)
from .types.ankole_web_ai_gateway_files_controller_index_request_purpose import (
    AnkoleWebAiGatewayFilesControllerIndexRequestPurpose,
)
from .types.ankole_web_ai_gateway_files_controller_index_response import AnkoleWebAiGatewayFilesControllerIndexResponse
from .types.ankole_web_ai_gateway_files_controller_show_response import AnkoleWebAiGatewayFilesControllerShowResponse


OMIT = typing.cast(typing.Any, ...)


class AiGatewayFilesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAiGatewayFilesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAiGatewayFilesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAiGatewayFilesClient
        """
        return self._raw_client

    def ankole_web_ai_gateway_files_controller_content(
        self, file_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[bytes]:
        """
        Parameters
        ----------
        file_id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]
            File bytes

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.ai_gateway_files.ankole_web_ai_gateway_files_controller_content(
            file_id="file_id",
        )
        """
        with self._raw_client.ankole_web_ai_gateway_files_controller_content(
            file_id, request_options=request_options
        ) as r:
            yield from r.data

    def ankole_web_ai_gateway_files_controller_show(
        self, file_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AnkoleWebAiGatewayFilesControllerShowResponse:
        """
        Parameters
        ----------
        file_id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AnkoleWebAiGatewayFilesControllerShowResponse
            File object

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.ai_gateway_files.ankole_web_ai_gateway_files_controller_show(
            file_id="file_id",
        )
        """
        _response = self._raw_client.ankole_web_ai_gateway_files_controller_show(
            file_id, request_options=request_options
        )
        return _response.data

    def ankole_web_ai_gateway_files_controller_delete(
        self, file_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AnkoleWebAiGatewayFilesControllerDeleteResponse:
        """
        Parameters
        ----------
        file_id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AnkoleWebAiGatewayFilesControllerDeleteResponse
            Deleted file

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.ai_gateway_files.ankole_web_ai_gateway_files_controller_delete(
            file_id="file_id",
        )
        """
        _response = self._raw_client.ankole_web_ai_gateway_files_controller_delete(
            file_id, request_options=request_options
        )
        return _response.data

    def ankole_web_ai_gateway_files_controller_index(
        self,
        *,
        after: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        order: typing.Optional[AnkoleWebAiGatewayFilesControllerIndexRequestOrder] = None,
        purpose: typing.Optional[AnkoleWebAiGatewayFilesControllerIndexRequestPurpose] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AnkoleWebAiGatewayFilesControllerIndexResponse:
        """
        Parameters
        ----------
        after : typing.Optional[str]


        limit : typing.Optional[int]


        order : typing.Optional[AnkoleWebAiGatewayFilesControllerIndexRequestOrder]


        purpose : typing.Optional[AnkoleWebAiGatewayFilesControllerIndexRequestPurpose]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AnkoleWebAiGatewayFilesControllerIndexResponse
            File list

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.ai_gateway_files.ankole_web_ai_gateway_files_controller_index()
        """
        _response = self._raw_client.ankole_web_ai_gateway_files_controller_index(
            after=after, limit=limit, order=order, purpose=purpose, request_options=request_options
        )
        return _response.data

    def ankole_web_ai_gateway_files_controller_create(
        self,
        *,
        file: core.File,
        purpose: AnkoleWebAiGatewayFilesControllerCreateRequestPurpose,
        expires_after: typing.Optional[AnkoleWebAiGatewayFilesControllerCreateRequestExpiresAfter] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AnkoleWebAiGatewayFilesControllerCreateResponse:
        """
        Parameters
        ----------
        file : core.File
            See core.File for more documentation

        purpose : AnkoleWebAiGatewayFilesControllerCreateRequestPurpose

        expires_after : typing.Optional[AnkoleWebAiGatewayFilesControllerCreateRequestExpiresAfter]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AnkoleWebAiGatewayFilesControllerCreateResponse
            File object

        Examples
        --------
        from fern.ai_gateway_files import (
            AnkoleWebAiGatewayFilesControllerCreateRequestPurpose,
        )

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.ai_gateway_files.ankole_web_ai_gateway_files_controller_create(
            purpose=AnkoleWebAiGatewayFilesControllerCreateRequestPurpose.VISION,
        )
        """
        _response = self._raw_client.ankole_web_ai_gateway_files_controller_create(
            file=file, purpose=purpose, expires_after=expires_after, request_options=request_options
        )
        return _response.data


class AsyncAiGatewayFilesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAiGatewayFilesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAiGatewayFilesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAiGatewayFilesClient
        """
        return self._raw_client

    async def ankole_web_ai_gateway_files_controller_content(
        self, file_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[bytes]:
        """
        Parameters
        ----------
        file_id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]
            File bytes

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.ai_gateway_files.ankole_web_ai_gateway_files_controller_content(
                file_id="file_id",
            )


        asyncio.run(main())
        """
        async with self._raw_client.ankole_web_ai_gateway_files_controller_content(
            file_id, request_options=request_options
        ) as r:
            async for _chunk in r.data:
                yield _chunk

    async def ankole_web_ai_gateway_files_controller_show(
        self, file_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AnkoleWebAiGatewayFilesControllerShowResponse:
        """
        Parameters
        ----------
        file_id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AnkoleWebAiGatewayFilesControllerShowResponse
            File object

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.ai_gateway_files.ankole_web_ai_gateway_files_controller_show(
                file_id="file_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_ai_gateway_files_controller_show(
            file_id, request_options=request_options
        )
        return _response.data

    async def ankole_web_ai_gateway_files_controller_delete(
        self, file_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AnkoleWebAiGatewayFilesControllerDeleteResponse:
        """
        Parameters
        ----------
        file_id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AnkoleWebAiGatewayFilesControllerDeleteResponse
            Deleted file

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.ai_gateway_files.ankole_web_ai_gateway_files_controller_delete(
                file_id="file_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_ai_gateway_files_controller_delete(
            file_id, request_options=request_options
        )
        return _response.data

    async def ankole_web_ai_gateway_files_controller_index(
        self,
        *,
        after: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        order: typing.Optional[AnkoleWebAiGatewayFilesControllerIndexRequestOrder] = None,
        purpose: typing.Optional[AnkoleWebAiGatewayFilesControllerIndexRequestPurpose] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AnkoleWebAiGatewayFilesControllerIndexResponse:
        """
        Parameters
        ----------
        after : typing.Optional[str]


        limit : typing.Optional[int]


        order : typing.Optional[AnkoleWebAiGatewayFilesControllerIndexRequestOrder]


        purpose : typing.Optional[AnkoleWebAiGatewayFilesControllerIndexRequestPurpose]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AnkoleWebAiGatewayFilesControllerIndexResponse
            File list

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.ai_gateway_files.ankole_web_ai_gateway_files_controller_index()


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_ai_gateway_files_controller_index(
            after=after, limit=limit, order=order, purpose=purpose, request_options=request_options
        )
        return _response.data

    async def ankole_web_ai_gateway_files_controller_create(
        self,
        *,
        file: core.File,
        purpose: AnkoleWebAiGatewayFilesControllerCreateRequestPurpose,
        expires_after: typing.Optional[AnkoleWebAiGatewayFilesControllerCreateRequestExpiresAfter] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AnkoleWebAiGatewayFilesControllerCreateResponse:
        """
        Parameters
        ----------
        file : core.File
            See core.File for more documentation

        purpose : AnkoleWebAiGatewayFilesControllerCreateRequestPurpose

        expires_after : typing.Optional[AnkoleWebAiGatewayFilesControllerCreateRequestExpiresAfter]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AnkoleWebAiGatewayFilesControllerCreateResponse
            File object

        Examples
        --------
        import asyncio

        from fern.ai_gateway_files import (
            AnkoleWebAiGatewayFilesControllerCreateRequestPurpose,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.ai_gateway_files.ankole_web_ai_gateway_files_controller_create(
                purpose=AnkoleWebAiGatewayFilesControllerCreateRequestPurpose.VISION,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_ai_gateway_files_controller_create(
            file=file, purpose=purpose, expires_after=expires_after, request_options=request_options
        )
        return _response.data

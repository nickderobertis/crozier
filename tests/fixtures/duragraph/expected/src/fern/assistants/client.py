

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.assistant_response import AssistantResponse
from ..types.assistant_schema_response import AssistantSchemaResponse
from ..types.assistant_version_response import AssistantVersionResponse
from ..types.count_response import CountResponse
from ..types.list_assistants_response import ListAssistantsResponse
from .raw_client import AsyncRawAssistantsClient, RawAssistantsClient


OMIT = typing.cast(typing.Any, ...)


class AssistantsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAssistantsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAssistantsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAssistantsClient
        """
        return self._raw_client

    def list_assistants(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListAssistantsResponse:
        """
        Parameters
        ----------
        limit : typing.Optional[int]

        offset : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListAssistantsResponse
            List of assistants

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.assistants.list_assistants()
        """
        _response = self._raw_client.list_assistants(limit=limit, offset=offset, request_options=request_options)
        return _response.data

    def create_assistant(
        self,
        *,
        name: str,
        graph_id: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        model: typing.Optional[str] = OMIT,
        instructions: typing.Optional[str] = OMIT,
        tools: typing.Optional[typing.Sequence[typing.Dict[str, typing.Any]]] = OMIT,
        metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        config: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        context: typing.Optional[typing.Sequence[typing.Dict[str, typing.Any]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AssistantResponse:
        """
        Parameters
        ----------
        name : str

        graph_id : typing.Optional[str]

        description : typing.Optional[str]

        model : typing.Optional[str]

        instructions : typing.Optional[str]

        tools : typing.Optional[typing.Sequence[typing.Dict[str, typing.Any]]]

        metadata : typing.Optional[typing.Dict[str, typing.Any]]

        config : typing.Optional[typing.Dict[str, typing.Any]]

        context : typing.Optional[typing.Sequence[typing.Dict[str, typing.Any]]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AssistantResponse
            Assistant created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.assistants.create_assistant(
            name="my-assistant",
            model="gpt-4",
            instructions="You are a helpful assistant.",
        )
        """
        _response = self._raw_client.create_assistant(
            name=name,
            graph_id=graph_id,
            description=description,
            model=model,
            instructions=instructions,
            tools=tools,
            metadata=metadata,
            config=config,
            context=context,
            request_options=request_options,
        )
        return _response.data

    def search_assistants(
        self,
        *,
        graph_id: typing.Optional[str] = OMIT,
        metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        limit: typing.Optional[int] = OMIT,
        offset: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListAssistantsResponse:
        """
        Parameters
        ----------
        graph_id : typing.Optional[str]

        metadata : typing.Optional[typing.Dict[str, typing.Any]]

        limit : typing.Optional[int]

        offset : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListAssistantsResponse
            Search results

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.assistants.search_assistants()
        """
        _response = self._raw_client.search_assistants(
            graph_id=graph_id, metadata=metadata, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    def count_assistants(
        self,
        *,
        graph_id: typing.Optional[str] = OMIT,
        metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CountResponse:
        """
        Parameters
        ----------
        graph_id : typing.Optional[str]

        metadata : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CountResponse
            Count result

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.assistants.count_assistants()
        """
        _response = self._raw_client.count_assistants(
            graph_id=graph_id, metadata=metadata, request_options=request_options
        )
        return _response.data

    def get_assistant(
        self, assistant_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AssistantResponse:
        """
        Parameters
        ----------
        assistant_id : str
            The assistant ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AssistantResponse
            Assistant found

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.assistants.get_assistant(
            assistant_id="assistant_id",
        )
        """
        _response = self._raw_client.get_assistant(assistant_id, request_options=request_options)
        return _response.data

    def delete_assistant(self, assistant_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        assistant_id : str
            The assistant ID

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
        client.assistants.delete_assistant(
            assistant_id="assistant_id",
        )
        """
        _response = self._raw_client.delete_assistant(assistant_id, request_options=request_options)
        return _response.data

    def update_assistant(
        self,
        assistant_id: str,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        model: typing.Optional[str] = OMIT,
        instructions: typing.Optional[str] = OMIT,
        tools: typing.Optional[typing.Sequence[typing.Dict[str, typing.Any]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AssistantResponse:
        """
        Parameters
        ----------
        assistant_id : str
            The assistant ID

        name : typing.Optional[str]

        description : typing.Optional[str]

        model : typing.Optional[str]

        instructions : typing.Optional[str]

        tools : typing.Optional[typing.Sequence[typing.Dict[str, typing.Any]]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AssistantResponse
            Assistant updated

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.assistants.update_assistant(
            assistant_id="assistant_id",
        )
        """
        _response = self._raw_client.update_assistant(
            assistant_id,
            name=name,
            description=description,
            model=model,
            instructions=instructions,
            tools=tools,
            request_options=request_options,
        )
        return _response.data

    def list_assistant_versions(
        self, assistant_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[AssistantVersionResponse]:
        """
        Parameters
        ----------
        assistant_id : str
            The assistant ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[AssistantVersionResponse]
            List of versions

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.assistants.list_assistant_versions(
            assistant_id="assistant_id",
        )
        """
        _response = self._raw_client.list_assistant_versions(assistant_id, request_options=request_options)
        return _response.data

    def create_assistant_version(
        self,
        assistant_id: str,
        *,
        graph_id: typing.Optional[str] = OMIT,
        config: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        context: typing.Optional[typing.Sequence[typing.Dict[str, typing.Any]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AssistantVersionResponse:
        """
        Parameters
        ----------
        assistant_id : str
            The assistant ID

        graph_id : typing.Optional[str]

        config : typing.Optional[typing.Dict[str, typing.Any]]

        context : typing.Optional[typing.Sequence[typing.Dict[str, typing.Any]]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AssistantVersionResponse
            Version created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.assistants.create_assistant_version(
            assistant_id="assistant_id",
        )
        """
        _response = self._raw_client.create_assistant_version(
            assistant_id, graph_id=graph_id, config=config, context=context, request_options=request_options
        )
        return _response.data

    def set_latest_version(
        self, assistant_id: str, *, version: int, request_options: typing.Optional[RequestOptions] = None
    ) -> AssistantResponse:
        """
        Parameters
        ----------
        assistant_id : str
            The assistant ID

        version : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AssistantResponse
            Latest version set

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.assistants.set_latest_version(
            assistant_id="assistant_id",
            version=1,
        )
        """
        _response = self._raw_client.set_latest_version(assistant_id, version=version, request_options=request_options)
        return _response.data

    def get_assistant_schemas(
        self, assistant_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AssistantSchemaResponse:
        """
        Parameters
        ----------
        assistant_id : str
            The assistant ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AssistantSchemaResponse
            Assistant schemas

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.assistants.get_assistant_schemas(
            assistant_id="assistant_id",
        )
        """
        _response = self._raw_client.get_assistant_schemas(assistant_id, request_options=request_options)
        return _response.data


class AsyncAssistantsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAssistantsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAssistantsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAssistantsClient
        """
        return self._raw_client

    async def list_assistants(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListAssistantsResponse:
        """
        Parameters
        ----------
        limit : typing.Optional[int]

        offset : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListAssistantsResponse
            List of assistants

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assistants.list_assistants()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_assistants(limit=limit, offset=offset, request_options=request_options)
        return _response.data

    async def create_assistant(
        self,
        *,
        name: str,
        graph_id: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        model: typing.Optional[str] = OMIT,
        instructions: typing.Optional[str] = OMIT,
        tools: typing.Optional[typing.Sequence[typing.Dict[str, typing.Any]]] = OMIT,
        metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        config: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        context: typing.Optional[typing.Sequence[typing.Dict[str, typing.Any]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AssistantResponse:
        """
        Parameters
        ----------
        name : str

        graph_id : typing.Optional[str]

        description : typing.Optional[str]

        model : typing.Optional[str]

        instructions : typing.Optional[str]

        tools : typing.Optional[typing.Sequence[typing.Dict[str, typing.Any]]]

        metadata : typing.Optional[typing.Dict[str, typing.Any]]

        config : typing.Optional[typing.Dict[str, typing.Any]]

        context : typing.Optional[typing.Sequence[typing.Dict[str, typing.Any]]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AssistantResponse
            Assistant created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assistants.create_assistant(
                name="my-assistant",
                model="gpt-4",
                instructions="You are a helpful assistant.",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_assistant(
            name=name,
            graph_id=graph_id,
            description=description,
            model=model,
            instructions=instructions,
            tools=tools,
            metadata=metadata,
            config=config,
            context=context,
            request_options=request_options,
        )
        return _response.data

    async def search_assistants(
        self,
        *,
        graph_id: typing.Optional[str] = OMIT,
        metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        limit: typing.Optional[int] = OMIT,
        offset: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListAssistantsResponse:
        """
        Parameters
        ----------
        graph_id : typing.Optional[str]

        metadata : typing.Optional[typing.Dict[str, typing.Any]]

        limit : typing.Optional[int]

        offset : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListAssistantsResponse
            Search results

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assistants.search_assistants()


        asyncio.run(main())
        """
        _response = await self._raw_client.search_assistants(
            graph_id=graph_id, metadata=metadata, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    async def count_assistants(
        self,
        *,
        graph_id: typing.Optional[str] = OMIT,
        metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CountResponse:
        """
        Parameters
        ----------
        graph_id : typing.Optional[str]

        metadata : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CountResponse
            Count result

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assistants.count_assistants()


        asyncio.run(main())
        """
        _response = await self._raw_client.count_assistants(
            graph_id=graph_id, metadata=metadata, request_options=request_options
        )
        return _response.data

    async def get_assistant(
        self, assistant_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AssistantResponse:
        """
        Parameters
        ----------
        assistant_id : str
            The assistant ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AssistantResponse
            Assistant found

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assistants.get_assistant(
                assistant_id="assistant_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_assistant(assistant_id, request_options=request_options)
        return _response.data

    async def delete_assistant(
        self, assistant_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        assistant_id : str
            The assistant ID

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
            await client.assistants.delete_assistant(
                assistant_id="assistant_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_assistant(assistant_id, request_options=request_options)
        return _response.data

    async def update_assistant(
        self,
        assistant_id: str,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        model: typing.Optional[str] = OMIT,
        instructions: typing.Optional[str] = OMIT,
        tools: typing.Optional[typing.Sequence[typing.Dict[str, typing.Any]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AssistantResponse:
        """
        Parameters
        ----------
        assistant_id : str
            The assistant ID

        name : typing.Optional[str]

        description : typing.Optional[str]

        model : typing.Optional[str]

        instructions : typing.Optional[str]

        tools : typing.Optional[typing.Sequence[typing.Dict[str, typing.Any]]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AssistantResponse
            Assistant updated

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assistants.update_assistant(
                assistant_id="assistant_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_assistant(
            assistant_id,
            name=name,
            description=description,
            model=model,
            instructions=instructions,
            tools=tools,
            request_options=request_options,
        )
        return _response.data

    async def list_assistant_versions(
        self, assistant_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[AssistantVersionResponse]:
        """
        Parameters
        ----------
        assistant_id : str
            The assistant ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[AssistantVersionResponse]
            List of versions

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assistants.list_assistant_versions(
                assistant_id="assistant_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_assistant_versions(assistant_id, request_options=request_options)
        return _response.data

    async def create_assistant_version(
        self,
        assistant_id: str,
        *,
        graph_id: typing.Optional[str] = OMIT,
        config: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        context: typing.Optional[typing.Sequence[typing.Dict[str, typing.Any]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AssistantVersionResponse:
        """
        Parameters
        ----------
        assistant_id : str
            The assistant ID

        graph_id : typing.Optional[str]

        config : typing.Optional[typing.Dict[str, typing.Any]]

        context : typing.Optional[typing.Sequence[typing.Dict[str, typing.Any]]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AssistantVersionResponse
            Version created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assistants.create_assistant_version(
                assistant_id="assistant_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_assistant_version(
            assistant_id, graph_id=graph_id, config=config, context=context, request_options=request_options
        )
        return _response.data

    async def set_latest_version(
        self, assistant_id: str, *, version: int, request_options: typing.Optional[RequestOptions] = None
    ) -> AssistantResponse:
        """
        Parameters
        ----------
        assistant_id : str
            The assistant ID

        version : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AssistantResponse
            Latest version set

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assistants.set_latest_version(
                assistant_id="assistant_id",
                version=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_latest_version(
            assistant_id, version=version, request_options=request_options
        )
        return _response.data

    async def get_assistant_schemas(
        self, assistant_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AssistantSchemaResponse:
        """
        Parameters
        ----------
        assistant_id : str
            The assistant ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AssistantSchemaResponse
            Assistant schemas

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assistants.get_assistant_schemas(
                assistant_id="assistant_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_assistant_schemas(assistant_id, request_options=request_options)
        return _response.data



import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.chunking import Chunking
from ..types.embedding_configuration import EmbeddingConfiguration
from ..types.embedding_issue_rows import EmbeddingIssueRows
from ..types.embedding_preview import EmbeddingPreview
from ..types.processing_mode import ProcessingMode
from .raw_client import AsyncRawEmbeddingsClient, RawEmbeddingsClient
from .types.embedding_action_request_action import EmbeddingActionRequestAction
from .types.runtime_embedding_action_response import RuntimeEmbeddingActionResponse


OMIT = typing.cast(typing.Any, ...)


class EmbeddingsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawEmbeddingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawEmbeddingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawEmbeddingsClient
        """
        return self._raw_client

    def runtime_embedding_list(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.embeddings.runtime_embedding_list()
        """
        _response = self._raw_client.runtime_embedding_list(request_options=request_options)
        return _response.data

    def runtime_embedding_create(
        self,
        *,
        dimensions: int,
        model_id: str,
        name: str,
        source_key_columns: typing.Sequence[str],
        source_schema: str,
        source_table: str,
        source_text_column: str,
        idempotency_key: typing.Optional[str] = None,
        chunking: typing.Optional[Chunking] = OMIT,
        confirm_original_model: typing.Optional[bool] = OMIT,
        existing_vector_column: typing.Optional[str] = OMIT,
        mode: typing.Optional[ProcessingMode] = OMIT,
        use_credits: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EmbeddingConfiguration:
        """
        Parameters
        ----------
        dimensions : int

        model_id : str

        name : str

        source_key_columns : typing.Sequence[str]

        source_schema : str

        source_table : str

        source_text_column : str

        idempotency_key : typing.Optional[str]

        chunking : typing.Optional[Chunking]

        confirm_original_model : typing.Optional[bool]

        existing_vector_column : typing.Optional[str]

        mode : typing.Optional[ProcessingMode]

        use_credits : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EmbeddingConfiguration
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.embeddings.runtime_embedding_create(
            dimensions=1,
            model_id="model_id",
            name="name",
            source_key_columns=["source_key_columns"],
            source_schema="source_schema",
            source_table="source_table",
            source_text_column="source_text_column",
        )
        """
        _response = self._raw_client.runtime_embedding_create(
            dimensions=dimensions,
            model_id=model_id,
            name=name,
            source_key_columns=source_key_columns,
            source_schema=source_schema,
            source_table=source_table,
            source_text_column=source_text_column,
            idempotency_key=idempotency_key,
            chunking=chunking,
            confirm_original_model=confirm_original_model,
            existing_vector_column=existing_vector_column,
            mode=mode,
            use_credits=use_credits,
            request_options=request_options,
        )
        return _response.data

    def runtime_embedding_get(
        self, configuration_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EmbeddingConfiguration:
        """
        Parameters
        ----------
        configuration_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EmbeddingConfiguration
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.embeddings.runtime_embedding_get(
            configuration_id="configuration_id",
        )
        """
        _response = self._raw_client.runtime_embedding_get(configuration_id, request_options=request_options)
        return _response.data

    def runtime_embedding_remove(
        self,
        configuration_id: str,
        *,
        delete_managed_output: bool,
        expected_version: int,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Parameters
        ----------
        configuration_id : str

        delete_managed_output : bool

        expected_version : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.embeddings.runtime_embedding_remove(
            configuration_id="configuration_id",
            delete_managed_output=True,
            expected_version=1,
        )
        """
        _response = self._raw_client.runtime_embedding_remove(
            configuration_id,
            delete_managed_output=delete_managed_output,
            expected_version=expected_version,
            request_options=request_options,
        )
        return _response.data

    def runtime_embedding_update(
        self,
        configuration_id: str,
        *,
        expected_version: int,
        mode: typing.Optional[ProcessingMode] = OMIT,
        name: typing.Optional[str] = OMIT,
        use_credits: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EmbeddingConfiguration:
        """
        Parameters
        ----------
        configuration_id : str

        expected_version : int

        mode : typing.Optional[ProcessingMode]

        name : typing.Optional[str]

        use_credits : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EmbeddingConfiguration
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.embeddings.runtime_embedding_update(
            configuration_id="configuration_id",
            expected_version=1,
        )
        """
        _response = self._raw_client.runtime_embedding_update(
            configuration_id,
            expected_version=expected_version,
            mode=mode,
            name=name,
            use_credits=use_credits,
            request_options=request_options,
        )
        return _response.data

    def runtime_embedding_action(
        self,
        configuration_id: str,
        *,
        action: EmbeddingActionRequestAction,
        expected_version: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RuntimeEmbeddingActionResponse:
        """
        Parameters
        ----------
        configuration_id : str

        action : EmbeddingActionRequestAction

        expected_version : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RuntimeEmbeddingActionResponse
            Successful Response

        Examples
        --------
        from fern.embeddings import EmbeddingActionRequestAction

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.embeddings.runtime_embedding_action(
            configuration_id="configuration_id",
            action=EmbeddingActionRequestAction.PAUSE,
        )
        """
        _response = self._raw_client.runtime_embedding_action(
            configuration_id, action=action, expected_version=expected_version, request_options=request_options
        )
        return _response.data

    def runtime_embedding_context_handoff(
        self, configuration_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Parameters
        ----------
        configuration_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.embeddings.runtime_embedding_context_handoff(
            configuration_id="configuration_id",
        )
        """
        _response = self._raw_client.runtime_embedding_context_handoff(
            configuration_id, request_options=request_options
        )
        return _response.data

    def runtime_embedding_issue_rows(
        self,
        configuration_id: str,
        *,
        after: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EmbeddingIssueRows:
        """
        Parameters
        ----------
        configuration_id : str

        after : typing.Optional[str]

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EmbeddingIssueRows
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.embeddings.runtime_embedding_issue_rows(
            configuration_id="configuration_id",
        )
        """
        _response = self._raw_client.runtime_embedding_issue_rows(
            configuration_id, after=after, limit=limit, request_options=request_options
        )
        return _response.data

    def runtime_embedding_models(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.embeddings.runtime_embedding_models()
        """
        _response = self._raw_client.runtime_embedding_models(request_options=request_options)
        return _response.data

    def runtime_embedding_preview(
        self,
        *,
        dimensions: int,
        model_id: str,
        name: str,
        source_key_columns: typing.Sequence[str],
        source_schema: str,
        source_table: str,
        source_text_column: str,
        chunking: typing.Optional[Chunking] = OMIT,
        confirm_original_model: typing.Optional[bool] = OMIT,
        existing_vector_column: typing.Optional[str] = OMIT,
        mode: typing.Optional[ProcessingMode] = OMIT,
        use_credits: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EmbeddingPreview:
        """
        Parameters
        ----------
        dimensions : int

        model_id : str

        name : str

        source_key_columns : typing.Sequence[str]

        source_schema : str

        source_table : str

        source_text_column : str

        chunking : typing.Optional[Chunking]

        confirm_original_model : typing.Optional[bool]

        existing_vector_column : typing.Optional[str]

        mode : typing.Optional[ProcessingMode]

        use_credits : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EmbeddingPreview
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.embeddings.runtime_embedding_preview(
            dimensions=1,
            model_id="model_id",
            name="name",
            source_key_columns=["source_key_columns"],
            source_schema="source_schema",
            source_table="source_table",
            source_text_column="source_text_column",
        )
        """
        _response = self._raw_client.runtime_embedding_preview(
            dimensions=dimensions,
            model_id=model_id,
            name=name,
            source_key_columns=source_key_columns,
            source_schema=source_schema,
            source_table=source_table,
            source_text_column=source_text_column,
            chunking=chunking,
            confirm_original_model=confirm_original_model,
            existing_vector_column=existing_vector_column,
            mode=mode,
            use_credits=use_credits,
            request_options=request_options,
        )
        return _response.data

    def runtime_embedding_search(
        self,
        *,
        collection: str,
        configuration_id: str,
        text: str,
        idempotency_key: typing.Optional[str] = None,
        filter: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        limit: typing.Optional[int] = OMIT,
        use_credits: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Parameters
        ----------
        collection : str

        configuration_id : str

        text : str

        idempotency_key : typing.Optional[str]

        filter : typing.Optional[typing.Dict[str, typing.Any]]

        limit : typing.Optional[int]

        use_credits : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.embeddings.runtime_embedding_search(
            collection="collection",
            configuration_id="configuration_id",
            text="text",
        )
        """
        _response = self._raw_client.runtime_embedding_search(
            collection=collection,
            configuration_id=configuration_id,
            text=text,
            idempotency_key=idempotency_key,
            filter=filter,
            limit=limit,
            use_credits=use_credits,
            request_options=request_options,
        )
        return _response.data

    def runtime_embedding_sources(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.embeddings.runtime_embedding_sources()
        """
        _response = self._raw_client.runtime_embedding_sources(request_options=request_options)
        return _response.data

    def runtime_embedding_usage(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.embeddings.runtime_embedding_usage()
        """
        _response = self._raw_client.runtime_embedding_usage(request_options=request_options)
        return _response.data


class AsyncEmbeddingsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawEmbeddingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawEmbeddingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawEmbeddingsClient
        """
        return self._raw_client

    async def runtime_embedding_list(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.embeddings.runtime_embedding_list()


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_embedding_list(request_options=request_options)
        return _response.data

    async def runtime_embedding_create(
        self,
        *,
        dimensions: int,
        model_id: str,
        name: str,
        source_key_columns: typing.Sequence[str],
        source_schema: str,
        source_table: str,
        source_text_column: str,
        idempotency_key: typing.Optional[str] = None,
        chunking: typing.Optional[Chunking] = OMIT,
        confirm_original_model: typing.Optional[bool] = OMIT,
        existing_vector_column: typing.Optional[str] = OMIT,
        mode: typing.Optional[ProcessingMode] = OMIT,
        use_credits: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EmbeddingConfiguration:
        """
        Parameters
        ----------
        dimensions : int

        model_id : str

        name : str

        source_key_columns : typing.Sequence[str]

        source_schema : str

        source_table : str

        source_text_column : str

        idempotency_key : typing.Optional[str]

        chunking : typing.Optional[Chunking]

        confirm_original_model : typing.Optional[bool]

        existing_vector_column : typing.Optional[str]

        mode : typing.Optional[ProcessingMode]

        use_credits : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EmbeddingConfiguration
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.embeddings.runtime_embedding_create(
                dimensions=1,
                model_id="model_id",
                name="name",
                source_key_columns=["source_key_columns"],
                source_schema="source_schema",
                source_table="source_table",
                source_text_column="source_text_column",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_embedding_create(
            dimensions=dimensions,
            model_id=model_id,
            name=name,
            source_key_columns=source_key_columns,
            source_schema=source_schema,
            source_table=source_table,
            source_text_column=source_text_column,
            idempotency_key=idempotency_key,
            chunking=chunking,
            confirm_original_model=confirm_original_model,
            existing_vector_column=existing_vector_column,
            mode=mode,
            use_credits=use_credits,
            request_options=request_options,
        )
        return _response.data

    async def runtime_embedding_get(
        self, configuration_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EmbeddingConfiguration:
        """
        Parameters
        ----------
        configuration_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EmbeddingConfiguration
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.embeddings.runtime_embedding_get(
                configuration_id="configuration_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_embedding_get(configuration_id, request_options=request_options)
        return _response.data

    async def runtime_embedding_remove(
        self,
        configuration_id: str,
        *,
        delete_managed_output: bool,
        expected_version: int,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Parameters
        ----------
        configuration_id : str

        delete_managed_output : bool

        expected_version : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.embeddings.runtime_embedding_remove(
                configuration_id="configuration_id",
                delete_managed_output=True,
                expected_version=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_embedding_remove(
            configuration_id,
            delete_managed_output=delete_managed_output,
            expected_version=expected_version,
            request_options=request_options,
        )
        return _response.data

    async def runtime_embedding_update(
        self,
        configuration_id: str,
        *,
        expected_version: int,
        mode: typing.Optional[ProcessingMode] = OMIT,
        name: typing.Optional[str] = OMIT,
        use_credits: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EmbeddingConfiguration:
        """
        Parameters
        ----------
        configuration_id : str

        expected_version : int

        mode : typing.Optional[ProcessingMode]

        name : typing.Optional[str]

        use_credits : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EmbeddingConfiguration
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.embeddings.runtime_embedding_update(
                configuration_id="configuration_id",
                expected_version=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_embedding_update(
            configuration_id,
            expected_version=expected_version,
            mode=mode,
            name=name,
            use_credits=use_credits,
            request_options=request_options,
        )
        return _response.data

    async def runtime_embedding_action(
        self,
        configuration_id: str,
        *,
        action: EmbeddingActionRequestAction,
        expected_version: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RuntimeEmbeddingActionResponse:
        """
        Parameters
        ----------
        configuration_id : str

        action : EmbeddingActionRequestAction

        expected_version : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RuntimeEmbeddingActionResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern.embeddings import EmbeddingActionRequestAction

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.embeddings.runtime_embedding_action(
                configuration_id="configuration_id",
                action=EmbeddingActionRequestAction.PAUSE,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_embedding_action(
            configuration_id, action=action, expected_version=expected_version, request_options=request_options
        )
        return _response.data

    async def runtime_embedding_context_handoff(
        self, configuration_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Parameters
        ----------
        configuration_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.embeddings.runtime_embedding_context_handoff(
                configuration_id="configuration_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_embedding_context_handoff(
            configuration_id, request_options=request_options
        )
        return _response.data

    async def runtime_embedding_issue_rows(
        self,
        configuration_id: str,
        *,
        after: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EmbeddingIssueRows:
        """
        Parameters
        ----------
        configuration_id : str

        after : typing.Optional[str]

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EmbeddingIssueRows
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.embeddings.runtime_embedding_issue_rows(
                configuration_id="configuration_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_embedding_issue_rows(
            configuration_id, after=after, limit=limit, request_options=request_options
        )
        return _response.data

    async def runtime_embedding_models(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.embeddings.runtime_embedding_models()


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_embedding_models(request_options=request_options)
        return _response.data

    async def runtime_embedding_preview(
        self,
        *,
        dimensions: int,
        model_id: str,
        name: str,
        source_key_columns: typing.Sequence[str],
        source_schema: str,
        source_table: str,
        source_text_column: str,
        chunking: typing.Optional[Chunking] = OMIT,
        confirm_original_model: typing.Optional[bool] = OMIT,
        existing_vector_column: typing.Optional[str] = OMIT,
        mode: typing.Optional[ProcessingMode] = OMIT,
        use_credits: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EmbeddingPreview:
        """
        Parameters
        ----------
        dimensions : int

        model_id : str

        name : str

        source_key_columns : typing.Sequence[str]

        source_schema : str

        source_table : str

        source_text_column : str

        chunking : typing.Optional[Chunking]

        confirm_original_model : typing.Optional[bool]

        existing_vector_column : typing.Optional[str]

        mode : typing.Optional[ProcessingMode]

        use_credits : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EmbeddingPreview
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.embeddings.runtime_embedding_preview(
                dimensions=1,
                model_id="model_id",
                name="name",
                source_key_columns=["source_key_columns"],
                source_schema="source_schema",
                source_table="source_table",
                source_text_column="source_text_column",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_embedding_preview(
            dimensions=dimensions,
            model_id=model_id,
            name=name,
            source_key_columns=source_key_columns,
            source_schema=source_schema,
            source_table=source_table,
            source_text_column=source_text_column,
            chunking=chunking,
            confirm_original_model=confirm_original_model,
            existing_vector_column=existing_vector_column,
            mode=mode,
            use_credits=use_credits,
            request_options=request_options,
        )
        return _response.data

    async def runtime_embedding_search(
        self,
        *,
        collection: str,
        configuration_id: str,
        text: str,
        idempotency_key: typing.Optional[str] = None,
        filter: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        limit: typing.Optional[int] = OMIT,
        use_credits: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Parameters
        ----------
        collection : str

        configuration_id : str

        text : str

        idempotency_key : typing.Optional[str]

        filter : typing.Optional[typing.Dict[str, typing.Any]]

        limit : typing.Optional[int]

        use_credits : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.embeddings.runtime_embedding_search(
                collection="collection",
                configuration_id="configuration_id",
                text="text",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_embedding_search(
            collection=collection,
            configuration_id=configuration_id,
            text=text,
            idempotency_key=idempotency_key,
            filter=filter,
            limit=limit,
            use_credits=use_credits,
            request_options=request_options,
        )
        return _response.data

    async def runtime_embedding_sources(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.embeddings.runtime_embedding_sources()


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_embedding_sources(request_options=request_options)
        return _response.data

    async def runtime_embedding_usage(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.embeddings.runtime_embedding_usage()


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_embedding_usage(request_options=request_options)
        return _response.data



import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.knowledge_base_info import KnowledgeBaseInfo
from .raw_client import AsyncRawKnowledgeBasesClient, RawKnowledgeBasesClient


OMIT = typing.cast(typing.Any, ...)


class KnowledgeBasesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawKnowledgeBasesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawKnowledgeBasesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawKnowledgeBasesClient
        """
        return self._raw_client

    def list_knowledge_bases(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[KnowledgeBaseInfo]:
        """
        List all available knowledge bases.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[KnowledgeBaseInfo]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.knowledge_bases.list_knowledge_bases()
        """
        _response = self._raw_client.list_knowledge_bases(request_options=request_options)
        return _response.data

    def delete_knowledge_bases_bulk(
        self, *, kb_names: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Delete multiple knowledge bases.

        Parameters
        ----------
        kb_names : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.knowledge_bases.delete_knowledge_bases_bulk(
            kb_names=["kb_names"],
        )
        """
        _response = self._raw_client.delete_knowledge_bases_bulk(kb_names=kb_names, request_options=request_options)
        return _response.data

    def get_knowledge_base(
        self, kb_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> KnowledgeBaseInfo:
        """
        Get detailed information about a specific knowledge base.

        Parameters
        ----------
        kb_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        KnowledgeBaseInfo
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.knowledge_bases.get_knowledge_base(
            kb_name="kb_name",
        )
        """
        _response = self._raw_client.get_knowledge_base(kb_name, request_options=request_options)
        return _response.data

    def delete_knowledge_base(
        self, kb_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, str]:
        """
        Delete a specific knowledge base.

        Parameters
        ----------
        kb_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, str]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.knowledge_bases.delete_knowledge_base(
            kb_name="kb_name",
        )
        """
        _response = self._raw_client.delete_knowledge_base(kb_name, request_options=request_options)
        return _response.data


class AsyncKnowledgeBasesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawKnowledgeBasesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawKnowledgeBasesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawKnowledgeBasesClient
        """
        return self._raw_client

    async def list_knowledge_bases(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[KnowledgeBaseInfo]:
        """
        List all available knowledge bases.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[KnowledgeBaseInfo]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.knowledge_bases.list_knowledge_bases()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_knowledge_bases(request_options=request_options)
        return _response.data

    async def delete_knowledge_bases_bulk(
        self, *, kb_names: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Delete multiple knowledge bases.

        Parameters
        ----------
        kb_names : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.knowledge_bases.delete_knowledge_bases_bulk(
                kb_names=["kb_names"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_knowledge_bases_bulk(
            kb_names=kb_names, request_options=request_options
        )
        return _response.data

    async def get_knowledge_base(
        self, kb_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> KnowledgeBaseInfo:
        """
        Get detailed information about a specific knowledge base.

        Parameters
        ----------
        kb_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        KnowledgeBaseInfo
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.knowledge_bases.get_knowledge_base(
                kb_name="kb_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_knowledge_base(kb_name, request_options=request_options)
        return _response.data

    async def delete_knowledge_base(
        self, kb_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, str]:
        """
        Delete a specific knowledge base.

        Parameters
        ----------
        kb_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, str]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.knowledge_bases.delete_knowledge_base(
                kb_name="kb_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_knowledge_base(kb_name, request_options=request_options)
        return _response.data

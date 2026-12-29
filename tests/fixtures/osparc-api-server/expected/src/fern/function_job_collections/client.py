

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.function_job_collection_status import FunctionJobCollectionStatus
from ..types.page_annotated_union_registered_project_function_job_registered_python_code_function_job_registered_solver_function_job_field_info_annotation_none_type_required_true_discriminator_function_class import (
    PageAnnotatedUnionRegisteredProjectFunctionJobRegisteredPythonCodeFunctionJobRegisteredSolverFunctionJobFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClass,
)
from ..types.page_registered_function_job_collection import PageRegisteredFunctionJobCollection
from ..types.registered_function_job_collection import RegisteredFunctionJobCollection
from .raw_client import AsyncRawFunctionJobCollectionsClient, RawFunctionJobCollectionsClient
from .types.function_job_collection_list_function_jobs_list_v0function_job_collections_function_job_collection_id_function_jobs_list_get_response_item import (
    FunctionJobCollectionListFunctionJobsListV0FunctionJobCollectionsFunctionJobCollectionIdFunctionJobsListGetResponseItem,
)
from .types.function_job_collection_list_function_jobs_v0function_job_collections_function_job_collection_id_function_jobs_get_response_item import (
    FunctionJobCollectionListFunctionJobsV0FunctionJobCollectionsFunctionJobCollectionIdFunctionJobsGetResponseItem,
)


OMIT = typing.cast(typing.Any, ...)


class FunctionJobCollectionsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawFunctionJobCollectionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawFunctionJobCollectionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawFunctionJobCollectionsClient
        """
        return self._raw_client

    def list_function_job_collections(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        has_function_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PageRegisteredFunctionJobCollection:
        """
        List function job collections

        New in *version 0.8.0*

        Parameters
        ----------
        limit : typing.Optional[int]

        offset : typing.Optional[int]

        has_function_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PageRegisteredFunctionJobCollection
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.function_job_collections.list_function_job_collections()
        """
        _response = self._raw_client.list_function_job_collections(
            limit=limit, offset=offset, has_function_id=has_function_id, request_options=request_options
        )
        return _response.data

    def register_function_job_collection(
        self,
        *,
        title: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        job_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RegisteredFunctionJobCollection:
        """
        Register function job collection

        New in *version 0.8.0*

        Parameters
        ----------
        title : typing.Optional[str]

        description : typing.Optional[str]

        job_ids : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RegisteredFunctionJobCollection
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.function_job_collections.register_function_job_collection()
        """
        _response = self._raw_client.register_function_job_collection(
            title=title, description=description, job_ids=job_ids, request_options=request_options
        )
        return _response.data

    def get_function_job_collection(
        self, function_job_collection_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> RegisteredFunctionJobCollection:
        """
        Get function job collection

        New in *version 0.8.0*

        Parameters
        ----------
        function_job_collection_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RegisteredFunctionJobCollection
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.function_job_collections.get_function_job_collection(
            function_job_collection_id="function_job_collection_id",
        )
        """
        _response = self._raw_client.get_function_job_collection(
            function_job_collection_id, request_options=request_options
        )
        return _response.data

    def delete_function_job_collection(
        self, function_job_collection_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Delete function job collection

        New in *version 0.8.0*

        Parameters
        ----------
        function_job_collection_id : str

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
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.function_job_collections.delete_function_job_collection(
            function_job_collection_id="function_job_collection_id",
        )
        """
        _response = self._raw_client.delete_function_job_collection(
            function_job_collection_id, request_options=request_options
        )
        return _response.data

    def function_job_collection_list_function_jobs(
        self, function_job_collection_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[
        FunctionJobCollectionListFunctionJobsV0FunctionJobCollectionsFunctionJobCollectionIdFunctionJobsGetResponseItem
    ]:
        """
        Get the function jobs in function job collection

        New in *version 0.8.0*

        Parameters
        ----------
        function_job_collection_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[FunctionJobCollectionListFunctionJobsV0FunctionJobCollectionsFunctionJobCollectionIdFunctionJobsGetResponseItem]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.function_job_collections.function_job_collection_list_function_jobs(
            function_job_collection_id="function_job_collection_id",
        )
        """
        _response = self._raw_client.function_job_collection_list_function_jobs(
            function_job_collection_id, request_options=request_options
        )
        return _response.data

    def function_job_collection_list_function_jobs_page(
        self,
        function_job_collection_id: str,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PageAnnotatedUnionRegisteredProjectFunctionJobRegisteredPythonCodeFunctionJobRegisteredSolverFunctionJobFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClass:
        """
        Get the function jobs in function job collection

        New in *version 0.11.0*

        Parameters
        ----------
        function_job_collection_id : str

        limit : typing.Optional[int]

        offset : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PageAnnotatedUnionRegisteredProjectFunctionJobRegisteredPythonCodeFunctionJobRegisteredSolverFunctionJobFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClass
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.function_job_collections.function_job_collection_list_function_jobs_page(
            function_job_collection_id="function_job_collection_id",
        )
        """
        _response = self._raw_client.function_job_collection_list_function_jobs_page(
            function_job_collection_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    def function_job_collection_list_function_jobs_list(
        self, function_job_collection_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[
        FunctionJobCollectionListFunctionJobsListV0FunctionJobCollectionsFunctionJobCollectionIdFunctionJobsListGetResponseItem
    ]:
        """
        Get the function jobs in function job collection

        New in *version 0.11.0*

        Parameters
        ----------
        function_job_collection_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[FunctionJobCollectionListFunctionJobsListV0FunctionJobCollectionsFunctionJobCollectionIdFunctionJobsListGetResponseItem]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.function_job_collections.function_job_collection_list_function_jobs_list(
            function_job_collection_id="function_job_collection_id",
        )
        """
        _response = self._raw_client.function_job_collection_list_function_jobs_list(
            function_job_collection_id, request_options=request_options
        )
        return _response.data

    def function_job_collection_status(
        self, function_job_collection_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> FunctionJobCollectionStatus:
        """
        Get function job collection status

        New in *version 0.8.0*

        Parameters
        ----------
        function_job_collection_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FunctionJobCollectionStatus
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.function_job_collections.function_job_collection_status(
            function_job_collection_id="function_job_collection_id",
        )
        """
        _response = self._raw_client.function_job_collection_status(
            function_job_collection_id, request_options=request_options
        )
        return _response.data


class AsyncFunctionJobCollectionsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawFunctionJobCollectionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawFunctionJobCollectionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFunctionJobCollectionsClient
        """
        return self._raw_client

    async def list_function_job_collections(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        has_function_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PageRegisteredFunctionJobCollection:
        """
        List function job collections

        New in *version 0.8.0*

        Parameters
        ----------
        limit : typing.Optional[int]

        offset : typing.Optional[int]

        has_function_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PageRegisteredFunctionJobCollection
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.function_job_collections.list_function_job_collections()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_function_job_collections(
            limit=limit, offset=offset, has_function_id=has_function_id, request_options=request_options
        )
        return _response.data

    async def register_function_job_collection(
        self,
        *,
        title: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        job_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RegisteredFunctionJobCollection:
        """
        Register function job collection

        New in *version 0.8.0*

        Parameters
        ----------
        title : typing.Optional[str]

        description : typing.Optional[str]

        job_ids : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RegisteredFunctionJobCollection
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.function_job_collections.register_function_job_collection()


        asyncio.run(main())
        """
        _response = await self._raw_client.register_function_job_collection(
            title=title, description=description, job_ids=job_ids, request_options=request_options
        )
        return _response.data

    async def get_function_job_collection(
        self, function_job_collection_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> RegisteredFunctionJobCollection:
        """
        Get function job collection

        New in *version 0.8.0*

        Parameters
        ----------
        function_job_collection_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RegisteredFunctionJobCollection
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.function_job_collections.get_function_job_collection(
                function_job_collection_id="function_job_collection_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_function_job_collection(
            function_job_collection_id, request_options=request_options
        )
        return _response.data

    async def delete_function_job_collection(
        self, function_job_collection_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Delete function job collection

        New in *version 0.8.0*

        Parameters
        ----------
        function_job_collection_id : str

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
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.function_job_collections.delete_function_job_collection(
                function_job_collection_id="function_job_collection_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_function_job_collection(
            function_job_collection_id, request_options=request_options
        )
        return _response.data

    async def function_job_collection_list_function_jobs(
        self, function_job_collection_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[
        FunctionJobCollectionListFunctionJobsV0FunctionJobCollectionsFunctionJobCollectionIdFunctionJobsGetResponseItem
    ]:
        """
        Get the function jobs in function job collection

        New in *version 0.8.0*

        Parameters
        ----------
        function_job_collection_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[FunctionJobCollectionListFunctionJobsV0FunctionJobCollectionsFunctionJobCollectionIdFunctionJobsGetResponseItem]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.function_job_collections.function_job_collection_list_function_jobs(
                function_job_collection_id="function_job_collection_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.function_job_collection_list_function_jobs(
            function_job_collection_id, request_options=request_options
        )
        return _response.data

    async def function_job_collection_list_function_jobs_page(
        self,
        function_job_collection_id: str,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PageAnnotatedUnionRegisteredProjectFunctionJobRegisteredPythonCodeFunctionJobRegisteredSolverFunctionJobFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClass:
        """
        Get the function jobs in function job collection

        New in *version 0.11.0*

        Parameters
        ----------
        function_job_collection_id : str

        limit : typing.Optional[int]

        offset : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PageAnnotatedUnionRegisteredProjectFunctionJobRegisteredPythonCodeFunctionJobRegisteredSolverFunctionJobFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClass
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.function_job_collections.function_job_collection_list_function_jobs_page(
                function_job_collection_id="function_job_collection_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.function_job_collection_list_function_jobs_page(
            function_job_collection_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    async def function_job_collection_list_function_jobs_list(
        self, function_job_collection_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[
        FunctionJobCollectionListFunctionJobsListV0FunctionJobCollectionsFunctionJobCollectionIdFunctionJobsListGetResponseItem
    ]:
        """
        Get the function jobs in function job collection

        New in *version 0.11.0*

        Parameters
        ----------
        function_job_collection_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[FunctionJobCollectionListFunctionJobsListV0FunctionJobCollectionsFunctionJobCollectionIdFunctionJobsListGetResponseItem]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.function_job_collections.function_job_collection_list_function_jobs_list(
                function_job_collection_id="function_job_collection_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.function_job_collection_list_function_jobs_list(
            function_job_collection_id, request_options=request_options
        )
        return _response.data

    async def function_job_collection_status(
        self, function_job_collection_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> FunctionJobCollectionStatus:
        """
        Get function job collection status

        New in *version 0.8.0*

        Parameters
        ----------
        function_job_collection_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FunctionJobCollectionStatus
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.function_job_collections.function_job_collection_status(
                function_job_collection_id="function_job_collection_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.function_job_collection_status(
            function_job_collection_id, request_options=request_options
        )
        return _response.data

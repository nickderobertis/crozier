

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.function_job_status import FunctionJobStatus
from ..types.page_registered_function_job_withor_without_status import PageRegisteredFunctionJobWithorWithoutStatus
from ..types.task_get import TaskGet
from .raw_client import AsyncRawFunctionJobsClient, RawFunctionJobsClient
from .types.get_function_job_v0function_jobs_function_job_id_get_response import (
    GetFunctionJobV0FunctionJobsFunctionJobIdGetResponse,
)
from .types.register_function_job_v0function_jobs_post_request import RegisterFunctionJobV0FunctionJobsPostRequest
from .types.register_function_job_v0function_jobs_post_response import RegisterFunctionJobV0FunctionJobsPostResponse


OMIT = typing.cast(typing.Any, ...)


class FunctionJobsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawFunctionJobsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawFunctionJobsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawFunctionJobsClient
        """
        return self._raw_client

    def list_function_jobs(
        self,
        *,
        include_status: typing.Optional[bool] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        function_id: typing.Optional[str] = None,
        function_job_ids: typing.Optional[typing.Sequence[str]] = None,
        function_job_collection_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PageRegisteredFunctionJobWithorWithoutStatus:
        """
        List function jobs

        New in *version 0.8.0*

        Added in *version 0.9.0*: add `created_at` field in the registered function-related objects

        Added in *version 0.11.0*: add filter by `function_id`, `function_job_ids` and `function_job_collection_id`

        Added in *version 0.13.0*: add include_status bool query parameter to list function jobs with their status

        Parameters
        ----------
        include_status : typing.Optional[bool]
            Include job status in response

        limit : typing.Optional[int]

        offset : typing.Optional[int]

        function_id : typing.Optional[str]
            Filter by function ID pattern

        function_job_ids : typing.Optional[typing.Sequence[str]]
            Filter by function job IDs

        function_job_collection_id : typing.Optional[str]
            Filter by function job collection ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PageRegisteredFunctionJobWithorWithoutStatus
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.function_jobs.list_function_jobs()
        """
        _response = self._raw_client.list_function_jobs(
            include_status=include_status,
            limit=limit,
            offset=offset,
            function_id=function_id,
            function_job_ids=function_job_ids,
            function_job_collection_id=function_job_collection_id,
            request_options=request_options,
        )
        return _response.data

    def register_function_job(
        self,
        *,
        request: RegisterFunctionJobV0FunctionJobsPostRequest,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RegisterFunctionJobV0FunctionJobsPostResponse:
        """
        Create function job

        New in *version 0.8.0*

        Added in *version 0.9.0*: add `created_at` field in the registered function-related objects

        Parameters
        ----------
        request : RegisterFunctionJobV0FunctionJobsPostRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RegisterFunctionJobV0FunctionJobsPostResponse
            Successful Response

        Examples
        --------
        from fern.function_jobs import (
            RegisterFunctionJobV0FunctionJobsPostRequest_Project,
        )

        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.function_jobs.register_function_job(
            request=RegisterFunctionJobV0FunctionJobsPostRequest_Project(
                function_uid="function_uid",
            ),
        )
        """
        _response = self._raw_client.register_function_job(request=request, request_options=request_options)
        return _response.data

    def get_function_job(
        self, function_job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetFunctionJobV0FunctionJobsFunctionJobIdGetResponse:
        """
        Get function job

        New in *version 0.8.0*

        Added in *version 0.9.0*: add `created_at` field in the registered function-related objects

        Parameters
        ----------
        function_job_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetFunctionJobV0FunctionJobsFunctionJobIdGetResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.function_jobs.get_function_job(
            function_job_id="function_job_id",
        )
        """
        _response = self._raw_client.get_function_job(function_job_id, request_options=request_options)
        return _response.data

    def delete_function_job(
        self, function_job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Delete function job

        New in *version 0.8.0*

        Parameters
        ----------
        function_job_id : str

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
        client.function_jobs.delete_function_job(
            function_job_id="function_job_id",
        )
        """
        _response = self._raw_client.delete_function_job(function_job_id, request_options=request_options)
        return _response.data

    def function_job_status(
        self, function_job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> FunctionJobStatus:
        """
        Get function job status

        New in *version 0.8.0*

        Parameters
        ----------
        function_job_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FunctionJobStatus
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.function_jobs.function_job_status(
            function_job_id="function_job_id",
        )
        """
        _response = self._raw_client.function_job_status(function_job_id, request_options=request_options)
        return _response.data

    def function_job_outputs(
        self, function_job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Optional[typing.Dict[str, typing.Any]]:
        """
        Get function job outputs

        New in *version 0.8.0*

        Parameters
        ----------
        function_job_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Optional[typing.Dict[str, typing.Any]]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.function_jobs.function_job_outputs(
            function_job_id="function_job_id",
        )
        """
        _response = self._raw_client.function_job_outputs(function_job_id, request_options=request_options)
        return _response.data

    def get_function_job_logs_task(
        self, function_job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TaskGet:
        """
        Get function job logs task

        New in *version 0.11.0*

        Parameters
        ----------
        function_job_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TaskGet
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.function_jobs.get_function_job_logs_task(
            function_job_id="function_job_id",
        )
        """
        _response = self._raw_client.get_function_job_logs_task(function_job_id, request_options=request_options)
        return _response.data


class AsyncFunctionJobsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawFunctionJobsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawFunctionJobsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFunctionJobsClient
        """
        return self._raw_client

    async def list_function_jobs(
        self,
        *,
        include_status: typing.Optional[bool] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        function_id: typing.Optional[str] = None,
        function_job_ids: typing.Optional[typing.Sequence[str]] = None,
        function_job_collection_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PageRegisteredFunctionJobWithorWithoutStatus:
        """
        List function jobs

        New in *version 0.8.0*

        Added in *version 0.9.0*: add `created_at` field in the registered function-related objects

        Added in *version 0.11.0*: add filter by `function_id`, `function_job_ids` and `function_job_collection_id`

        Added in *version 0.13.0*: add include_status bool query parameter to list function jobs with their status

        Parameters
        ----------
        include_status : typing.Optional[bool]
            Include job status in response

        limit : typing.Optional[int]

        offset : typing.Optional[int]

        function_id : typing.Optional[str]
            Filter by function ID pattern

        function_job_ids : typing.Optional[typing.Sequence[str]]
            Filter by function job IDs

        function_job_collection_id : typing.Optional[str]
            Filter by function job collection ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PageRegisteredFunctionJobWithorWithoutStatus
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
            await client.function_jobs.list_function_jobs()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_function_jobs(
            include_status=include_status,
            limit=limit,
            offset=offset,
            function_id=function_id,
            function_job_ids=function_job_ids,
            function_job_collection_id=function_job_collection_id,
            request_options=request_options,
        )
        return _response.data

    async def register_function_job(
        self,
        *,
        request: RegisterFunctionJobV0FunctionJobsPostRequest,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RegisterFunctionJobV0FunctionJobsPostResponse:
        """
        Create function job

        New in *version 0.8.0*

        Added in *version 0.9.0*: add `created_at` field in the registered function-related objects

        Parameters
        ----------
        request : RegisterFunctionJobV0FunctionJobsPostRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RegisterFunctionJobV0FunctionJobsPostResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern.function_jobs import (
            RegisterFunctionJobV0FunctionJobsPostRequest_Project,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.function_jobs.register_function_job(
                request=RegisterFunctionJobV0FunctionJobsPostRequest_Project(
                    function_uid="function_uid",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.register_function_job(request=request, request_options=request_options)
        return _response.data

    async def get_function_job(
        self, function_job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetFunctionJobV0FunctionJobsFunctionJobIdGetResponse:
        """
        Get function job

        New in *version 0.8.0*

        Added in *version 0.9.0*: add `created_at` field in the registered function-related objects

        Parameters
        ----------
        function_job_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetFunctionJobV0FunctionJobsFunctionJobIdGetResponse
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
            await client.function_jobs.get_function_job(
                function_job_id="function_job_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_function_job(function_job_id, request_options=request_options)
        return _response.data

    async def delete_function_job(
        self, function_job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Delete function job

        New in *version 0.8.0*

        Parameters
        ----------
        function_job_id : str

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
            await client.function_jobs.delete_function_job(
                function_job_id="function_job_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_function_job(function_job_id, request_options=request_options)
        return _response.data

    async def function_job_status(
        self, function_job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> FunctionJobStatus:
        """
        Get function job status

        New in *version 0.8.0*

        Parameters
        ----------
        function_job_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FunctionJobStatus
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
            await client.function_jobs.function_job_status(
                function_job_id="function_job_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.function_job_status(function_job_id, request_options=request_options)
        return _response.data

    async def function_job_outputs(
        self, function_job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Optional[typing.Dict[str, typing.Any]]:
        """
        Get function job outputs

        New in *version 0.8.0*

        Parameters
        ----------
        function_job_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Optional[typing.Dict[str, typing.Any]]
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
            await client.function_jobs.function_job_outputs(
                function_job_id="function_job_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.function_job_outputs(function_job_id, request_options=request_options)
        return _response.data

    async def get_function_job_logs_task(
        self, function_job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TaskGet:
        """
        Get function job logs task

        New in *version 0.11.0*

        Parameters
        ----------
        function_job_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TaskGet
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
            await client.function_jobs.get_function_job_logs_task(
                function_job_id="function_job_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_function_job_logs_task(function_job_id, request_options=request_options)
        return _response.data

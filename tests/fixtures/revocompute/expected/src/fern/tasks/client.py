

import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.task_id import TaskId
from ..types.task_preflight import TaskPreflight
from ..types.task_status import TaskStatus
from ..types.user_metrics import UserMetrics
from .raw_client import AsyncRawTasksClient, RawTasksClient
from .types.get_current_user_metrics_request_window import GetCurrentUserMetricsRequestWindow


OMIT = typing.cast(typing.Any, ...)


class TasksClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTasksClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTasksClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTasksClient
        """
        return self._raw_client

    def get_current_user_metrics(
        self,
        *,
        window: typing.Optional[GetCurrentUserMetricsRequestWindow] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UserMetrics:
        """
        Bounded aggregation over the authenticated user's persisted Tasks only. One window parameter selects the period; the endpoint never reports another user's Tasks.

        Parameters
        ----------
        window : typing.Optional[GetCurrentUserMetricsRequestWindow]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserMetrics
            Self-scoped Task aggregates for the selected window

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.tasks.get_current_user_metrics()
        """
        _response = self._raw_client.get_current_user_metrics(window=window, request_options=request_options)
        return _response.data

    def submit_task(
        self,
        *,
        task_type: str,
        files: typing.Optional[typing.List[core.File]] = OMIT,
        input_roles: typing.Optional[typing.List[str]] = OMIT,
        input_paths: typing.Optional[typing.List[str]] = OMIT,
        workspace: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TaskStatus:
        """
        Submit uploads explicitly bound to named task input roles. Runner parameters are flat string fields named params[parameter_name]. The optional workspace field is a JSON-encoded version-2 workspace document. Accepted responses include the stable task ID and links for status and result discovery; Location also points to the status endpoint.

        Parameters
        ----------
        task_type : str
            Enabled task-type name from GET /compute/api/types; omitted when it is supplied by the request path.

        files : typing.Optional[typing.List[core.File]]
            See core.File for more documentation

        input_roles : typing.Optional[typing.List[str]]
            Role ID corresponding positionally to each multipart files part.

        input_paths : typing.Optional[typing.List[str]]
            Optional relative paths corresponding to files, used by multi-file task types.

        workspace : typing.Optional[str]
            Optional JSON-encoded version-2 workspace document.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TaskStatus
            An identical task is already queued or running

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.tasks.submit_task(
            task_type="task_type",
        )
        """
        _response = self._raw_client.submit_task(
            task_type=task_type,
            files=files,
            input_roles=input_roles,
            input_paths=input_paths,
            workspace=workspace,
            request_options=request_options,
        )
        return _response.data

    def preflight_task(
        self,
        task_type_path_param: str,
        *,
        files: typing.Optional[typing.List[core.File]] = OMIT,
        input_roles: typing.Optional[typing.List[str]] = OMIT,
        input_paths: typing.Optional[typing.List[str]] = OMIT,
        task_type: typing.Optional[str] = OMIT,
        workspace: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TaskPreflight:
        """
        Runs the same Core security, task contract, and current admission checks as submission. It does not create a Task, persist uploaded bytes, consume GPU credits, or enqueue work.

        Parameters
        ----------
        task_type_path_param : str

        files : typing.Optional[typing.List[core.File]]
            See core.File for more documentation

        input_roles : typing.Optional[typing.List[str]]
            Role ID corresponding positionally to each multipart files part.

        input_paths : typing.Optional[typing.List[str]]
            Optional relative paths corresponding to files, used by multi-file task types.

        task_type : typing.Optional[str]
            Enabled task-type name from GET /compute/api/types; omitted when it is supplied by the request path.

        workspace : typing.Optional[str]
            Optional JSON-encoded version-2 workspace document.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TaskPreflight
            Security, contract, and admission checks passed

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.tasks.preflight_task(
            task_type_path_param="task_type",
        )
        """
        _response = self._raw_client.preflight_task(
            task_type_path_param,
            files=files,
            input_roles=input_roles,
            input_paths=input_paths,
            task_type=task_type,
            workspace=workspace,
            request_options=request_options,
        )
        return _response.data

    def get_task_status(
        self, task_id: TaskId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TaskStatus:
        """
        Parameters
        ----------
        task_id : TaskId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TaskStatus
            Visible terminal task status, including failures; failed tasks return 200 so URL clients can reconstruct their terminal state, while missing or concealed tasks return 404

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.tasks.get_task_status(
            task_id="0123456789abcdef0123456789abcdef",
        )
        """
        _response = self._raw_client.get_task_status(task_id, request_options=request_options)
        return _response.data

    def cancel_task(self, task_id: TaskId, *, request_options: typing.Optional[RequestOptions] = None) -> TaskStatus:
        """
        Parameters
        ----------
        task_id : TaskId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TaskStatus
            Cancellation claimed

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.tasks.cancel_task(
            task_id="0123456789abcdef0123456789abcdef",
        )
        """
        _response = self._raw_client.cancel_task(task_id, request_options=request_options)
        return _response.data

    def delete_task(self, task_id: TaskId, *, request_options: typing.Optional[RequestOptions] = None) -> TaskStatus:
        """
        Parameters
        ----------
        task_id : TaskId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TaskStatus
            Task deleted

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.tasks.delete_task(
            task_id="0123456789abcdef0123456789abcdef",
        )
        """
        _response = self._raw_client.delete_task(task_id, request_options=request_options)
        return _response.data

    def delete_tasks(
        self, *, md5sums: typing.Sequence[TaskId], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.List[str]]:
        """
        Parameters
        ----------
        md5sums : typing.Sequence[TaskId]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.List[str]]
            Per-task deletion outcomes

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.tasks.delete_tasks(
            md5sums=["0123456789abcdef0123456789abcdef"],
        )
        """
        _response = self._raw_client.delete_tasks(md5sums=md5sums, request_options=request_options)
        return _response.data


class AsyncTasksClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTasksClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTasksClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTasksClient
        """
        return self._raw_client

    async def get_current_user_metrics(
        self,
        *,
        window: typing.Optional[GetCurrentUserMetricsRequestWindow] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UserMetrics:
        """
        Bounded aggregation over the authenticated user's persisted Tasks only. One window parameter selects the period; the endpoint never reports another user's Tasks.

        Parameters
        ----------
        window : typing.Optional[GetCurrentUserMetricsRequestWindow]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserMetrics
            Self-scoped Task aggregates for the selected window

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.tasks.get_current_user_metrics()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_current_user_metrics(window=window, request_options=request_options)
        return _response.data

    async def submit_task(
        self,
        *,
        task_type: str,
        files: typing.Optional[typing.List[core.File]] = OMIT,
        input_roles: typing.Optional[typing.List[str]] = OMIT,
        input_paths: typing.Optional[typing.List[str]] = OMIT,
        workspace: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TaskStatus:
        """
        Submit uploads explicitly bound to named task input roles. Runner parameters are flat string fields named params[parameter_name]. The optional workspace field is a JSON-encoded version-2 workspace document. Accepted responses include the stable task ID and links for status and result discovery; Location also points to the status endpoint.

        Parameters
        ----------
        task_type : str
            Enabled task-type name from GET /compute/api/types; omitted when it is supplied by the request path.

        files : typing.Optional[typing.List[core.File]]
            See core.File for more documentation

        input_roles : typing.Optional[typing.List[str]]
            Role ID corresponding positionally to each multipart files part.

        input_paths : typing.Optional[typing.List[str]]
            Optional relative paths corresponding to files, used by multi-file task types.

        workspace : typing.Optional[str]
            Optional JSON-encoded version-2 workspace document.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TaskStatus
            An identical task is already queued or running

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.tasks.submit_task(
                task_type="task_type",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.submit_task(
            task_type=task_type,
            files=files,
            input_roles=input_roles,
            input_paths=input_paths,
            workspace=workspace,
            request_options=request_options,
        )
        return _response.data

    async def preflight_task(
        self,
        task_type_path_param: str,
        *,
        files: typing.Optional[typing.List[core.File]] = OMIT,
        input_roles: typing.Optional[typing.List[str]] = OMIT,
        input_paths: typing.Optional[typing.List[str]] = OMIT,
        task_type: typing.Optional[str] = OMIT,
        workspace: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TaskPreflight:
        """
        Runs the same Core security, task contract, and current admission checks as submission. It does not create a Task, persist uploaded bytes, consume GPU credits, or enqueue work.

        Parameters
        ----------
        task_type_path_param : str

        files : typing.Optional[typing.List[core.File]]
            See core.File for more documentation

        input_roles : typing.Optional[typing.List[str]]
            Role ID corresponding positionally to each multipart files part.

        input_paths : typing.Optional[typing.List[str]]
            Optional relative paths corresponding to files, used by multi-file task types.

        task_type : typing.Optional[str]
            Enabled task-type name from GET /compute/api/types; omitted when it is supplied by the request path.

        workspace : typing.Optional[str]
            Optional JSON-encoded version-2 workspace document.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TaskPreflight
            Security, contract, and admission checks passed

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.tasks.preflight_task(
                task_type_path_param="task_type",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.preflight_task(
            task_type_path_param,
            files=files,
            input_roles=input_roles,
            input_paths=input_paths,
            task_type=task_type,
            workspace=workspace,
            request_options=request_options,
        )
        return _response.data

    async def get_task_status(
        self, task_id: TaskId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TaskStatus:
        """
        Parameters
        ----------
        task_id : TaskId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TaskStatus
            Visible terminal task status, including failures; failed tasks return 200 so URL clients can reconstruct their terminal state, while missing or concealed tasks return 404

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.tasks.get_task_status(
                task_id="0123456789abcdef0123456789abcdef",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_task_status(task_id, request_options=request_options)
        return _response.data

    async def cancel_task(
        self, task_id: TaskId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TaskStatus:
        """
        Parameters
        ----------
        task_id : TaskId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TaskStatus
            Cancellation claimed

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.tasks.cancel_task(
                task_id="0123456789abcdef0123456789abcdef",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.cancel_task(task_id, request_options=request_options)
        return _response.data

    async def delete_task(
        self, task_id: TaskId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TaskStatus:
        """
        Parameters
        ----------
        task_id : TaskId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TaskStatus
            Task deleted

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.tasks.delete_task(
                task_id="0123456789abcdef0123456789abcdef",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_task(task_id, request_options=request_options)
        return _response.data

    async def delete_tasks(
        self, *, md5sums: typing.Sequence[TaskId], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.List[str]]:
        """
        Parameters
        ----------
        md5sums : typing.Sequence[TaskId]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.List[str]]
            Per-task deletion outcomes

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.tasks.delete_tasks(
                md5sums=["0123456789abcdef0123456789abcdef"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_tasks(md5sums=md5sums, request_options=request_options)
        return _response.data

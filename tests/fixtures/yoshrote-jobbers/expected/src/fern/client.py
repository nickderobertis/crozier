

import datetime as dt
import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .core.request_options import RequestOptions
from .raw_client import AsyncRawFernApi, RawFernApi
from .types.concurrency_policy import ConcurrencyPolicy
from .types.pagination_order import PaginationOrder
from .types.rate_period import RatePeriod
from .types.root_response import RootResponse
from .types.routing_strategy import RoutingStrategy
from .types.task import Task
from .types.task_config import TaskConfig
from .types.task_dag_callbacks_item import TaskDagCallbacksItem
from .types.task_status import TaskStatus


OMIT = typing.cast(typing.Any, ...)


class FernApi:
    """
    Use this class to access the different functions within the SDK. You can instantiate any number of clients with different configuration that will propagate to these functions.

    Parameters
    ----------
    base_url : str
        The base url to use for requests from the client.

    headers : typing.Optional[typing.Dict[str, str]]
        Additional headers to send with every request.

    timeout : typing.Optional[float]
        The timeout to be used, in seconds, for requests. By default the timeout is 60 seconds, unless a custom httpx client is used, in which case this default is not enforced.

    max_retries : typing.Optional[int]
        The default maximum number of retries for failed requests. Defaults to 2. Per-request `max_retries` in `request_options` takes precedence over this value.

    stream_reconnection_enabled : typing.Optional[bool]
        Whether to automatically reconnect on stream disconnection for resumable streaming endpoints. Defaults to True. Per-request `stream_reconnection_enabled` in `request_options` takes precedence over this value.

    max_stream_reconnection_attempts : typing.Optional[int]
        The maximum number of reconnection attempts for resumable streaming endpoints. Defaults to no limit. Per-request `max_stream_reconnection_attempts` in `request_options` takes precedence over this value.

    follow_redirects : typing.Optional[bool]
        Whether the default httpx client follows redirects or not, this is irrelevant if a custom httpx client is passed in.

    httpx_client : typing.Optional[httpx.Client]
        The httpx client to use for making requests, a preconfigured client is used by default, however this is useful should you want to pass in any custom httpx configuration.

    logging : typing.Optional[typing.Union[LogConfig, Logger]]
        Configure logging for the SDK. Accepts a LogConfig dict with 'level' (debug/info/warn/error), 'logger' (custom logger implementation), and 'silent' (boolean, defaults to True) fields. You can also pass a pre-configured Logger instance.

    Examples
    --------
    from fern import FernApi

    client = FernApi(
        base_url="https://yourhost.com/path/to/api",
    )
    """

    def __init__(
        self,
        *,
        base_url: str,
        headers: typing.Optional[typing.Dict[str, str]] = None,
        timeout: typing.Optional[float] = None,
        max_retries: typing.Optional[int] = None,
        stream_reconnection_enabled: typing.Optional[bool] = None,
        max_stream_reconnection_attempts: typing.Optional[int] = None,
        follow_redirects: typing.Optional[bool] = True,
        httpx_client: typing.Optional[httpx.Client] = None,
        logging: typing.Optional[typing.Union[LogConfig, Logger]] = None,
    ):
        _defaulted_timeout = timeout if timeout is not None else 60 if httpx_client is None else None
        _defaulted_max_retries = max_retries if max_retries is not None else 2
        self._client_wrapper = SyncClientWrapper(
            base_url=base_url,
            headers=headers,
            httpx_client=httpx_client
            if httpx_client is not None
            else httpx.Client(timeout=_defaulted_timeout, follow_redirects=follow_redirects)
            if follow_redirects is not None
            else httpx.Client(timeout=_defaulted_timeout),
            timeout=_defaulted_timeout,
            max_retries=_defaulted_max_retries,
            stream_reconnection_enabled=stream_reconnection_enabled,
            max_stream_reconnection_attempts=max_stream_reconnection_attempts,
            logging=logging,
        )
        self._raw_client = RawFernApi(client_wrapper=self._client_wrapper)

    @property
    def with_raw_response(self) -> RawFernApi:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawFernApi
        """
        return self._raw_client

    def read_root_get(self, *, request_options: typing.Optional[RequestOptions] = None) -> RootResponse:
        """
        Serve the index page.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RootResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.read_root_get()
        """
        _response = self._raw_client.read_root_get(request_options=request_options)
        return _response.data

    def submit_task_submit_task_post(
        self,
        *,
        id: bytes,
        name: str,
        queue: typing.Optional[str] = OMIT,
        version: typing.Optional[int] = OMIT,
        parameters: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        results: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        errors: typing.Optional[typing.Sequence[str]] = OMIT,
        retry_attempt: typing.Optional[int] = OMIT,
        status: typing.Optional[TaskStatus] = OMIT,
        submitted_at: typing.Optional[dt.datetime] = OMIT,
        retried_at: typing.Optional[dt.datetime] = OMIT,
        started_at: typing.Optional[dt.datetime] = OMIT,
        heartbeat_at: typing.Optional[dt.datetime] = OMIT,
        completed_at: typing.Optional[dt.datetime] = OMIT,
        task_config: typing.Optional[TaskConfig] = OMIT,
        dag_callbacks: typing.Optional[typing.Sequence[TaskDagCallbacksItem]] = OMIT,
        parent_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        cron_id: typing.Optional[bytes] = OMIT,
        dag_run_id: typing.Optional[bytes] = OMIT,
        dag_run_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Handle task submission.

        Parameters
        ----------
        id : bytes

        name : str

        queue : typing.Optional[str]

        version : typing.Optional[int]

        parameters : typing.Optional[typing.Dict[str, typing.Any]]

        results : typing.Optional[typing.Dict[str, typing.Any]]

        errors : typing.Optional[typing.Sequence[str]]

        retry_attempt : typing.Optional[int]

        status : typing.Optional[TaskStatus]

        submitted_at : typing.Optional[dt.datetime]

        retried_at : typing.Optional[dt.datetime]

        started_at : typing.Optional[dt.datetime]

        heartbeat_at : typing.Optional[dt.datetime]

        completed_at : typing.Optional[dt.datetime]

        task_config : typing.Optional[TaskConfig]

        dag_callbacks : typing.Optional[typing.Sequence[TaskDagCallbacksItem]]

        parent_ids : typing.Optional[typing.Sequence[str]]

        cron_id : typing.Optional[bytes]

        dag_run_id : typing.Optional[bytes]

        dag_run_name : typing.Optional[str]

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
            base_url="https://yourhost.com/path/to/api",
        )
        client.submit_task_submit_task_post(
            id="id",
            name="name",
        )
        """
        _response = self._raw_client.submit_task_submit_task_post(
            id=id,
            name=name,
            queue=queue,
            version=version,
            parameters=parameters,
            results=results,
            errors=errors,
            retry_attempt=retry_attempt,
            status=status,
            submitted_at=submitted_at,
            retried_at=retried_at,
            started_at=started_at,
            heartbeat_at=heartbeat_at,
            completed_at=completed_at,
            task_config=task_config,
            dag_callbacks=dag_callbacks,
            parent_ids=parent_ids,
            cron_id=cron_id,
            dag_run_id=dag_run_id,
            dag_run_name=dag_run_name,
            request_options=request_options,
        )
        return _response.data

    def schedule_task_schedule_task_post(
        self, *, task: Task, run_at: dt.datetime, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Schedule a task to run at a specific UTC datetime.

        Parameters
        ----------
        task : Task

        run_at : dt.datetime
            UTC datetime when the task should be executed.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successful Response

        Examples
        --------
        import datetime

        from fern import FernApi, Task

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.schedule_task_schedule_task_post(
            task=Task(
                id="id",
                name="name",
            ),
            run_at=datetime.datetime.fromisoformat(
                "2024-01-15 09:30:00+00:00",
            ),
        )
        """
        _response = self._raw_client.schedule_task_schedule_task_post(
            task=task, run_at=run_at, request_options=request_options
        )
        return _response.data

    def get_task_status_task_status_task_id_get(
        self, task_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Retrieve the status of a specific task.

        If the task is the root of a DAG (has ``dag_callbacks``), the response
        includes a ``dag_diagram`` field containing a mermaid flowchart of the
        full DAG structure rooted at this task.

        Parameters
        ----------
        task_id : str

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
            base_url="https://yourhost.com/path/to/api",
        )
        client.get_task_status_task_status_task_id_get(
            task_id="task_id",
        )
        """
        _response = self._raw_client.get_task_status_task_status_task_id_get(task_id, request_options=request_options)
        return _response.data

    def cancel_task_task_task_id_cancel_post(
        self, task_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Cancel a running task by publishing to its cancellation channel.

        Parameters
        ----------
        task_id : str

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
            base_url="https://yourhost.com/path/to/api",
        )
        client.cancel_task_task_task_id_cancel_post(
            task_id="task_id",
        )
        """
        _response = self._raw_client.cancel_task_task_task_id_cancel_post(task_id, request_options=request_options)
        return _response.data

    def cancel_tasks_tasks_cancel_post(
        self, *, task_ids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Cancel multiple tasks by publishing to each task's cancellation channel.

        Parameters
        ----------
        task_ids : typing.Sequence[str]
            List of task IDs to cancel.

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
            base_url="https://yourhost.com/path/to/api",
        )
        client.cancel_tasks_tasks_cancel_post(
            task_ids=["task_ids"],
        )
        """
        _response = self._raw_client.cancel_tasks_tasks_cancel_post(task_ids=task_ids, request_options=request_options)
        return _response.data

    def get_task_list_task_list_get(
        self,
        *,
        queue: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        start: typing.Optional[bytes] = None,
        order_by: typing.Optional[PaginationOrder] = None,
        task_name: typing.Optional[str] = None,
        task_version: typing.Optional[int] = None,
        status: typing.Optional[TaskStatus] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Retrieve the list of all tasks.

        Parameters
        ----------
        queue : str

        limit : typing.Optional[int]

        offset : typing.Optional[int]

        start : typing.Optional[bytes]

        order_by : typing.Optional[PaginationOrder]

        task_name : typing.Optional[str]

        task_version : typing.Optional[int]

        status : typing.Optional[TaskStatus]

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
            base_url="https://yourhost.com/path/to/api",
        )
        client.get_task_list_task_list_get(
            queue="queue",
        )
        """
        _response = self._raw_client.get_task_list_task_list_get(
            queue=queue,
            limit=limit,
            offset=offset,
            start=start,
            order_by=order_by,
            task_name=task_name,
            task_version=task_version,
            status=status,
            request_options=request_options,
        )
        return _response.data

    def get_queues_queues_role_get(
        self, role: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Retrieve the list of all queues for a given role.

        Parameters
        ----------
        role : str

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
            base_url="https://yourhost.com/path/to/api",
        )
        client.get_queues_queues_role_get(
            role="role",
        )
        """
        _response = self._raw_client.get_queues_queues_role_get(role, request_options=request_options)
        return _response.data

    def set_queues_queues_role_post(
        self, role: str, *, request: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Set the list of all queues for a given role.

        Parameters
        ----------
        role : str

        request : typing.Sequence[str]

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
            base_url="https://yourhost.com/path/to/api",
        )
        client.set_queues_queues_role_post(
            role="role",
            request=["string"],
        )
        """
        _response = self._raw_client.set_queues_queues_role_post(role, request=request, request_options=request_options)
        return _response.data

    def get_all_queues_queues_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Retrieve the list of all queues.

        Parameters
        ----------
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
            base_url="https://yourhost.com/path/to/api",
        )
        client.get_all_queues_queues_get()
        """
        _response = self._raw_client.get_all_queues_queues_get(request_options=request_options)
        return _response.data

    def create_queue_queues_post(
        self,
        *,
        name: str,
        max_concurrent: typing.Optional[int] = OMIT,
        rate_numerator: typing.Optional[int] = OMIT,
        rate_denominator: typing.Optional[int] = OMIT,
        rate_period: typing.Optional[RatePeriod] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Create a new queue with its configuration. Returns 409 if the queue already exists.

        Parameters
        ----------
        name : str

        max_concurrent : typing.Optional[int]

        rate_numerator : typing.Optional[int]

        rate_denominator : typing.Optional[int]

        rate_period : typing.Optional[RatePeriod]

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
            base_url="https://yourhost.com/path/to/api",
        )
        client.create_queue_queues_post(
            name="name",
        )
        """
        _response = self._raw_client.create_queue_queues_post(
            name=name,
            max_concurrent=max_concurrent,
            rate_numerator=rate_numerator,
            rate_denominator=rate_denominator,
            rate_period=rate_period,
            request_options=request_options,
        )
        return _response.data

    def get_queue_config_queues_queue_name_config_get(
        self, queue_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Retrieve the configuration for a specific queue.

        Parameters
        ----------
        queue_name : str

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
            base_url="https://yourhost.com/path/to/api",
        )
        client.get_queue_config_queues_queue_name_config_get(
            queue_name="queue_name",
        )
        """
        _response = self._raw_client.get_queue_config_queues_queue_name_config_get(
            queue_name, request_options=request_options
        )
        return _response.data

    def update_queue_queues_queue_name_put(
        self,
        queue_name: str,
        *,
        name: str,
        max_concurrent: typing.Optional[int] = OMIT,
        rate_numerator: typing.Optional[int] = OMIT,
        rate_denominator: typing.Optional[int] = OMIT,
        rate_period: typing.Optional[RatePeriod] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Create or update the configuration for a queue. The name in the body is ignored; the path name is used.

        Parameters
        ----------
        queue_name : str

        name : str

        max_concurrent : typing.Optional[int]

        rate_numerator : typing.Optional[int]

        rate_denominator : typing.Optional[int]

        rate_period : typing.Optional[RatePeriod]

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
            base_url="https://yourhost.com/path/to/api",
        )
        client.update_queue_queues_queue_name_put(
            queue_name="queue_name",
            name="name",
        )
        """
        _response = self._raw_client.update_queue_queues_queue_name_put(
            queue_name,
            name=name,
            max_concurrent=max_concurrent,
            rate_numerator=rate_numerator,
            rate_denominator=rate_denominator,
            rate_period=rate_period,
            request_options=request_options,
        )
        return _response.data

    def delete_queue_queues_queue_name_delete(
        self, queue_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Delete a queue and remove it from all roles. Returns 404 if the queue does not exist.

        Parameters
        ----------
        queue_name : str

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
            base_url="https://yourhost.com/path/to/api",
        )
        client.delete_queue_queues_queue_name_delete(
            queue_name="queue_name",
        )
        """
        _response = self._raw_client.delete_queue_queues_queue_name_delete(queue_name, request_options=request_options)
        return _response.data

    def get_dead_letter_queue_dead_letter_queue_get(
        self,
        *,
        queue: typing.Optional[str] = None,
        task_name: typing.Optional[str] = None,
        task_version: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Search the dead letter queue.

        Returns tasks that have exhausted retries or been permanently failed, optionally
        filtered by queue, task name, or version. Results include the task summary and
        the most recent error message.

        Parameters
        ----------
        queue : typing.Optional[str]
            Filter by queue name.

        task_name : typing.Optional[str]
            Filter by task name.

        task_version : typing.Optional[int]
            Filter by task version.

        limit : typing.Optional[int]
            Maximum number of entries to return.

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
            base_url="https://yourhost.com/path/to/api",
        )
        client.get_dead_letter_queue_dead_letter_queue_get()
        """
        _response = self._raw_client.get_dead_letter_queue_dead_letter_queue_get(
            queue=queue, task_name=task_name, task_version=task_version, limit=limit, request_options=request_options
        )
        return _response.data

    def remove_from_dlq_dead_letter_queue_delete(
        self, *, task_ids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Bulk remove tasks from the dead letter queue by task ID.

        Parameters
        ----------
        task_ids : typing.Sequence[str]
            List of task IDs to remove.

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
            base_url="https://yourhost.com/path/to/api",
        )
        client.remove_from_dlq_dead_letter_queue_delete(
            task_ids=["task_ids"],
        )
        """
        _response = self._raw_client.remove_from_dlq_dead_letter_queue_delete(
            task_ids=task_ids, request_options=request_options
        )
        return _response.data

    def get_dlq_task_history_dead_letter_queue_task_id_history_get(
        self, task_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Retrieve the full failure history for a dead-lettered task.

        Returns every recorded failure event for the task in chronological order,
        including the retry attempt number, timestamp, and error message for each failure.

        Parameters
        ----------
        task_id : str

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
            base_url="https://yourhost.com/path/to/api",
        )
        client.get_dlq_task_history_dead_letter_queue_task_id_history_get(
            task_id="task_id",
        )
        """
        _response = self._raw_client.get_dlq_task_history_dead_letter_queue_task_id_history_get(
            task_id, request_options=request_options
        )
        return _response.data

    def resubmit_from_dlq_dead_letter_queue_resubmit_post(
        self,
        *,
        task_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        queue: typing.Optional[str] = OMIT,
        task_name: typing.Optional[str] = OMIT,
        task_version: typing.Optional[int] = OMIT,
        reset_retry_count: typing.Optional[bool] = OMIT,
        limit: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Bulk resubmit tasks from the dead letter queue back into their active queues.

        Parameters
        ----------
        task_ids : typing.Optional[typing.Sequence[str]]
            Explicit list of task IDs to resubmit.

        queue : typing.Optional[str]
            Resubmit only tasks from this queue.

        task_name : typing.Optional[str]
            Resubmit only tasks with this name.

        task_version : typing.Optional[int]
            Resubmit only tasks with this version.

        reset_retry_count : typing.Optional[bool]
            Reset retry_attempt to 0 before resubmitting.

        limit : typing.Optional[int]
            Maximum number of tasks to resubmit (filter mode only).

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
            base_url="https://yourhost.com/path/to/api",
        )
        client.resubmit_from_dlq_dead_letter_queue_resubmit_post()
        """
        _response = self._raw_client.resubmit_from_dlq_dead_letter_queue_resubmit_post(
            task_ids=task_ids,
            queue=queue,
            task_name=task_name,
            task_version=task_version,
            reset_retry_count=reset_retry_count,
            limit=limit,
            request_options=request_options,
        )
        return _response.data

    def get_active_tasks_active_tasks_get(
        self, *, queue: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Retrieve tasks currently being executed (those with an active heartbeat record).

        Parameters
        ----------
        queue : typing.Optional[str]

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
            base_url="https://yourhost.com/path/to/api",
        )
        client.get_active_tasks_active_tasks_get()
        """
        _response = self._raw_client.get_active_tasks_active_tasks_get(queue=queue, request_options=request_options)
        return _response.data

    def get_scheduled_tasks_scheduled_tasks_get(
        self,
        *,
        queue: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        start: typing.Optional[bytes] = None,
        order_by: typing.Optional[PaginationOrder] = None,
        task_name: typing.Optional[str] = None,
        task_version: typing.Optional[int] = None,
        status: typing.Optional[TaskStatus] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Retrieve scheduled tasks filtered by queue, and optionally by task name or version.

        Parameters
        ----------
        queue : str

        limit : typing.Optional[int]

        offset : typing.Optional[int]

        start : typing.Optional[bytes]

        order_by : typing.Optional[PaginationOrder]

        task_name : typing.Optional[str]

        task_version : typing.Optional[int]

        status : typing.Optional[TaskStatus]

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
            base_url="https://yourhost.com/path/to/api",
        )
        client.get_scheduled_tasks_scheduled_tasks_get(
            queue="queue",
        )
        """
        _response = self._raw_client.get_scheduled_tasks_scheduled_tasks_get(
            queue=queue,
            limit=limit,
            offset=offset,
            start=start,
            order_by=order_by,
            task_name=task_name,
            task_version=task_version,
            status=status,
            request_options=request_options,
        )
        return _response.data

    def get_all_roles_roles_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Retrieve the list of all roles.

        Parameters
        ----------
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
            base_url="https://yourhost.com/path/to/api",
        )
        client.get_all_roles_roles_get()
        """
        _response = self._raw_client.get_all_roles_roles_get(request_options=request_options)
        return _response.data

    def create_role_roles_post(
        self, *, name: str, queues: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Create a new role with an initial set of queues. Returns 409 if the role already exists.

        Parameters
        ----------
        name : str
            Role name.

        queues : typing.Sequence[str]
            Queues assigned to this role.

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
            base_url="https://yourhost.com/path/to/api",
        )
        client.create_role_roles_post(
            name="name",
            queues=["queues"],
        )
        """
        _response = self._raw_client.create_role_roles_post(name=name, queues=queues, request_options=request_options)
        return _response.data

    def get_role_roles_role_name_get(
        self, role_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Retrieve the queues assigned to a specific role.

        Parameters
        ----------
        role_name : str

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
            base_url="https://yourhost.com/path/to/api",
        )
        client.get_role_roles_role_name_get(
            role_name="role_name",
        )
        """
        _response = self._raw_client.get_role_roles_role_name_get(role_name, request_options=request_options)
        return _response.data

    def update_role_roles_role_name_put(
        self, role_name: str, *, request: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Replace the queue list for a role. Returns 404 if the role does not exist.

        Parameters
        ----------
        role_name : str

        request : typing.Sequence[str]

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
            base_url="https://yourhost.com/path/to/api",
        )
        client.update_role_roles_role_name_put(
            role_name="role_name",
            request=["string"],
        )
        """
        _response = self._raw_client.update_role_roles_role_name_put(
            role_name, request=request, request_options=request_options
        )
        return _response.data

    def delete_role_roles_role_name_delete(
        self, role_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Delete a role. Queue configs are preserved. Returns 404 if the role does not exist.

        Parameters
        ----------
        role_name : str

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
            base_url="https://yourhost.com/path/to/api",
        )
        client.delete_role_roles_role_name_delete(
            role_name="role_name",
        )
        """
        _response = self._raw_client.delete_role_roles_role_name_delete(role_name, request_options=request_options)
        return _response.data

    def refresh_role_roles_role_name_refresh_post(
        self, role_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Bump the refresh tag for a role, causing workers to reload their queue list on the next poll.

        Parameters
        ----------
        role_name : str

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
            base_url="https://yourhost.com/path/to/api",
        )
        client.refresh_role_roles_role_name_refresh_post(
            role_name="role_name",
        )
        """
        _response = self._raw_client.refresh_role_roles_role_name_refresh_post(
            role_name, request_options=request_options
        )
        return _response.data

    def get_task_routing_task_routing_task_name_task_version_get(
        self, task_name: str, task_version: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Retrieve the routing configuration for a specific task type.

        Parameters
        ----------
        task_name : str

        task_version : int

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
            base_url="https://yourhost.com/path/to/api",
        )
        client.get_task_routing_task_routing_task_name_task_version_get(
            task_name="task_name",
            task_version=1,
        )
        """
        _response = self._raw_client.get_task_routing_task_routing_task_name_task_version_get(
            task_name, task_version, request_options=request_options
        )
        return _response.data

    def update_task_routing_task_routing_task_name_task_version_put(
        self,
        task_name_path_param: str,
        task_version_path_param: int,
        *,
        strategy: RoutingStrategy,
        queues: typing.Sequence[str],
        task_name: typing.Optional[str] = OMIT,
        task_version: typing.Optional[int] = OMIT,
        weights: typing.Optional[typing.Sequence[float]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Create or update the routing configuration for a task type. Path parameters override body values.

        Parameters
        ----------
        task_name_path_param : str

        task_version_path_param : int

        strategy : RoutingStrategy

        queues : typing.Sequence[str]

        task_name : typing.Optional[str]

        task_version : typing.Optional[int]

        weights : typing.Optional[typing.Sequence[float]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successful Response

        Examples
        --------
        from fern import FernApi, RoutingStrategy

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.update_task_routing_task_routing_task_name_task_version_put(
            task_name_path_param="task_name",
            task_version_path_param=1,
            strategy=RoutingStrategy.SINGLE,
            queues=["queues"],
        )
        """
        _response = self._raw_client.update_task_routing_task_routing_task_name_task_version_put(
            task_name_path_param,
            task_version_path_param,
            strategy=strategy,
            queues=queues,
            task_name=task_name,
            task_version=task_version,
            weights=weights,
            request_options=request_options,
        )
        return _response.data

    def delete_task_routing_task_routing_task_name_task_version_delete(
        self, task_name: str, task_version: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Remove the routing configuration for a task type. Returns 404 if it does not exist.

        Parameters
        ----------
        task_name : str

        task_version : int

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
            base_url="https://yourhost.com/path/to/api",
        )
        client.delete_task_routing_task_routing_task_name_task_version_delete(
            task_name="task_name",
            task_version=1,
        )
        """
        _response = self._raw_client.delete_task_routing_task_routing_task_name_task_version_delete(
            task_name, task_version, request_options=request_options
        )
        return _response.data

    def submit_dag_submit_dag_post(
        self,
        *,
        diagram: str,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Submit an ad-hoc DAG defined as a mermaid flowchart.

        Parses the diagram, assigns ULIDs to each node, initialises fan-in Redis
        sets, and enqueues all root tasks.  Returns the IDs of the submitted root
        tasks.

        Parameters
        ----------
        diagram : str
            Mermaid flowchart text describing the DAG.

        name : typing.Optional[str]
            Human-readable name for this DAG run. Defaults to the generated dag_run_id if omitted.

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
            base_url="https://yourhost.com/path/to/api",
        )
        client.submit_dag_submit_dag_post(
            diagram="diagram",
        )
        """
        _response = self._raw_client.submit_dag_submit_dag_post(
            diagram=diagram, name=name, request_options=request_options
        )
        return _response.data

    def list_cron_dags_cron_dags_get(
        self,
        *,
        offset: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        List all cron-scheduled DAG entries ordered by next run time.

        Parameters
        ----------
        offset : typing.Optional[int]

        limit : typing.Optional[int]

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
            base_url="https://yourhost.com/path/to/api",
        )
        client.list_cron_dags_cron_dags_get()
        """
        _response = self._raw_client.list_cron_dags_cron_dags_get(
            offset=offset, limit=limit, request_options=request_options
        )
        return _response.data

    def create_cron_dag_cron_dags_post(
        self,
        *,
        name: str,
        cron_expr: str,
        diagram: str,
        enabled: typing.Optional[bool] = OMIT,
        concurrency_policy: typing.Optional[ConcurrencyPolicy] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Create a new cron-scheduled DAG entry.

        Parameters
        ----------
        name : str
            Human-readable name for the cron entry.

        cron_expr : str
            Standard 5-field cron expression (e.g. '0 6 * * *').

        diagram : str
            Mermaid flowchart text describing the DAG.

        enabled : typing.Optional[bool]
            Whether the entry fires on schedule.

        concurrency_policy : typing.Optional[ConcurrencyPolicy]
            What to do when a new run fires while the previous one is still active.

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
            base_url="https://yourhost.com/path/to/api",
        )
        client.create_cron_dag_cron_dags_post(
            name="name",
            cron_expr="cron_expr",
            diagram="diagram",
        )
        """
        _response = self._raw_client.create_cron_dag_cron_dags_post(
            name=name,
            cron_expr=cron_expr,
            diagram=diagram,
            enabled=enabled,
            concurrency_policy=concurrency_policy,
            request_options=request_options,
        )
        return _response.data

    def get_cron_dag_cron_dags_cron_id_get(
        self, cron_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Retrieve a single cron-scheduled DAG entry by ID.

        Parameters
        ----------
        cron_id : str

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
            base_url="https://yourhost.com/path/to/api",
        )
        client.get_cron_dag_cron_dags_cron_id_get(
            cron_id="cron_id",
        )
        """
        _response = self._raw_client.get_cron_dag_cron_dags_cron_id_get(cron_id, request_options=request_options)
        return _response.data

    def update_cron_dag_cron_dags_cron_id_put(
        self,
        cron_id: str,
        *,
        name: str,
        cron_expr: str,
        diagram: str,
        enabled: typing.Optional[bool] = OMIT,
        concurrency_policy: typing.Optional[ConcurrencyPolicy] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Replace the diagram and settings for a cron-scheduled DAG entry.

        The entry ``id`` and ``created_at`` are preserved; the schedule is reset
        to the next occurrence of the (possibly updated) cron expression.

        Parameters
        ----------
        cron_id : str

        name : str
            Human-readable name for the cron entry.

        cron_expr : str
            Standard 5-field cron expression (e.g. '0 6 * * *').

        diagram : str
            Mermaid flowchart text describing the DAG.

        enabled : typing.Optional[bool]
            Whether the entry fires on schedule.

        concurrency_policy : typing.Optional[ConcurrencyPolicy]
            What to do when a new run fires while the previous one is still active.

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
            base_url="https://yourhost.com/path/to/api",
        )
        client.update_cron_dag_cron_dags_cron_id_put(
            cron_id="cron_id",
            name="name",
            cron_expr="cron_expr",
            diagram="diagram",
        )
        """
        _response = self._raw_client.update_cron_dag_cron_dags_cron_id_put(
            cron_id,
            name=name,
            cron_expr=cron_expr,
            diagram=diagram,
            enabled=enabled,
            concurrency_policy=concurrency_policy,
            request_options=request_options,
        )
        return _response.data

    def delete_cron_dag_cron_dags_cron_id_delete(
        self, cron_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Delete a cron-scheduled DAG entry. Returns 404 if not found.

        Parameters
        ----------
        cron_id : str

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
            base_url="https://yourhost.com/path/to/api",
        )
        client.delete_cron_dag_cron_dags_cron_id_delete(
            cron_id="cron_id",
        )
        """
        _response = self._raw_client.delete_cron_dag_cron_dags_cron_id_delete(cron_id, request_options=request_options)
        return _response.data

    def list_dags_dags_get(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        List all DAG runs ordered by submission time (oldest first).

        Parameters
        ----------
        limit : typing.Optional[int]

        offset : typing.Optional[int]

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
            base_url="https://yourhost.com/path/to/api",
        )
        client.list_dags_dags_get()
        """
        _response = self._raw_client.list_dags_dags_get(limit=limit, offset=offset, request_options=request_options)
        return _response.data

    def get_dag_dags_dag_run_id_get(
        self, dag_run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Get details of a single DAG run including the IDs of all tasks within it.

        Parameters
        ----------
        dag_run_id : str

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
            base_url="https://yourhost.com/path/to/api",
        )
        client.get_dag_dags_dag_run_id_get(
            dag_run_id="dag_run_id",
        )
        """
        _response = self._raw_client.get_dag_dags_dag_run_id_get(dag_run_id, request_options=request_options)
        return _response.data

    def cancel_dag_dags_dag_run_id_cancel_post(
        self,
        dag_run_id: str,
        *,
        verbose: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Cancel every non-terminal task in a DAG run.

        SCHEDULED/SUBMITTED tasks are cancelled immediately; STARTED tasks are signalled
        via a single DAG-wide pub/sub broadcast rather than one message per task. Pass
        ``?verbose=true`` for a per-task breakdown; the default response is a fixed-size
        aggregate summary regardless of run size.

        Parameters
        ----------
        dag_run_id : str

        verbose : typing.Optional[bool]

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
            base_url="https://yourhost.com/path/to/api",
        )
        client.cancel_dag_dags_dag_run_id_cancel_post(
            dag_run_id="dag_run_id",
        )
        """
        _response = self._raw_client.cancel_dag_dags_dag_run_id_cancel_post(
            dag_run_id, verbose=verbose, request_options=request_options
        )
        return _response.data

    def check_dag_resumable_dags_dag_run_id_resume_check_get(
        self, dag_run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Read-only check for whether a DAG run can currently be resumed.

        No side effects -- safe to poll for driving a "Resume" button's enabled state.

        Parameters
        ----------
        dag_run_id : str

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
            base_url="https://yourhost.com/path/to/api",
        )
        client.check_dag_resumable_dags_dag_run_id_resume_check_get(
            dag_run_id="dag_run_id",
        )
        """
        _response = self._raw_client.check_dag_resumable_dags_dag_run_id_resume_check_get(
            dag_run_id, request_options=request_options
        )
        return _response.data

    def resume_dag_dags_dag_run_id_resume_post(
        self, dag_run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Retry every FAILED/STALLED/CANCELLED/DROPPED task in a DAG run from its stored parameters.

        Requires the run's task history, DAG run index, and (if the run uses fan-in)
        fan-in tracking to not have been expunged by Cleaner age-based cleanup or fan-in
        TTL expiry -- see GET /dags/{dag_run_id}/resume-check and
        docs/dag-resume-design.md for what each unresumable reason means.

        Parameters
        ----------
        dag_run_id : str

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
            base_url="https://yourhost.com/path/to/api",
        )
        client.resume_dag_dags_dag_run_id_resume_post(
            dag_run_id="dag_run_id",
        )
        """
        _response = self._raw_client.resume_dag_dags_dag_run_id_resume_post(dag_run_id, request_options=request_options)
        return _response.data


def _make_default_async_client(
    timeout: typing.Optional[float],
    follow_redirects: typing.Optional[bool],
) -> httpx.AsyncClient:
    try:
        import httpx_aiohttp
    except ImportError:
        pass
    else:
        if follow_redirects is not None:
            return httpx_aiohttp.HttpxAiohttpClient(timeout=timeout, follow_redirects=follow_redirects)
        return httpx_aiohttp.HttpxAiohttpClient(timeout=timeout)

    if follow_redirects is not None:
        return httpx.AsyncClient(timeout=timeout, follow_redirects=follow_redirects)
    return httpx.AsyncClient(timeout=timeout)


class AsyncFernApi:
    """
    Use this class to access the different functions within the SDK. You can instantiate any number of clients with different configuration that will propagate to these functions.

    Parameters
    ----------
    base_url : str
        The base url to use for requests from the client.

    headers : typing.Optional[typing.Dict[str, str]]
        Additional headers to send with every request.

    timeout : typing.Optional[float]
        The timeout to be used, in seconds, for requests. By default the timeout is 60 seconds, unless a custom httpx client is used, in which case this default is not enforced.

    max_retries : typing.Optional[int]
        The default maximum number of retries for failed requests. Defaults to 2. Per-request `max_retries` in `request_options` takes precedence over this value.

    stream_reconnection_enabled : typing.Optional[bool]
        Whether to automatically reconnect on stream disconnection for resumable streaming endpoints. Defaults to True. Per-request `stream_reconnection_enabled` in `request_options` takes precedence over this value.

    max_stream_reconnection_attempts : typing.Optional[int]
        The maximum number of reconnection attempts for resumable streaming endpoints. Defaults to no limit. Per-request `max_stream_reconnection_attempts` in `request_options` takes precedence over this value.

    follow_redirects : typing.Optional[bool]
        Whether the default httpx client follows redirects or not, this is irrelevant if a custom httpx client is passed in.

    httpx_client : typing.Optional[httpx.AsyncClient]
        The httpx client to use for making requests, a preconfigured client is used by default, however this is useful should you want to pass in any custom httpx configuration.

    logging : typing.Optional[typing.Union[LogConfig, Logger]]
        Configure logging for the SDK. Accepts a LogConfig dict with 'level' (debug/info/warn/error), 'logger' (custom logger implementation), and 'silent' (boolean, defaults to True) fields. You can also pass a pre-configured Logger instance.

    Examples
    --------
    from fern import AsyncFernApi

    client = AsyncFernApi(
        base_url="https://yourhost.com/path/to/api",
    )
    """

    def __init__(
        self,
        *,
        base_url: str,
        headers: typing.Optional[typing.Dict[str, str]] = None,
        timeout: typing.Optional[float] = None,
        max_retries: typing.Optional[int] = None,
        stream_reconnection_enabled: typing.Optional[bool] = None,
        max_stream_reconnection_attempts: typing.Optional[int] = None,
        follow_redirects: typing.Optional[bool] = True,
        httpx_client: typing.Optional[httpx.AsyncClient] = None,
        logging: typing.Optional[typing.Union[LogConfig, Logger]] = None,
    ):
        _defaulted_timeout = timeout if timeout is not None else 60 if httpx_client is None else None
        _defaulted_max_retries = max_retries if max_retries is not None else 2
        self._client_wrapper = AsyncClientWrapper(
            base_url=base_url,
            headers=headers,
            httpx_client=httpx_client
            if httpx_client is not None
            else _make_default_async_client(timeout=_defaulted_timeout, follow_redirects=follow_redirects),
            timeout=_defaulted_timeout,
            max_retries=_defaulted_max_retries,
            stream_reconnection_enabled=stream_reconnection_enabled,
            max_stream_reconnection_attempts=max_stream_reconnection_attempts,
            logging=logging,
        )
        self._raw_client = AsyncRawFernApi(client_wrapper=self._client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawFernApi:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFernApi
        """
        return self._raw_client

    async def read_root_get(self, *, request_options: typing.Optional[RequestOptions] = None) -> RootResponse:
        """
        Serve the index page.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RootResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.read_root_get()


        asyncio.run(main())
        """
        _response = await self._raw_client.read_root_get(request_options=request_options)
        return _response.data

    async def submit_task_submit_task_post(
        self,
        *,
        id: bytes,
        name: str,
        queue: typing.Optional[str] = OMIT,
        version: typing.Optional[int] = OMIT,
        parameters: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        results: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        errors: typing.Optional[typing.Sequence[str]] = OMIT,
        retry_attempt: typing.Optional[int] = OMIT,
        status: typing.Optional[TaskStatus] = OMIT,
        submitted_at: typing.Optional[dt.datetime] = OMIT,
        retried_at: typing.Optional[dt.datetime] = OMIT,
        started_at: typing.Optional[dt.datetime] = OMIT,
        heartbeat_at: typing.Optional[dt.datetime] = OMIT,
        completed_at: typing.Optional[dt.datetime] = OMIT,
        task_config: typing.Optional[TaskConfig] = OMIT,
        dag_callbacks: typing.Optional[typing.Sequence[TaskDagCallbacksItem]] = OMIT,
        parent_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        cron_id: typing.Optional[bytes] = OMIT,
        dag_run_id: typing.Optional[bytes] = OMIT,
        dag_run_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Handle task submission.

        Parameters
        ----------
        id : bytes

        name : str

        queue : typing.Optional[str]

        version : typing.Optional[int]

        parameters : typing.Optional[typing.Dict[str, typing.Any]]

        results : typing.Optional[typing.Dict[str, typing.Any]]

        errors : typing.Optional[typing.Sequence[str]]

        retry_attempt : typing.Optional[int]

        status : typing.Optional[TaskStatus]

        submitted_at : typing.Optional[dt.datetime]

        retried_at : typing.Optional[dt.datetime]

        started_at : typing.Optional[dt.datetime]

        heartbeat_at : typing.Optional[dt.datetime]

        completed_at : typing.Optional[dt.datetime]

        task_config : typing.Optional[TaskConfig]

        dag_callbacks : typing.Optional[typing.Sequence[TaskDagCallbacksItem]]

        parent_ids : typing.Optional[typing.Sequence[str]]

        cron_id : typing.Optional[bytes]

        dag_run_id : typing.Optional[bytes]

        dag_run_name : typing.Optional[str]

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.submit_task_submit_task_post(
                id="id",
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.submit_task_submit_task_post(
            id=id,
            name=name,
            queue=queue,
            version=version,
            parameters=parameters,
            results=results,
            errors=errors,
            retry_attempt=retry_attempt,
            status=status,
            submitted_at=submitted_at,
            retried_at=retried_at,
            started_at=started_at,
            heartbeat_at=heartbeat_at,
            completed_at=completed_at,
            task_config=task_config,
            dag_callbacks=dag_callbacks,
            parent_ids=parent_ids,
            cron_id=cron_id,
            dag_run_id=dag_run_id,
            dag_run_name=dag_run_name,
            request_options=request_options,
        )
        return _response.data

    async def schedule_task_schedule_task_post(
        self, *, task: Task, run_at: dt.datetime, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Schedule a task to run at a specific UTC datetime.

        Parameters
        ----------
        task : Task

        run_at : dt.datetime
            UTC datetime when the task should be executed.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successful Response

        Examples
        --------
        import asyncio
        import datetime

        from fern import AsyncFernApi, Task

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.schedule_task_schedule_task_post(
                task=Task(
                    id="id",
                    name="name",
                ),
                run_at=datetime.datetime.fromisoformat(
                    "2024-01-15 09:30:00+00:00",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.schedule_task_schedule_task_post(
            task=task, run_at=run_at, request_options=request_options
        )
        return _response.data

    async def get_task_status_task_status_task_id_get(
        self, task_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Retrieve the status of a specific task.

        If the task is the root of a DAG (has ``dag_callbacks``), the response
        includes a ``dag_diagram`` field containing a mermaid flowchart of the
        full DAG structure rooted at this task.

        Parameters
        ----------
        task_id : str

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.get_task_status_task_status_task_id_get(
                task_id="task_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_task_status_task_status_task_id_get(
            task_id, request_options=request_options
        )
        return _response.data

    async def cancel_task_task_task_id_cancel_post(
        self, task_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Cancel a running task by publishing to its cancellation channel.

        Parameters
        ----------
        task_id : str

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.cancel_task_task_task_id_cancel_post(
                task_id="task_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.cancel_task_task_task_id_cancel_post(
            task_id, request_options=request_options
        )
        return _response.data

    async def cancel_tasks_tasks_cancel_post(
        self, *, task_ids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Cancel multiple tasks by publishing to each task's cancellation channel.

        Parameters
        ----------
        task_ids : typing.Sequence[str]
            List of task IDs to cancel.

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.cancel_tasks_tasks_cancel_post(
                task_ids=["task_ids"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.cancel_tasks_tasks_cancel_post(
            task_ids=task_ids, request_options=request_options
        )
        return _response.data

    async def get_task_list_task_list_get(
        self,
        *,
        queue: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        start: typing.Optional[bytes] = None,
        order_by: typing.Optional[PaginationOrder] = None,
        task_name: typing.Optional[str] = None,
        task_version: typing.Optional[int] = None,
        status: typing.Optional[TaskStatus] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Retrieve the list of all tasks.

        Parameters
        ----------
        queue : str

        limit : typing.Optional[int]

        offset : typing.Optional[int]

        start : typing.Optional[bytes]

        order_by : typing.Optional[PaginationOrder]

        task_name : typing.Optional[str]

        task_version : typing.Optional[int]

        status : typing.Optional[TaskStatus]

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.get_task_list_task_list_get(
                queue="queue",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_task_list_task_list_get(
            queue=queue,
            limit=limit,
            offset=offset,
            start=start,
            order_by=order_by,
            task_name=task_name,
            task_version=task_version,
            status=status,
            request_options=request_options,
        )
        return _response.data

    async def get_queues_queues_role_get(
        self, role: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Retrieve the list of all queues for a given role.

        Parameters
        ----------
        role : str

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.get_queues_queues_role_get(
                role="role",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_queues_queues_role_get(role, request_options=request_options)
        return _response.data

    async def set_queues_queues_role_post(
        self, role: str, *, request: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Set the list of all queues for a given role.

        Parameters
        ----------
        role : str

        request : typing.Sequence[str]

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.set_queues_queues_role_post(
                role="role",
                request=["string"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_queues_queues_role_post(
            role, request=request, request_options=request_options
        )
        return _response.data

    async def get_all_queues_queues_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Retrieve the list of all queues.

        Parameters
        ----------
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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.get_all_queues_queues_get()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_queues_queues_get(request_options=request_options)
        return _response.data

    async def create_queue_queues_post(
        self,
        *,
        name: str,
        max_concurrent: typing.Optional[int] = OMIT,
        rate_numerator: typing.Optional[int] = OMIT,
        rate_denominator: typing.Optional[int] = OMIT,
        rate_period: typing.Optional[RatePeriod] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Create a new queue with its configuration. Returns 409 if the queue already exists.

        Parameters
        ----------
        name : str

        max_concurrent : typing.Optional[int]

        rate_numerator : typing.Optional[int]

        rate_denominator : typing.Optional[int]

        rate_period : typing.Optional[RatePeriod]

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.create_queue_queues_post(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_queue_queues_post(
            name=name,
            max_concurrent=max_concurrent,
            rate_numerator=rate_numerator,
            rate_denominator=rate_denominator,
            rate_period=rate_period,
            request_options=request_options,
        )
        return _response.data

    async def get_queue_config_queues_queue_name_config_get(
        self, queue_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Retrieve the configuration for a specific queue.

        Parameters
        ----------
        queue_name : str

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.get_queue_config_queues_queue_name_config_get(
                queue_name="queue_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_queue_config_queues_queue_name_config_get(
            queue_name, request_options=request_options
        )
        return _response.data

    async def update_queue_queues_queue_name_put(
        self,
        queue_name: str,
        *,
        name: str,
        max_concurrent: typing.Optional[int] = OMIT,
        rate_numerator: typing.Optional[int] = OMIT,
        rate_denominator: typing.Optional[int] = OMIT,
        rate_period: typing.Optional[RatePeriod] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Create or update the configuration for a queue. The name in the body is ignored; the path name is used.

        Parameters
        ----------
        queue_name : str

        name : str

        max_concurrent : typing.Optional[int]

        rate_numerator : typing.Optional[int]

        rate_denominator : typing.Optional[int]

        rate_period : typing.Optional[RatePeriod]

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.update_queue_queues_queue_name_put(
                queue_name="queue_name",
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_queue_queues_queue_name_put(
            queue_name,
            name=name,
            max_concurrent=max_concurrent,
            rate_numerator=rate_numerator,
            rate_denominator=rate_denominator,
            rate_period=rate_period,
            request_options=request_options,
        )
        return _response.data

    async def delete_queue_queues_queue_name_delete(
        self, queue_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Delete a queue and remove it from all roles. Returns 404 if the queue does not exist.

        Parameters
        ----------
        queue_name : str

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.delete_queue_queues_queue_name_delete(
                queue_name="queue_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_queue_queues_queue_name_delete(
            queue_name, request_options=request_options
        )
        return _response.data

    async def get_dead_letter_queue_dead_letter_queue_get(
        self,
        *,
        queue: typing.Optional[str] = None,
        task_name: typing.Optional[str] = None,
        task_version: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Search the dead letter queue.

        Returns tasks that have exhausted retries or been permanently failed, optionally
        filtered by queue, task name, or version. Results include the task summary and
        the most recent error message.

        Parameters
        ----------
        queue : typing.Optional[str]
            Filter by queue name.

        task_name : typing.Optional[str]
            Filter by task name.

        task_version : typing.Optional[int]
            Filter by task version.

        limit : typing.Optional[int]
            Maximum number of entries to return.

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.get_dead_letter_queue_dead_letter_queue_get()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_dead_letter_queue_dead_letter_queue_get(
            queue=queue, task_name=task_name, task_version=task_version, limit=limit, request_options=request_options
        )
        return _response.data

    async def remove_from_dlq_dead_letter_queue_delete(
        self, *, task_ids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Bulk remove tasks from the dead letter queue by task ID.

        Parameters
        ----------
        task_ids : typing.Sequence[str]
            List of task IDs to remove.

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.remove_from_dlq_dead_letter_queue_delete(
                task_ids=["task_ids"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_from_dlq_dead_letter_queue_delete(
            task_ids=task_ids, request_options=request_options
        )
        return _response.data

    async def get_dlq_task_history_dead_letter_queue_task_id_history_get(
        self, task_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Retrieve the full failure history for a dead-lettered task.

        Returns every recorded failure event for the task in chronological order,
        including the retry attempt number, timestamp, and error message for each failure.

        Parameters
        ----------
        task_id : str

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.get_dlq_task_history_dead_letter_queue_task_id_history_get(
                task_id="task_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_dlq_task_history_dead_letter_queue_task_id_history_get(
            task_id, request_options=request_options
        )
        return _response.data

    async def resubmit_from_dlq_dead_letter_queue_resubmit_post(
        self,
        *,
        task_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        queue: typing.Optional[str] = OMIT,
        task_name: typing.Optional[str] = OMIT,
        task_version: typing.Optional[int] = OMIT,
        reset_retry_count: typing.Optional[bool] = OMIT,
        limit: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Bulk resubmit tasks from the dead letter queue back into their active queues.

        Parameters
        ----------
        task_ids : typing.Optional[typing.Sequence[str]]
            Explicit list of task IDs to resubmit.

        queue : typing.Optional[str]
            Resubmit only tasks from this queue.

        task_name : typing.Optional[str]
            Resubmit only tasks with this name.

        task_version : typing.Optional[int]
            Resubmit only tasks with this version.

        reset_retry_count : typing.Optional[bool]
            Reset retry_attempt to 0 before resubmitting.

        limit : typing.Optional[int]
            Maximum number of tasks to resubmit (filter mode only).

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.resubmit_from_dlq_dead_letter_queue_resubmit_post()


        asyncio.run(main())
        """
        _response = await self._raw_client.resubmit_from_dlq_dead_letter_queue_resubmit_post(
            task_ids=task_ids,
            queue=queue,
            task_name=task_name,
            task_version=task_version,
            reset_retry_count=reset_retry_count,
            limit=limit,
            request_options=request_options,
        )
        return _response.data

    async def get_active_tasks_active_tasks_get(
        self, *, queue: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Retrieve tasks currently being executed (those with an active heartbeat record).

        Parameters
        ----------
        queue : typing.Optional[str]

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.get_active_tasks_active_tasks_get()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_active_tasks_active_tasks_get(
            queue=queue, request_options=request_options
        )
        return _response.data

    async def get_scheduled_tasks_scheduled_tasks_get(
        self,
        *,
        queue: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        start: typing.Optional[bytes] = None,
        order_by: typing.Optional[PaginationOrder] = None,
        task_name: typing.Optional[str] = None,
        task_version: typing.Optional[int] = None,
        status: typing.Optional[TaskStatus] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Retrieve scheduled tasks filtered by queue, and optionally by task name or version.

        Parameters
        ----------
        queue : str

        limit : typing.Optional[int]

        offset : typing.Optional[int]

        start : typing.Optional[bytes]

        order_by : typing.Optional[PaginationOrder]

        task_name : typing.Optional[str]

        task_version : typing.Optional[int]

        status : typing.Optional[TaskStatus]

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.get_scheduled_tasks_scheduled_tasks_get(
                queue="queue",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_scheduled_tasks_scheduled_tasks_get(
            queue=queue,
            limit=limit,
            offset=offset,
            start=start,
            order_by=order_by,
            task_name=task_name,
            task_version=task_version,
            status=status,
            request_options=request_options,
        )
        return _response.data

    async def get_all_roles_roles_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Retrieve the list of all roles.

        Parameters
        ----------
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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.get_all_roles_roles_get()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_roles_roles_get(request_options=request_options)
        return _response.data

    async def create_role_roles_post(
        self, *, name: str, queues: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Create a new role with an initial set of queues. Returns 409 if the role already exists.

        Parameters
        ----------
        name : str
            Role name.

        queues : typing.Sequence[str]
            Queues assigned to this role.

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.create_role_roles_post(
                name="name",
                queues=["queues"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_role_roles_post(
            name=name, queues=queues, request_options=request_options
        )
        return _response.data

    async def get_role_roles_role_name_get(
        self, role_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Retrieve the queues assigned to a specific role.

        Parameters
        ----------
        role_name : str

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.get_role_roles_role_name_get(
                role_name="role_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_role_roles_role_name_get(role_name, request_options=request_options)
        return _response.data

    async def update_role_roles_role_name_put(
        self, role_name: str, *, request: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Replace the queue list for a role. Returns 404 if the role does not exist.

        Parameters
        ----------
        role_name : str

        request : typing.Sequence[str]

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.update_role_roles_role_name_put(
                role_name="role_name",
                request=["string"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_role_roles_role_name_put(
            role_name, request=request, request_options=request_options
        )
        return _response.data

    async def delete_role_roles_role_name_delete(
        self, role_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Delete a role. Queue configs are preserved. Returns 404 if the role does not exist.

        Parameters
        ----------
        role_name : str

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.delete_role_roles_role_name_delete(
                role_name="role_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_role_roles_role_name_delete(
            role_name, request_options=request_options
        )
        return _response.data

    async def refresh_role_roles_role_name_refresh_post(
        self, role_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Bump the refresh tag for a role, causing workers to reload their queue list on the next poll.

        Parameters
        ----------
        role_name : str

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.refresh_role_roles_role_name_refresh_post(
                role_name="role_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.refresh_role_roles_role_name_refresh_post(
            role_name, request_options=request_options
        )
        return _response.data

    async def get_task_routing_task_routing_task_name_task_version_get(
        self, task_name: str, task_version: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Retrieve the routing configuration for a specific task type.

        Parameters
        ----------
        task_name : str

        task_version : int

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.get_task_routing_task_routing_task_name_task_version_get(
                task_name="task_name",
                task_version=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_task_routing_task_routing_task_name_task_version_get(
            task_name, task_version, request_options=request_options
        )
        return _response.data

    async def update_task_routing_task_routing_task_name_task_version_put(
        self,
        task_name_path_param: str,
        task_version_path_param: int,
        *,
        strategy: RoutingStrategy,
        queues: typing.Sequence[str],
        task_name: typing.Optional[str] = OMIT,
        task_version: typing.Optional[int] = OMIT,
        weights: typing.Optional[typing.Sequence[float]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Create or update the routing configuration for a task type. Path parameters override body values.

        Parameters
        ----------
        task_name_path_param : str

        task_version_path_param : int

        strategy : RoutingStrategy

        queues : typing.Sequence[str]

        task_name : typing.Optional[str]

        task_version : typing.Optional[int]

        weights : typing.Optional[typing.Sequence[float]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, RoutingStrategy

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.update_task_routing_task_routing_task_name_task_version_put(
                task_name_path_param="task_name",
                task_version_path_param=1,
                strategy=RoutingStrategy.SINGLE,
                queues=["queues"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_task_routing_task_routing_task_name_task_version_put(
            task_name_path_param,
            task_version_path_param,
            strategy=strategy,
            queues=queues,
            task_name=task_name,
            task_version=task_version,
            weights=weights,
            request_options=request_options,
        )
        return _response.data

    async def delete_task_routing_task_routing_task_name_task_version_delete(
        self, task_name: str, task_version: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Remove the routing configuration for a task type. Returns 404 if it does not exist.

        Parameters
        ----------
        task_name : str

        task_version : int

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.delete_task_routing_task_routing_task_name_task_version_delete(
                task_name="task_name",
                task_version=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_task_routing_task_routing_task_name_task_version_delete(
            task_name, task_version, request_options=request_options
        )
        return _response.data

    async def submit_dag_submit_dag_post(
        self,
        *,
        diagram: str,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Submit an ad-hoc DAG defined as a mermaid flowchart.

        Parses the diagram, assigns ULIDs to each node, initialises fan-in Redis
        sets, and enqueues all root tasks.  Returns the IDs of the submitted root
        tasks.

        Parameters
        ----------
        diagram : str
            Mermaid flowchart text describing the DAG.

        name : typing.Optional[str]
            Human-readable name for this DAG run. Defaults to the generated dag_run_id if omitted.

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.submit_dag_submit_dag_post(
                diagram="diagram",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.submit_dag_submit_dag_post(
            diagram=diagram, name=name, request_options=request_options
        )
        return _response.data

    async def list_cron_dags_cron_dags_get(
        self,
        *,
        offset: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        List all cron-scheduled DAG entries ordered by next run time.

        Parameters
        ----------
        offset : typing.Optional[int]

        limit : typing.Optional[int]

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.list_cron_dags_cron_dags_get()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_cron_dags_cron_dags_get(
            offset=offset, limit=limit, request_options=request_options
        )
        return _response.data

    async def create_cron_dag_cron_dags_post(
        self,
        *,
        name: str,
        cron_expr: str,
        diagram: str,
        enabled: typing.Optional[bool] = OMIT,
        concurrency_policy: typing.Optional[ConcurrencyPolicy] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Create a new cron-scheduled DAG entry.

        Parameters
        ----------
        name : str
            Human-readable name for the cron entry.

        cron_expr : str
            Standard 5-field cron expression (e.g. '0 6 * * *').

        diagram : str
            Mermaid flowchart text describing the DAG.

        enabled : typing.Optional[bool]
            Whether the entry fires on schedule.

        concurrency_policy : typing.Optional[ConcurrencyPolicy]
            What to do when a new run fires while the previous one is still active.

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.create_cron_dag_cron_dags_post(
                name="name",
                cron_expr="cron_expr",
                diagram="diagram",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_cron_dag_cron_dags_post(
            name=name,
            cron_expr=cron_expr,
            diagram=diagram,
            enabled=enabled,
            concurrency_policy=concurrency_policy,
            request_options=request_options,
        )
        return _response.data

    async def get_cron_dag_cron_dags_cron_id_get(
        self, cron_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Retrieve a single cron-scheduled DAG entry by ID.

        Parameters
        ----------
        cron_id : str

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.get_cron_dag_cron_dags_cron_id_get(
                cron_id="cron_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_cron_dag_cron_dags_cron_id_get(cron_id, request_options=request_options)
        return _response.data

    async def update_cron_dag_cron_dags_cron_id_put(
        self,
        cron_id: str,
        *,
        name: str,
        cron_expr: str,
        diagram: str,
        enabled: typing.Optional[bool] = OMIT,
        concurrency_policy: typing.Optional[ConcurrencyPolicy] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Replace the diagram and settings for a cron-scheduled DAG entry.

        The entry ``id`` and ``created_at`` are preserved; the schedule is reset
        to the next occurrence of the (possibly updated) cron expression.

        Parameters
        ----------
        cron_id : str

        name : str
            Human-readable name for the cron entry.

        cron_expr : str
            Standard 5-field cron expression (e.g. '0 6 * * *').

        diagram : str
            Mermaid flowchart text describing the DAG.

        enabled : typing.Optional[bool]
            Whether the entry fires on schedule.

        concurrency_policy : typing.Optional[ConcurrencyPolicy]
            What to do when a new run fires while the previous one is still active.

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.update_cron_dag_cron_dags_cron_id_put(
                cron_id="cron_id",
                name="name",
                cron_expr="cron_expr",
                diagram="diagram",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_cron_dag_cron_dags_cron_id_put(
            cron_id,
            name=name,
            cron_expr=cron_expr,
            diagram=diagram,
            enabled=enabled,
            concurrency_policy=concurrency_policy,
            request_options=request_options,
        )
        return _response.data

    async def delete_cron_dag_cron_dags_cron_id_delete(
        self, cron_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Delete a cron-scheduled DAG entry. Returns 404 if not found.

        Parameters
        ----------
        cron_id : str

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.delete_cron_dag_cron_dags_cron_id_delete(
                cron_id="cron_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_cron_dag_cron_dags_cron_id_delete(
            cron_id, request_options=request_options
        )
        return _response.data

    async def list_dags_dags_get(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        List all DAG runs ordered by submission time (oldest first).

        Parameters
        ----------
        limit : typing.Optional[int]

        offset : typing.Optional[int]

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.list_dags_dags_get()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_dags_dags_get(
            limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    async def get_dag_dags_dag_run_id_get(
        self, dag_run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Get details of a single DAG run including the IDs of all tasks within it.

        Parameters
        ----------
        dag_run_id : str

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.get_dag_dags_dag_run_id_get(
                dag_run_id="dag_run_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_dag_dags_dag_run_id_get(dag_run_id, request_options=request_options)
        return _response.data

    async def cancel_dag_dags_dag_run_id_cancel_post(
        self,
        dag_run_id: str,
        *,
        verbose: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Cancel every non-terminal task in a DAG run.

        SCHEDULED/SUBMITTED tasks are cancelled immediately; STARTED tasks are signalled
        via a single DAG-wide pub/sub broadcast rather than one message per task. Pass
        ``?verbose=true`` for a per-task breakdown; the default response is a fixed-size
        aggregate summary regardless of run size.

        Parameters
        ----------
        dag_run_id : str

        verbose : typing.Optional[bool]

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.cancel_dag_dags_dag_run_id_cancel_post(
                dag_run_id="dag_run_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.cancel_dag_dags_dag_run_id_cancel_post(
            dag_run_id, verbose=verbose, request_options=request_options
        )
        return _response.data

    async def check_dag_resumable_dags_dag_run_id_resume_check_get(
        self, dag_run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Read-only check for whether a DAG run can currently be resumed.

        No side effects -- safe to poll for driving a "Resume" button's enabled state.

        Parameters
        ----------
        dag_run_id : str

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.check_dag_resumable_dags_dag_run_id_resume_check_get(
                dag_run_id="dag_run_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.check_dag_resumable_dags_dag_run_id_resume_check_get(
            dag_run_id, request_options=request_options
        )
        return _response.data

    async def resume_dag_dags_dag_run_id_resume_post(
        self, dag_run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Retry every FAILED/STALLED/CANCELLED/DROPPED task in a DAG run from its stored parameters.

        Requires the run's task history, DAG run index, and (if the run uses fan-in)
        fan-in tracking to not have been expunged by Cleaner age-based cleanup or fan-in
        TTL expiry -- see GET /dags/{dag_run_id}/resume-check and
        docs/dag-resume-design.md for what each unresumable reason means.

        Parameters
        ----------
        dag_run_id : str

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.resume_dag_dags_dag_run_id_resume_post(
                dag_run_id="dag_run_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.resume_dag_dags_dag_run_id_resume_post(
            dag_run_id, request_options=request_options
        )
        return _response.data



import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.htc_job import HtcJob
from ..types.htc_job_submit_request import HtcJobSubmitRequest
from ..types.rescale_job_status import RescaleJobStatus
from ..types.view_type import ViewType
from .raw_client import AsyncRawJobResourceClient, RawJobResourceClient
from .types.get_htc_projects_project_id_tasks_task_id_jobs_job_id_events_response import (
    GetHtcProjectsProjectIdTasksTaskIdJobsJobIdEventsResponse,
)
from .types.get_htc_projects_project_id_tasks_task_id_jobs_job_id_logs_request_sort import (
    GetHtcProjectsProjectIdTasksTaskIdJobsJobIdLogsRequestSort,
)
from .types.get_htc_projects_project_id_tasks_task_id_jobs_job_id_logs_response import (
    GetHtcProjectsProjectIdTasksTaskIdJobsJobIdLogsResponse,
)
from .types.get_htc_projects_project_id_tasks_task_id_jobs_response import (
    GetHtcProjectsProjectIdTasksTaskIdJobsResponse,
)


OMIT = typing.cast(typing.Any, ...)


class JobResourceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawJobResourceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawJobResourceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawJobResourceClient
        """
        return self._raw_client

    def get_all_jobs_for_a_task(
        self,
        project_id: str,
        task_id: str,
        *,
        group: typing.Optional[str] = None,
        job_id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        page_index: typing.Optional[str] = None,
        page_size: typing.Optional[int] = None,
        status: typing.Optional[RescaleJobStatus] = None,
        view_type: typing.Optional[ViewType] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetHtcProjectsProjectIdTasksTaskIdJobsResponse:
        """
        This endpoint will get all jobs for a task

        Parameters
        ----------
        project_id : str

        task_id : str

        group : typing.Optional[str]

        job_id : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        page_index : typing.Optional[str]

        page_size : typing.Optional[int]

        status : typing.Optional[RescaleJobStatus]

        view_type : typing.Optional[ViewType]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetHtcProjectsProjectIdTasksTaskIdJobsResponse
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.job_resource.get_all_jobs_for_a_task(
            project_id="projectId",
            task_id="taskId",
        )
        """
        _response = self._raw_client.get_all_jobs_for_a_task(
            project_id,
            task_id,
            group=group,
            job_id=job_id,
            page_index=page_index,
            page_size=page_size,
            status=status,
            view_type=view_type,
            request_options=request_options,
        )
        return _response.data

    def submit_jobs(
        self,
        project_id: str,
        task_id: str,
        *,
        request: typing.Sequence[HtcJobSubmitRequest],
        group: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[HtcJobSubmitRequest]:
        """
        This endpoint will submit a batch of jobs for a task

        Parameters
        ----------
        project_id : str

        task_id : str

        request : typing.Sequence[HtcJobSubmitRequest]

        group : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[HtcJobSubmitRequest]
            Ok

        Examples
        --------
        from fern import FernApi, HtcJobDefinition, HtcJobSubmitRequest

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.job_resource.submit_jobs(
            project_id="projectId",
            task_id="taskId",
            request=[
                HtcJobSubmitRequest(
                    htc_job_definition=HtcJobDefinition(
                        image_name="my-image",
                    ),
                )
            ],
        )
        """
        _response = self._raw_client.submit_jobs(
            project_id, task_id, request=request, group=group, request_options=request_options
        )
        return _response.data

    def cancel_jobs(
        self,
        project_id: str,
        task_id: str,
        *,
        group: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        This endpoint will attempt to cancel submitted jobs.

        Note a 200 response status code does not mean all jobs were cancelled.

        Parameters
        ----------
        project_id : str

        task_id : str

        group : typing.Optional[str]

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
        client.job_resource.cancel_jobs(
            project_id="projectId",
            task_id="taskId",
        )
        """
        _response = self._raw_client.cancel_jobs(project_id, task_id, group=group, request_options=request_options)
        return _response.data

    def get_job(
        self, project_id: str, task_id: str, job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HtcJob:
        """
        This endpoint will get a job by id

        Parameters
        ----------
        project_id : str

        task_id : str

        job_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HtcJob
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.job_resource.get_job(
            project_id="projectId",
            task_id="taskId",
            job_id="jobId",
        )
        """
        _response = self._raw_client.get_job(project_id, task_id, job_id, request_options=request_options)
        return _response.data

    def get_job_events(
        self,
        project_id: str,
        task_id: str,
        job_id: str,
        *,
        page_index: typing.Optional[str] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetHtcProjectsProjectIdTasksTaskIdJobsJobIdEventsResponse:
        """
        This endpoint will get events for a job

        Parameters
        ----------
        project_id : str

        task_id : str

        job_id : str

        page_index : typing.Optional[str]

        page_size : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetHtcProjectsProjectIdTasksTaskIdJobsJobIdEventsResponse
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.job_resource.get_job_events(
            project_id="projectId",
            task_id="taskId",
            job_id="jobId",
        )
        """
        _response = self._raw_client.get_job_events(
            project_id, task_id, job_id, page_index=page_index, page_size=page_size, request_options=request_options
        )
        return _response.data

    def get_job_logs(
        self,
        project_id: str,
        task_id: str,
        job_id: str,
        *,
        page_index: typing.Optional[str] = None,
        page_size: typing.Optional[int] = None,
        sort: typing.Optional[GetHtcProjectsProjectIdTasksTaskIdJobsJobIdLogsRequestSort] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetHtcProjectsProjectIdTasksTaskIdJobsJobIdLogsResponse:
        """
        This endpoint will get job logs

        Parameters
        ----------
        project_id : str

        task_id : str

        job_id : str

        page_index : typing.Optional[str]

        page_size : typing.Optional[int]
            Maximum value: 10000

        sort : typing.Optional[GetHtcProjectsProjectIdTasksTaskIdJobsJobIdLogsRequestSort]
            Sort order

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetHtcProjectsProjectIdTasksTaskIdJobsJobIdLogsResponse
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.job_resource.get_job_logs(
            project_id="projectId",
            task_id="taskId",
            job_id="jobId",
        )
        """
        _response = self._raw_client.get_job_logs(
            project_id,
            task_id,
            job_id,
            page_index=page_index,
            page_size=page_size,
            sort=sort,
            request_options=request_options,
        )
        return _response.data


class AsyncJobResourceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawJobResourceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawJobResourceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawJobResourceClient
        """
        return self._raw_client

    async def get_all_jobs_for_a_task(
        self,
        project_id: str,
        task_id: str,
        *,
        group: typing.Optional[str] = None,
        job_id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        page_index: typing.Optional[str] = None,
        page_size: typing.Optional[int] = None,
        status: typing.Optional[RescaleJobStatus] = None,
        view_type: typing.Optional[ViewType] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetHtcProjectsProjectIdTasksTaskIdJobsResponse:
        """
        This endpoint will get all jobs for a task

        Parameters
        ----------
        project_id : str

        task_id : str

        group : typing.Optional[str]

        job_id : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        page_index : typing.Optional[str]

        page_size : typing.Optional[int]

        status : typing.Optional[RescaleJobStatus]

        view_type : typing.Optional[ViewType]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetHtcProjectsProjectIdTasksTaskIdJobsResponse
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.job_resource.get_all_jobs_for_a_task(
                project_id="projectId",
                task_id="taskId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_jobs_for_a_task(
            project_id,
            task_id,
            group=group,
            job_id=job_id,
            page_index=page_index,
            page_size=page_size,
            status=status,
            view_type=view_type,
            request_options=request_options,
        )
        return _response.data

    async def submit_jobs(
        self,
        project_id: str,
        task_id: str,
        *,
        request: typing.Sequence[HtcJobSubmitRequest],
        group: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[HtcJobSubmitRequest]:
        """
        This endpoint will submit a batch of jobs for a task

        Parameters
        ----------
        project_id : str

        task_id : str

        request : typing.Sequence[HtcJobSubmitRequest]

        group : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[HtcJobSubmitRequest]
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, HtcJobDefinition, HtcJobSubmitRequest

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.job_resource.submit_jobs(
                project_id="projectId",
                task_id="taskId",
                request=[
                    HtcJobSubmitRequest(
                        htc_job_definition=HtcJobDefinition(
                            image_name="my-image",
                        ),
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.submit_jobs(
            project_id, task_id, request=request, group=group, request_options=request_options
        )
        return _response.data

    async def cancel_jobs(
        self,
        project_id: str,
        task_id: str,
        *,
        group: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        This endpoint will attempt to cancel submitted jobs.

        Note a 200 response status code does not mean all jobs were cancelled.

        Parameters
        ----------
        project_id : str

        task_id : str

        group : typing.Optional[str]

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
            await client.job_resource.cancel_jobs(
                project_id="projectId",
                task_id="taskId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.cancel_jobs(
            project_id, task_id, group=group, request_options=request_options
        )
        return _response.data

    async def get_job(
        self, project_id: str, task_id: str, job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HtcJob:
        """
        This endpoint will get a job by id

        Parameters
        ----------
        project_id : str

        task_id : str

        job_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HtcJob
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.job_resource.get_job(
                project_id="projectId",
                task_id="taskId",
                job_id="jobId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_job(project_id, task_id, job_id, request_options=request_options)
        return _response.data

    async def get_job_events(
        self,
        project_id: str,
        task_id: str,
        job_id: str,
        *,
        page_index: typing.Optional[str] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetHtcProjectsProjectIdTasksTaskIdJobsJobIdEventsResponse:
        """
        This endpoint will get events for a job

        Parameters
        ----------
        project_id : str

        task_id : str

        job_id : str

        page_index : typing.Optional[str]

        page_size : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetHtcProjectsProjectIdTasksTaskIdJobsJobIdEventsResponse
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.job_resource.get_job_events(
                project_id="projectId",
                task_id="taskId",
                job_id="jobId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_job_events(
            project_id, task_id, job_id, page_index=page_index, page_size=page_size, request_options=request_options
        )
        return _response.data

    async def get_job_logs(
        self,
        project_id: str,
        task_id: str,
        job_id: str,
        *,
        page_index: typing.Optional[str] = None,
        page_size: typing.Optional[int] = None,
        sort: typing.Optional[GetHtcProjectsProjectIdTasksTaskIdJobsJobIdLogsRequestSort] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetHtcProjectsProjectIdTasksTaskIdJobsJobIdLogsResponse:
        """
        This endpoint will get job logs

        Parameters
        ----------
        project_id : str

        task_id : str

        job_id : str

        page_index : typing.Optional[str]

        page_size : typing.Optional[int]
            Maximum value: 10000

        sort : typing.Optional[GetHtcProjectsProjectIdTasksTaskIdJobsJobIdLogsRequestSort]
            Sort order

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetHtcProjectsProjectIdTasksTaskIdJobsJobIdLogsResponse
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.job_resource.get_job_logs(
                project_id="projectId",
                task_id="taskId",
                job_id="jobId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_job_logs(
            project_id,
            task_id,
            job_id,
            page_index=page_index,
            page_size=page_size,
            sort=sort,
            request_options=request_options,
        )
        return _response.data

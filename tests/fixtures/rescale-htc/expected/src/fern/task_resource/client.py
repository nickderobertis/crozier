

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.htc_task import HtcTask
from ..types.job_status_summary import JobStatusSummary
from ..types.presigned_put_url_response import PresignedPutUrlResponse
from ..types.storage_access_token import StorageAccessToken
from ..types.storage_access_tokens import StorageAccessTokens
from ..types.supported_rescale_region import SupportedRescaleRegion
from .raw_client import AsyncRawTaskResourceClient, RawTaskResourceClient
from .types.delete_htc_projects_project_id_tasks_task_id_response import DeleteHtcProjectsProjectIdTasksTaskIdResponse
from .types.get_htc_projects_project_id_tasks_response import GetHtcProjectsProjectIdTasksResponse
from .types.get_htc_projects_project_id_tasks_task_id_group_summary_statistics_response import (
    GetHtcProjectsProjectIdTasksTaskIdGroupSummaryStatisticsResponse,
)


OMIT = typing.cast(typing.Any, ...)


class TaskResourceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTaskResourceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTaskResourceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTaskResourceClient
        """
        return self._raw_client

    def get_all_tasks_for_a_project(
        self,
        project_id: str,
        *,
        page_index: typing.Optional[str] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetHtcProjectsProjectIdTasksResponse:
        """
        This endpoint will get all tasks in a project

        Parameters
        ----------
        project_id : str

        page_index : typing.Optional[str]

        page_size : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetHtcProjectsProjectIdTasksResponse
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.task_resource.get_all_tasks_for_a_project(
            project_id="projectId",
        )
        """
        _response = self._raw_client.get_all_tasks_for_a_project(
            project_id, page_index=page_index, page_size=page_size, request_options=request_options
        )
        return _response.data

    def create_a_task(
        self,
        project_id_: str,
        *,
        task_name: str,
        task_description: str,
        project_id: typing.Optional[str] = OMIT,
        task_id: typing.Optional[str] = OMIT,
        created_by: typing.Optional[str] = OMIT,
        created_at: typing.Optional[str] = OMIT,
        last_active_at: typing.Optional[str] = OMIT,
        archived_at: typing.Optional[str] = OMIT,
        deleted_at: typing.Optional[str] = OMIT,
        workspace_id: typing.Optional[str] = OMIT,
        task_folder_path: typing.Optional[str] = OMIT,
        lifecycle_status: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HtcTask:
        """
        This endpoint will create a task for a project

        Parameters
        ----------
        project_id_ : str

        task_name : str

        task_description : str

        project_id : typing.Optional[str]

        task_id : typing.Optional[str]

        created_by : typing.Optional[str]

        created_at : typing.Optional[str]

        last_active_at : typing.Optional[str]

        archived_at : typing.Optional[str]

        deleted_at : typing.Optional[str]

        workspace_id : typing.Optional[str]

        task_folder_path : typing.Optional[str]

        lifecycle_status : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HtcTask
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.task_resource.create_a_task(
            project_id_="projectId",
            task_name="my-task",
            task_description="my sample task",
        )
        """
        _response = self._raw_client.create_a_task(
            project_id_,
            task_name=task_name,
            task_description=task_description,
            project_id=project_id,
            task_id=task_id,
            created_by=created_by,
            created_at=created_at,
            last_active_at=last_active_at,
            archived_at=archived_at,
            deleted_at=deleted_at,
            workspace_id=workspace_id,
            task_folder_path=task_folder_path,
            lifecycle_status=lifecycle_status,
            request_options=request_options,
        )
        return _response.data

    def get_task(
        self, project_id: str, task_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HtcTask:
        """
        This endpoint will get a task by ID

        Parameters
        ----------
        project_id : str

        task_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HtcTask
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.task_resource.get_task(
            project_id="projectId",
            task_id="taskId",
        )
        """
        _response = self._raw_client.get_task(project_id, task_id, request_options=request_options)
        return _response.data

    def delete_task(
        self, project_id: str, task_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteHtcProjectsProjectIdTasksTaskIdResponse:
        """
        This endpoint will delete a task by ID

        Parameters
        ----------
        project_id : str

        task_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteHtcProjectsProjectIdTasksTaskIdResponse
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.task_resource.delete_task(
            project_id="projectId",
            task_id="taskId",
        )
        """
        _response = self._raw_client.delete_task(project_id, task_id, request_options=request_options)
        return _response.data

    def archive_or_unarchive_a_task(
        self,
        project_id: str,
        task_id: str,
        *,
        lifecycle_status: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HtcTask:
        """
        This endpoint allows for managing the lifecycle of tasks. Users may set the `LifecycleStatus` of an HTCTask in accordance with their data retention requirements.

        Archiving a Task: To archive an active task, submit a PATCH request with "lifecycleStatus": "ARCHIVED". This action is permissible only if the task is currently active and has no running jobs. Once archived, the task enters a state where it is no longer operational, but its data is retained. An archived task will be automatically scheduled for deletion after a period defined in the project's task retention policy.

        Unarchiving a Task: If a task is in an archived state and you wish to defer its automatic deletion, you can restore it to an active state. To unarchive a task, PATCH it with "lifecycleStatus": "ACTIVE". This action reactivates the task, making it modifiable and operational again. Note that this action is only applicable to tasks in the ARCHIVED state.

        Restrictions: Tasks in a DELETED state are immutable and cannot be transitioned to any other state using this endpoint. Similarly, tasks can only be archived if they are in an ACTIVE state and do not have any running jobs.

        Parameters
        ----------
        project_id : str

        task_id : str

        lifecycle_status : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HtcTask
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.task_resource.archive_or_unarchive_a_task(
            project_id="projectId",
            task_id="taskId",
            lifecycle_status="ARCHIVED",
        )
        """
        _response = self._raw_client.archive_or_unarchive_a_task(
            project_id, task_id, lifecycle_status=lifecycle_status, request_options=request_options
        )
        return _response.data

    def get_task_group_summary_statistics(
        self,
        project_id: str,
        task_id: str,
        *,
        group: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        page_index: typing.Optional[str] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetHtcProjectsProjectIdTasksTaskIdGroupSummaryStatisticsResponse:
        """
        This endpoint will get job status summary statistics for each group in a task.

        Parameters
        ----------
        project_id : str

        task_id : str

        group : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        page_index : typing.Optional[str]

        page_size : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetHtcProjectsProjectIdTasksTaskIdGroupSummaryStatisticsResponse
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.task_resource.get_task_group_summary_statistics(
            project_id="projectId",
            task_id="taskId",
        )
        """
        _response = self._raw_client.get_task_group_summary_statistics(
            project_id,
            task_id,
            group=group,
            page_index=page_index,
            page_size=page_size,
            request_options=request_options,
        )
        return _response.data

    def get_task_groups(
        self,
        project_id: str,
        task_id: str,
        *,
        page_index: typing.Optional[str] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[str]:
        """
        This endpoint will get task groups

        Parameters
        ----------
        project_id : str

        task_id : str

        page_index : typing.Optional[str]

        page_size : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.task_resource.get_task_groups(
            project_id="projectId",
            task_id="taskId",
        )
        """
        _response = self._raw_client.get_task_groups(
            project_id, task_id, page_index=page_index, page_size=page_size, request_options=request_options
        )
        return _response.data

    def get_task_storage_presigned_url(
        self, project_id: str, task_id: str, *, file_path: str, request_options: typing.Optional[RequestOptions] = None
    ) -> PresignedPutUrlResponse:
        """
        This endpoint will get a presigned url for task storage

        Parameters
        ----------
        project_id : str

        task_id : str

        file_path : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PresignedPutUrlResponse
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.task_resource.get_task_storage_presigned_url(
            project_id="projectId",
            task_id="taskId",
            file_path="filePath",
        )
        """
        _response = self._raw_client.get_task_storage_presigned_url(
            project_id, task_id, file_path=file_path, request_options=request_options
        )
        return _response.data

    def get_all_task_storage_tokens(
        self, project_id: str, task_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> StorageAccessTokens:
        """
        This endpoint will get temporary access information for all task storages

        Parameters
        ----------
        project_id : str

        task_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StorageAccessTokens
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.task_resource.get_all_task_storage_tokens(
            project_id="projectId",
            task_id="taskId",
        )
        """
        _response = self._raw_client.get_all_task_storage_tokens(project_id, task_id, request_options=request_options)
        return _response.data

    def get_task_storage_token(
        self, project_id: str, task_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> StorageAccessToken:
        """
        This endpoint will get temporary access information for a task storage

        Parameters
        ----------
        project_id : str

        task_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StorageAccessToken
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.task_resource.get_task_storage_token(
            project_id="projectId",
            task_id="taskId",
        )
        """
        _response = self._raw_client.get_task_storage_token(project_id, task_id, request_options=request_options)
        return _response.data

    def get_task_storage_token_for_a_region(
        self,
        project_id: str,
        task_id: str,
        region: SupportedRescaleRegion,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StorageAccessToken:
        """
        This endpoint will get temporary access information for a task storage given a region

        Parameters
        ----------
        project_id : str

        task_id : str

        region : SupportedRescaleRegion

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StorageAccessToken
            Ok

        Examples
        --------
        from fern import FernApi, SupportedRescaleRegion

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.task_resource.get_task_storage_token_for_a_region(
            project_id="projectId",
            task_id="taskId",
            region=SupportedRescaleRegion.AWS_AP_SOUTHEAST1,
        )
        """
        _response = self._raw_client.get_task_storage_token_for_a_region(
            project_id, task_id, region, request_options=request_options
        )
        return _response.data

    def get_task_summary_statistics(
        self, project_id: str, task_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> JobStatusSummary:
        """
        This endpoint will get task summary statistics

        Parameters
        ----------
        project_id : str

        task_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JobStatusSummary
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.task_resource.get_task_summary_statistics(
            project_id="projectId",
            task_id="taskId",
        )
        """
        _response = self._raw_client.get_task_summary_statistics(project_id, task_id, request_options=request_options)
        return _response.data


class AsyncTaskResourceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTaskResourceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTaskResourceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTaskResourceClient
        """
        return self._raw_client

    async def get_all_tasks_for_a_project(
        self,
        project_id: str,
        *,
        page_index: typing.Optional[str] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetHtcProjectsProjectIdTasksResponse:
        """
        This endpoint will get all tasks in a project

        Parameters
        ----------
        project_id : str

        page_index : typing.Optional[str]

        page_size : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetHtcProjectsProjectIdTasksResponse
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.task_resource.get_all_tasks_for_a_project(
                project_id="projectId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_tasks_for_a_project(
            project_id, page_index=page_index, page_size=page_size, request_options=request_options
        )
        return _response.data

    async def create_a_task(
        self,
        project_id_: str,
        *,
        task_name: str,
        task_description: str,
        project_id: typing.Optional[str] = OMIT,
        task_id: typing.Optional[str] = OMIT,
        created_by: typing.Optional[str] = OMIT,
        created_at: typing.Optional[str] = OMIT,
        last_active_at: typing.Optional[str] = OMIT,
        archived_at: typing.Optional[str] = OMIT,
        deleted_at: typing.Optional[str] = OMIT,
        workspace_id: typing.Optional[str] = OMIT,
        task_folder_path: typing.Optional[str] = OMIT,
        lifecycle_status: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HtcTask:
        """
        This endpoint will create a task for a project

        Parameters
        ----------
        project_id_ : str

        task_name : str

        task_description : str

        project_id : typing.Optional[str]

        task_id : typing.Optional[str]

        created_by : typing.Optional[str]

        created_at : typing.Optional[str]

        last_active_at : typing.Optional[str]

        archived_at : typing.Optional[str]

        deleted_at : typing.Optional[str]

        workspace_id : typing.Optional[str]

        task_folder_path : typing.Optional[str]

        lifecycle_status : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HtcTask
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.task_resource.create_a_task(
                project_id_="projectId",
                task_name="my-task",
                task_description="my sample task",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_a_task(
            project_id_,
            task_name=task_name,
            task_description=task_description,
            project_id=project_id,
            task_id=task_id,
            created_by=created_by,
            created_at=created_at,
            last_active_at=last_active_at,
            archived_at=archived_at,
            deleted_at=deleted_at,
            workspace_id=workspace_id,
            task_folder_path=task_folder_path,
            lifecycle_status=lifecycle_status,
            request_options=request_options,
        )
        return _response.data

    async def get_task(
        self, project_id: str, task_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HtcTask:
        """
        This endpoint will get a task by ID

        Parameters
        ----------
        project_id : str

        task_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HtcTask
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.task_resource.get_task(
                project_id="projectId",
                task_id="taskId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_task(project_id, task_id, request_options=request_options)
        return _response.data

    async def delete_task(
        self, project_id: str, task_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteHtcProjectsProjectIdTasksTaskIdResponse:
        """
        This endpoint will delete a task by ID

        Parameters
        ----------
        project_id : str

        task_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteHtcProjectsProjectIdTasksTaskIdResponse
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.task_resource.delete_task(
                project_id="projectId",
                task_id="taskId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_task(project_id, task_id, request_options=request_options)
        return _response.data

    async def archive_or_unarchive_a_task(
        self,
        project_id: str,
        task_id: str,
        *,
        lifecycle_status: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HtcTask:
        """
        This endpoint allows for managing the lifecycle of tasks. Users may set the `LifecycleStatus` of an HTCTask in accordance with their data retention requirements.

        Archiving a Task: To archive an active task, submit a PATCH request with "lifecycleStatus": "ARCHIVED". This action is permissible only if the task is currently active and has no running jobs. Once archived, the task enters a state where it is no longer operational, but its data is retained. An archived task will be automatically scheduled for deletion after a period defined in the project's task retention policy.

        Unarchiving a Task: If a task is in an archived state and you wish to defer its automatic deletion, you can restore it to an active state. To unarchive a task, PATCH it with "lifecycleStatus": "ACTIVE". This action reactivates the task, making it modifiable and operational again. Note that this action is only applicable to tasks in the ARCHIVED state.

        Restrictions: Tasks in a DELETED state are immutable and cannot be transitioned to any other state using this endpoint. Similarly, tasks can only be archived if they are in an ACTIVE state and do not have any running jobs.

        Parameters
        ----------
        project_id : str

        task_id : str

        lifecycle_status : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HtcTask
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.task_resource.archive_or_unarchive_a_task(
                project_id="projectId",
                task_id="taskId",
                lifecycle_status="ARCHIVED",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.archive_or_unarchive_a_task(
            project_id, task_id, lifecycle_status=lifecycle_status, request_options=request_options
        )
        return _response.data

    async def get_task_group_summary_statistics(
        self,
        project_id: str,
        task_id: str,
        *,
        group: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        page_index: typing.Optional[str] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetHtcProjectsProjectIdTasksTaskIdGroupSummaryStatisticsResponse:
        """
        This endpoint will get job status summary statistics for each group in a task.

        Parameters
        ----------
        project_id : str

        task_id : str

        group : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        page_index : typing.Optional[str]

        page_size : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetHtcProjectsProjectIdTasksTaskIdGroupSummaryStatisticsResponse
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.task_resource.get_task_group_summary_statistics(
                project_id="projectId",
                task_id="taskId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_task_group_summary_statistics(
            project_id,
            task_id,
            group=group,
            page_index=page_index,
            page_size=page_size,
            request_options=request_options,
        )
        return _response.data

    async def get_task_groups(
        self,
        project_id: str,
        task_id: str,
        *,
        page_index: typing.Optional[str] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[str]:
        """
        This endpoint will get task groups

        Parameters
        ----------
        project_id : str

        task_id : str

        page_index : typing.Optional[str]

        page_size : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.task_resource.get_task_groups(
                project_id="projectId",
                task_id="taskId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_task_groups(
            project_id, task_id, page_index=page_index, page_size=page_size, request_options=request_options
        )
        return _response.data

    async def get_task_storage_presigned_url(
        self, project_id: str, task_id: str, *, file_path: str, request_options: typing.Optional[RequestOptions] = None
    ) -> PresignedPutUrlResponse:
        """
        This endpoint will get a presigned url for task storage

        Parameters
        ----------
        project_id : str

        task_id : str

        file_path : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PresignedPutUrlResponse
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.task_resource.get_task_storage_presigned_url(
                project_id="projectId",
                task_id="taskId",
                file_path="filePath",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_task_storage_presigned_url(
            project_id, task_id, file_path=file_path, request_options=request_options
        )
        return _response.data

    async def get_all_task_storage_tokens(
        self, project_id: str, task_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> StorageAccessTokens:
        """
        This endpoint will get temporary access information for all task storages

        Parameters
        ----------
        project_id : str

        task_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StorageAccessTokens
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.task_resource.get_all_task_storage_tokens(
                project_id="projectId",
                task_id="taskId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_task_storage_tokens(
            project_id, task_id, request_options=request_options
        )
        return _response.data

    async def get_task_storage_token(
        self, project_id: str, task_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> StorageAccessToken:
        """
        This endpoint will get temporary access information for a task storage

        Parameters
        ----------
        project_id : str

        task_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StorageAccessToken
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.task_resource.get_task_storage_token(
                project_id="projectId",
                task_id="taskId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_task_storage_token(project_id, task_id, request_options=request_options)
        return _response.data

    async def get_task_storage_token_for_a_region(
        self,
        project_id: str,
        task_id: str,
        region: SupportedRescaleRegion,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StorageAccessToken:
        """
        This endpoint will get temporary access information for a task storage given a region

        Parameters
        ----------
        project_id : str

        task_id : str

        region : SupportedRescaleRegion

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StorageAccessToken
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, SupportedRescaleRegion

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.task_resource.get_task_storage_token_for_a_region(
                project_id="projectId",
                task_id="taskId",
                region=SupportedRescaleRegion.AWS_AP_SOUTHEAST1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_task_storage_token_for_a_region(
            project_id, task_id, region, request_options=request_options
        )
        return _response.data

    async def get_task_summary_statistics(
        self, project_id: str, task_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> JobStatusSummary:
        """
        This endpoint will get task summary statistics

        Parameters
        ----------
        project_id : str

        task_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JobStatusSummary
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.task_resource.get_task_summary_statistics(
                project_id="projectId",
                task_id="taskId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_task_summary_statistics(
            project_id, task_id, request_options=request_options
        )
        return _response.data

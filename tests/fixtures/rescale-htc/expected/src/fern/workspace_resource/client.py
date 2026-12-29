

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.htc_compute_environment import HtcComputeEnvironment
from ..types.htc_workspace_limit import HtcWorkspaceLimit
from ..types.workspace_task_retention_policy import WorkspaceTaskRetentionPolicy
from .raw_client import AsyncRawWorkspaceResourceClient, RawWorkspaceResourceClient


OMIT = typing.cast(typing.Any, ...)


class WorkspaceResourceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawWorkspaceResourceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawWorkspaceResourceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawWorkspaceResourceClient
        """
        return self._raw_client

    def get_workspace_dimensions(
        self, workspace_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[HtcComputeEnvironment]:
        """
        This endpoint provides a comprehensive view of the various hardware configurations and environments available within a specific workspace. This read-only API is primarily designed for users who need to understand the different "dimensions" or attributes that describe the hardware and other aspects of job runs within their workspace. By offering insights into available environments, it aids users in selecting the most suitable configuration for their jobs, especially when performance testing across different hardware setups.

        Normal users can access this endpoint for the workspace they belong to

        Rescale personnel are required in order to modify any of these dimensions.

        Parameters
        ----------
        workspace_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[HtcComputeEnvironment]
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.workspace_resource.get_workspace_dimensions(
            workspace_id="workspaceId",
        )
        """
        _response = self._raw_client.get_workspace_dimensions(workspace_id, request_options=request_options)
        return _response.data

    def get_workspace_limit(
        self, workspace_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HtcWorkspaceLimit:
        """
        This endpoint will get the resource limit applied to this workspace

        Parameters
        ----------
        workspace_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HtcWorkspaceLimit
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.workspace_resource.get_workspace_limit(
            workspace_id="workspaceId",
        )
        """
        _response = self._raw_client.get_workspace_limit(workspace_id, request_options=request_options)
        return _response.data

    def get_workspace_task_retention_policy(
        self, workspace_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WorkspaceTaskRetentionPolicy:
        """
        This endpoint is used to retrieve the current task retention policy of a specific Workspace. The task retention policy is necessary in managing the lifecycle of tasks within a Workspace. The task retention policy includes two key aspects:

        * **Deletion Grace Period**: The `deleteAfter` field represents the duration (in hours) after which an archived task is automatically deleted. Archived tasks can be unarchived during this period, protecting users from prematurely deleting task resources.

        * **Auto-Archive After Inactivity**: The `archiveAfter` field represents the duration (in hours) of inactivity after which an active task is automatically archived. This feature helps in keeping the project organized by archiving active tasks, ensuring that storage resources are freed optimistically.

        Setting either value to `0` will result in disabling of that feature. For example, a project's task retention policy with `deleteAfter` set to `0` will result in tasks within that project never auto-deleting.

        Parameters
        ----------
        workspace_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkspaceTaskRetentionPolicy
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.workspace_resource.get_workspace_task_retention_policy(
            workspace_id="workspaceId",
        )
        """
        _response = self._raw_client.get_workspace_task_retention_policy(workspace_id, request_options=request_options)
        return _response.data

    def modify_workspace_task_retention_policy(
        self,
        workspace_id_: str,
        *,
        delete_after: int,
        archive_after: int,
        workspace_id: typing.Optional[str] = OMIT,
        created_at: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WorkspaceTaskRetentionPolicy:
        """
        This endpoint enables Workspace administrators to define or update the task retention policy for a specific workspace. The task retention policy includes two key aspects:

        * **Deletion Grace Period**: The `deleteAfter` field allows administrators to set the duration (in hours) after which an archived task is automatically deleted. This control allows for flexibility in managing the lifecycle of tasks, ensuring that data is retained for an adequate period before being permanently deleted. Archived tasks can be unarchived during this period, protecting users from prematurely deleting task resources

        * **Auto-Archive After Inactivity**: The `archiveAfter` field allows administrators to specify the duration (in hours) of inactivity after which an active task is automatically archived. This feature helps in keeping the project organized by archiving active tasks, ensuring that storage resources are freed optimistically.

        Setting either value to `0` will result in disabling of that feature. For example, a workspace's task retention policy with `deleteAfter` set to `0` will result in tasks within that project never auto-deleting. The policy applies to all projects within the workspace that do not have their own project-level policy defined. If a project within the workspace has its own retention policy defined, the project-level policy takes precedence over the workspace-level policy.

        Parameters
        ----------
        workspace_id_ : str

        delete_after : int
            The time in hours before an archived task is deleted. A value of `0` disables auto-deletion, keeping the task archived indefinitely.

        archive_after : int
            The time in hours of inactivity after which an active task is automatically archived. Setting this to `0` turns off auto-archiving, leaving the task active indefinitely.

        workspace_id : typing.Optional[str]

        created_at : typing.Optional[str]
            When this TaskRetentionPolicy was applied to this workspace.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkspaceTaskRetentionPolicy
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.workspace_resource.modify_workspace_task_retention_policy(
            workspace_id_="workspaceId",
            delete_after=24,
            archive_after=168,
        )
        """
        _response = self._raw_client.modify_workspace_task_retention_policy(
            workspace_id_,
            delete_after=delete_after,
            archive_after=archive_after,
            workspace_id=workspace_id,
            created_at=created_at,
            request_options=request_options,
        )
        return _response.data


class AsyncWorkspaceResourceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawWorkspaceResourceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawWorkspaceResourceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawWorkspaceResourceClient
        """
        return self._raw_client

    async def get_workspace_dimensions(
        self, workspace_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[HtcComputeEnvironment]:
        """
        This endpoint provides a comprehensive view of the various hardware configurations and environments available within a specific workspace. This read-only API is primarily designed for users who need to understand the different "dimensions" or attributes that describe the hardware and other aspects of job runs within their workspace. By offering insights into available environments, it aids users in selecting the most suitable configuration for their jobs, especially when performance testing across different hardware setups.

        Normal users can access this endpoint for the workspace they belong to

        Rescale personnel are required in order to modify any of these dimensions.

        Parameters
        ----------
        workspace_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[HtcComputeEnvironment]
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workspace_resource.get_workspace_dimensions(
                workspace_id="workspaceId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_workspace_dimensions(workspace_id, request_options=request_options)
        return _response.data

    async def get_workspace_limit(
        self, workspace_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HtcWorkspaceLimit:
        """
        This endpoint will get the resource limit applied to this workspace

        Parameters
        ----------
        workspace_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HtcWorkspaceLimit
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workspace_resource.get_workspace_limit(
                workspace_id="workspaceId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_workspace_limit(workspace_id, request_options=request_options)
        return _response.data

    async def get_workspace_task_retention_policy(
        self, workspace_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WorkspaceTaskRetentionPolicy:
        """
        This endpoint is used to retrieve the current task retention policy of a specific Workspace. The task retention policy is necessary in managing the lifecycle of tasks within a Workspace. The task retention policy includes two key aspects:

        * **Deletion Grace Period**: The `deleteAfter` field represents the duration (in hours) after which an archived task is automatically deleted. Archived tasks can be unarchived during this period, protecting users from prematurely deleting task resources.

        * **Auto-Archive After Inactivity**: The `archiveAfter` field represents the duration (in hours) of inactivity after which an active task is automatically archived. This feature helps in keeping the project organized by archiving active tasks, ensuring that storage resources are freed optimistically.

        Setting either value to `0` will result in disabling of that feature. For example, a project's task retention policy with `deleteAfter` set to `0` will result in tasks within that project never auto-deleting.

        Parameters
        ----------
        workspace_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkspaceTaskRetentionPolicy
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workspace_resource.get_workspace_task_retention_policy(
                workspace_id="workspaceId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_workspace_task_retention_policy(
            workspace_id, request_options=request_options
        )
        return _response.data

    async def modify_workspace_task_retention_policy(
        self,
        workspace_id_: str,
        *,
        delete_after: int,
        archive_after: int,
        workspace_id: typing.Optional[str] = OMIT,
        created_at: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WorkspaceTaskRetentionPolicy:
        """
        This endpoint enables Workspace administrators to define or update the task retention policy for a specific workspace. The task retention policy includes two key aspects:

        * **Deletion Grace Period**: The `deleteAfter` field allows administrators to set the duration (in hours) after which an archived task is automatically deleted. This control allows for flexibility in managing the lifecycle of tasks, ensuring that data is retained for an adequate period before being permanently deleted. Archived tasks can be unarchived during this period, protecting users from prematurely deleting task resources

        * **Auto-Archive After Inactivity**: The `archiveAfter` field allows administrators to specify the duration (in hours) of inactivity after which an active task is automatically archived. This feature helps in keeping the project organized by archiving active tasks, ensuring that storage resources are freed optimistically.

        Setting either value to `0` will result in disabling of that feature. For example, a workspace's task retention policy with `deleteAfter` set to `0` will result in tasks within that project never auto-deleting. The policy applies to all projects within the workspace that do not have their own project-level policy defined. If a project within the workspace has its own retention policy defined, the project-level policy takes precedence over the workspace-level policy.

        Parameters
        ----------
        workspace_id_ : str

        delete_after : int
            The time in hours before an archived task is deleted. A value of `0` disables auto-deletion, keeping the task archived indefinitely.

        archive_after : int
            The time in hours of inactivity after which an active task is automatically archived. Setting this to `0` turns off auto-archiving, leaving the task active indefinitely.

        workspace_id : typing.Optional[str]

        created_at : typing.Optional[str]
            When this TaskRetentionPolicy was applied to this workspace.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkspaceTaskRetentionPolicy
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workspace_resource.modify_workspace_task_retention_policy(
                workspace_id_="workspaceId",
                delete_after=24,
                archive_after=168,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.modify_workspace_task_retention_policy(
            workspace_id_,
            delete_after=delete_after,
            archive_after=archive_after,
            workspace_id=workspace_id,
            created_at=created_at,
            request_options=request_options,
        )
        return _response.data

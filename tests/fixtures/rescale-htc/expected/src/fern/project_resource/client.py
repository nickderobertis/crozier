

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.htc_compute_environment import HtcComputeEnvironment
from ..types.htc_project import HtcProject
from ..types.htc_project_limit import HtcProjectLimit
from ..types.htc_region_settings import HtcRegionSettings
from ..types.modifier_role import ModifierRole
from ..types.presigned_put_url_response import PresignedPutUrlResponse
from ..types.rescale_region import RescaleRegion
from ..types.storage_access_token import StorageAccessToken
from ..types.storage_access_tokens import StorageAccessTokens
from ..types.supported_rescale_region import SupportedRescaleRegion
from ..types.task_retention_policy import TaskRetentionPolicy
from .raw_client import AsyncRawProjectResourceClient, RawProjectResourceClient
from .types.get_htc_projects_response import GetHtcProjectsResponse


OMIT = typing.cast(typing.Any, ...)


class ProjectResourceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawProjectResourceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawProjectResourceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawProjectResourceClient
        """
        return self._raw_client

    def get_all_projects(
        self,
        *,
        only_my_projects: typing.Optional[bool] = None,
        page_index: typing.Optional[str] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetHtcProjectsResponse:
        """
        This endpoint will get all projects

        Parameters
        ----------
        only_my_projects : typing.Optional[bool]

        page_index : typing.Optional[str]

        page_size : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetHtcProjectsResponse
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.project_resource.get_all_projects()
        """
        _response = self._raw_client.get_all_projects(
            only_my_projects=only_my_projects,
            page_index=page_index,
            page_size=page_size,
            request_options=request_options,
        )
        return _response.data

    def create_project(
        self,
        *,
        project_name: str,
        project_description: str,
        project_id: typing.Optional[str] = OMIT,
        created_by: typing.Optional[str] = OMIT,
        workspace_id: typing.Optional[str] = OMIT,
        organization_code: typing.Optional[str] = OMIT,
        created_at: typing.Optional[str] = OMIT,
        container_registry: typing.Optional[str] = OMIT,
        repositories: typing.Optional[typing.Sequence[str]] = OMIT,
        regions: typing.Optional[typing.Sequence[RescaleRegion]] = OMIT,
        region_settings: typing.Optional[typing.Sequence[HtcRegionSettings]] = OMIT,
        project_folder_path: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HtcProject:
        """
        This endpoint will create a project. A project is a collection of tasks and container images used to run jobs. Several projects can belong to a single workspace.

        Parameters
        ----------
        project_name : str

        project_description : str

        project_id : typing.Optional[str]

        created_by : typing.Optional[str]

        workspace_id : typing.Optional[str]

        organization_code : typing.Optional[str]

        created_at : typing.Optional[str]

        container_registry : typing.Optional[str]

        repositories : typing.Optional[typing.Sequence[str]]

        regions : typing.Optional[typing.Sequence[RescaleRegion]]

        region_settings : typing.Optional[typing.Sequence[HtcRegionSettings]]

        project_folder_path : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HtcProject
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.project_resource.create_project(
            project_name="my-project",
            project_description="my-first-project",
        )
        """
        _response = self._raw_client.create_project(
            project_name=project_name,
            project_description=project_description,
            project_id=project_id,
            created_by=created_by,
            workspace_id=workspace_id,
            organization_code=organization_code,
            created_at=created_at,
            container_registry=container_registry,
            repositories=repositories,
            regions=regions,
            region_settings=region_settings,
            project_folder_path=project_folder_path,
            request_options=request_options,
        )
        return _response.data

    def get_project(self, project_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> HtcProject:
        """
        This endpoint will get a project by id

        Parameters
        ----------
        project_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HtcProject
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.project_resource.get_project(
            project_id="projectId",
        )
        """
        _response = self._raw_client.get_project(project_id, request_options=request_options)
        return _response.data

    def update_project_regions(
        self,
        project_id: str,
        *,
        regions: typing.Optional[typing.Sequence[RescaleRegion]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HtcProject:
        """
        This endpoint allows for updating a project's regions.

        Parameters
        ----------
        project_id : str

        regions : typing.Optional[typing.Sequence[RescaleRegion]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HtcProject
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.project_resource.update_project_regions(
            project_id="projectId",
        )
        """
        _response = self._raw_client.update_project_regions(
            project_id, regions=regions, request_options=request_options
        )
        return _response.data

    def get_project_dimensions(
        self, project_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[HtcComputeEnvironment]:
        """
        This endpoint is designed to retrieve the current set of dimension combinations configured for a specific project so that users can understand the existing computing environment constraints of a project. It returns a list of dimension combinations such as pricing priority, geographical region, compute scaling policy, and hyperthreading options.

        Any user who _belongs to the workspace this project belongs to_ can use this endpoint to verify or audit the current configuration of a project. This can be helpful in ensuring that the project's settings align with expectations.

        The payload also includes a read-only set of `derived` dimensions which help describe the currently configured `machineType`

        Parameters
        ----------
        project_id : str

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
        client.project_resource.get_project_dimensions(
            project_id="projectId",
        )
        """
        _response = self._raw_client.get_project_dimensions(project_id, request_options=request_options)
        return _response.data

    def modify_project_dimensions(
        self,
        project_id: str,
        *,
        request: typing.Sequence[HtcComputeEnvironment],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[HtcComputeEnvironment]:
        """
        This endpoint allows _workspace_, _organization_, and _Rescale administrators_ to _create_, _update_, or _delete_ the dimension combinations for a project. It accepts a list of dimension combinations, each specifying a unique set of computing environment attributes to tailor the computing environment(s) of a project to match specific job requirements.

        For example, a project’s dimensions can be configured to require jobs to run on a particular type of processor architecture, within a certain region, and with or without hyperthreading.

        It's important to note that the dimensions set through this endpoint must align with the available dimensions at the workspace level.

        **In the event that a project's dimension requirements need to be reset to allow for a broader range of job types, sending an empty list to this endpoint will remove all existing dimension restrictions, returning the project to a state where it can accommodate any dimension available in the workspace.**

        Parameters
        ----------
        project_id : str

        request : typing.Sequence[HtcComputeEnvironment]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[HtcComputeEnvironment]
            Created

        Examples
        --------
        from fern import FernApi, HtcComputeEnvironment

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.project_resource.modify_project_dimensions(
            project_id="projectId",
            request=[HtcComputeEnvironment()],
        )
        """
        _response = self._raw_client.modify_project_dimensions(
            project_id, request=request, request_options=request_options
        )
        return _response.data

    def get_project_limits(
        self, project_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[HtcProjectLimit]:
        """
        This endpoint will list all resource limitations associated with this project.

        A job running in this project will be subject to all resulting limits as well as any associated with the workspace (see `/htc/workspaces/{workspaceId}/limits`)

        Parameters
        ----------
        project_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[HtcProjectLimit]
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.project_resource.get_project_limits(
            project_id="projectId",
        )
        """
        _response = self._raw_client.get_project_limits(project_id, request_options=request_options)
        return _response.data

    def create_a_project_limit(
        self,
        project_id: str,
        *,
        v_cp_us: int,
        modifier_role: ModifierRole,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HtcProjectLimit:
        """
        This endpoint will add a new limit to this project or overwrite an existing limit if one already exists with the provided `modifierRole`.

        Jobs submitted to this project will only run when the active resource count falls below the minimum of all limits associated with this project.

        Any user who belongs the project's workspace can modify the `PROJECT_ADMIN` limit. Higher permissions are required to modify the `WORKSPACE_ADMIN` limit

        Parameters
        ----------
        project_id : str

        v_cp_us : int

        modifier_role : ModifierRole

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HtcProjectLimit
            Created

        Examples
        --------
        from fern import FernApi, ModifierRole

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.project_resource.create_a_project_limit(
            project_id="projectId",
            v_cp_us=1,
            modifier_role=ModifierRole.WORKSPACE_ADMIN,
        )
        """
        _response = self._raw_client.create_a_project_limit(
            project_id, v_cp_us=v_cp_us, modifier_role=modifier_role, request_options=request_options
        )
        return _response.data

    def delete_project_limits(
        self, project_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        This endpoint will remove all resource limits associated with this project.

        Any jobs `SUBMITTED_TO_RESCALE` will transition to `SUBMITTED_TO_PROVIDER` if no other limits apply

        Parameters
        ----------
        project_id : str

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
        client.project_resource.delete_project_limits(
            project_id="projectId",
        )
        """
        _response = self._raw_client.delete_project_limits(project_id, request_options=request_options)
        return _response.data

    def get_project_limit(
        self, project_id: str, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HtcProjectLimit:
        """
        This endpoint will get either the `PROJECT_ADMIN` or `WORKSPACE_ADMIN` limit for this project

        Parameters
        ----------
        project_id : str

        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HtcProjectLimit
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.project_resource.get_project_limit(
            project_id="projectId",
            id=1,
        )
        """
        _response = self._raw_client.get_project_limit(project_id, id, request_options=request_options)
        return _response.data

    def delete_a_project_limit(
        self, project_id: str, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        This endpoint will remove a single resource limit associated with this project if it exists

        Parameters
        ----------
        project_id : str

        id : int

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
        client.project_resource.delete_a_project_limit(
            project_id="projectId",
            id=1,
        )
        """
        _response = self._raw_client.delete_a_project_limit(project_id, id, request_options=request_options)
        return _response.data

    def update_project_limit(
        self, project_id: str, id: int, *, v_cp_us: int, request_options: typing.Optional[RequestOptions] = None
    ) -> HtcProjectLimit:
        """
        This endpoint will update one of the existing resource limits associated with this project.

        Any user who belongs the project's workspace can modify the `PROJECT_ADMIN` limit. Higher permissions are required to modify the `WORKSPACE_ADMIN` limit

        Parameters
        ----------
        project_id : str

        id : int

        v_cp_us : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HtcProjectLimit
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.project_resource.update_project_limit(
            project_id="projectId",
            id=1,
            v_cp_us=1,
        )
        """
        _response = self._raw_client.update_project_limit(
            project_id, id, v_cp_us=v_cp_us, request_options=request_options
        )
        return _response.data

    def get_project_storage_presigned_url(
        self, project_id: str, *, file_path: str, request_options: typing.Optional[RequestOptions] = None
    ) -> PresignedPutUrlResponse:
        """
        This endpoint will get a presigned url for project storage

        Parameters
        ----------
        project_id : str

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
        client.project_resource.get_project_storage_presigned_url(
            project_id="projectId",
            file_path="filePath",
        )
        """
        _response = self._raw_client.get_project_storage_presigned_url(
            project_id, file_path=file_path, request_options=request_options
        )
        return _response.data

    def get_project_storage_token(
        self, project_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> StorageAccessToken:
        """
        This endpoint will get temporary access information for a project storage

        Parameters
        ----------
        project_id : str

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
        client.project_resource.get_project_storage_token(
            project_id="projectId",
        )
        """
        _response = self._raw_client.get_project_storage_token(project_id, request_options=request_options)
        return _response.data

    def get_project_storage_token_for_a_region(
        self,
        project_id: str,
        region: SupportedRescaleRegion,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StorageAccessToken:
        """
        This endpoint will get temporary access information for a project storage given a region

        Parameters
        ----------
        project_id : str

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
        client.project_resource.get_project_storage_token_for_a_region(
            project_id="projectId",
            region=SupportedRescaleRegion.AWS_AP_SOUTHEAST1,
        )
        """
        _response = self._raw_client.get_project_storage_token_for_a_region(
            project_id, region, request_options=request_options
        )
        return _response.data

    def get_all_project_storage_tokens(
        self, project_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> StorageAccessTokens:
        """
        This endpoint will get temporary access information for all project storages

        Parameters
        ----------
        project_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StorageAccessTokens
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.project_resource.get_all_project_storage_tokens(
            project_id="projectId",
        )
        """
        _response = self._raw_client.get_all_project_storage_tokens(project_id, request_options=request_options)
        return _response.data

    def get_project_task_retention_policy(
        self, project_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TaskRetentionPolicy:
        """
        This endpoint is used to retrieve the current task retention policy of a specific project. The task retention policy is necessary in managing the lifecycle of tasks within a project. The task retention policy includes two key aspects:

        * **Deletion Grace Period**: The `deleteAfter` field represents the duration (in hours) after which an archived task is automatically deleted. Archived tasks can be unarchived during this period, protecting users from prematurely deleting task resources.

        * **Auto-Archive After Inactivity**: The `archiveAfter` field represents the duration (in hours) of inactivity after which an active task is automatically archived. This feature helps in keeping the project organized by archiving active tasks, ensuring that storage resources are freed optimistically.

        Setting either value to `0` will result in disabling of that feature. For example, a project's task retention policy with `deleteAfter` set to `0` will result in tasks within that project never auto-deleting.

        If no policy is set at the project level (i.e., the response is a 404), the policy at the workspace level will apply. If the policy has archiveAfter or deleteAfter set to 0, it means that auto-archival or auto-deletion is disabled at the project level and any workspace level policy is ignored

        Parameters
        ----------
        project_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TaskRetentionPolicy
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.project_resource.get_project_task_retention_policy(
            project_id="projectId",
        )
        """
        _response = self._raw_client.get_project_task_retention_policy(project_id, request_options=request_options)
        return _response.data

    def modify_project_task_retention_policy(
        self,
        project_id_: str,
        *,
        delete_after: int,
        archive_after: int,
        project_id: typing.Optional[str] = OMIT,
        created_at: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TaskRetentionPolicy:
        """
        This endpoint enables project administrators to define or update the task retention policy for a specific project. The task retention policy includes two key aspects:

        * **Deletion Grace Period**: The `deleteAfter` field allows administrators to set the duration (in hours) after which an archived task is automatically deleted. This control allows for flexibility in managing the lifecycle of tasks, ensuring that data is retained for an adequate period before being permanently deleted. Archived tasks can be unarchived during this period, protecting users from prematurely deleting task resources

        * **Auto-Archive After Inactivity**: The `archiveAfter` field allows administrators to specify the duration (in hours) of inactivity after which an active task is automatically archived. This feature helps in keeping the project organized by archiving active tasks, ensuring that storage resources are freed optimistically.

        Setting either value to `0` will result in disabling of that feature. For example, a project's task retention policy with `deleteAfter` set to `0` will result in tasks within that project never auto-deleting.If no policy is set at the project level, the workspace-level policy (if any) will be applied to the project.

        Parameters
        ----------
        project_id_ : str

        delete_after : int
            The time in hours before an archived task is deleted. A value of `0` disables auto-deletion, keeping the task archived indefinitely.

        archive_after : int
            The time in hours of inactivity after which an active task is automatically archived. Setting this to `0` turns off auto-archiving, leaving the task active indefinitely.

        project_id : typing.Optional[str]

        created_at : typing.Optional[str]
            When this TaskRetentionPolicy was applied to this project.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TaskRetentionPolicy
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.project_resource.modify_project_task_retention_policy(
            project_id_="projectId",
            delete_after=24,
            archive_after=168,
        )
        """
        _response = self._raw_client.modify_project_task_retention_policy(
            project_id_,
            delete_after=delete_after,
            archive_after=archive_after,
            project_id=project_id,
            created_at=created_at,
            request_options=request_options,
        )
        return _response.data

    def delete_project_task_retention_policy(
        self, project_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        This endpoint allows users to delete the task retention policy for the specified project. When a project-level policy is deleted, the auto-archival and auto-deletion behavior for tasks within the project will fall back to the workspace-level policy (if any). If no workspace-level policy is set, tasks within the project will not be subject to any auto-archival or auto-deletion.

        Parameters
        ----------
        project_id : str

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
        client.project_resource.delete_project_task_retention_policy(
            project_id="projectId",
        )
        """
        _response = self._raw_client.delete_project_task_retention_policy(project_id, request_options=request_options)
        return _response.data


class AsyncProjectResourceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawProjectResourceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawProjectResourceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawProjectResourceClient
        """
        return self._raw_client

    async def get_all_projects(
        self,
        *,
        only_my_projects: typing.Optional[bool] = None,
        page_index: typing.Optional[str] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetHtcProjectsResponse:
        """
        This endpoint will get all projects

        Parameters
        ----------
        only_my_projects : typing.Optional[bool]

        page_index : typing.Optional[str]

        page_size : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetHtcProjectsResponse
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.project_resource.get_all_projects()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_projects(
            only_my_projects=only_my_projects,
            page_index=page_index,
            page_size=page_size,
            request_options=request_options,
        )
        return _response.data

    async def create_project(
        self,
        *,
        project_name: str,
        project_description: str,
        project_id: typing.Optional[str] = OMIT,
        created_by: typing.Optional[str] = OMIT,
        workspace_id: typing.Optional[str] = OMIT,
        organization_code: typing.Optional[str] = OMIT,
        created_at: typing.Optional[str] = OMIT,
        container_registry: typing.Optional[str] = OMIT,
        repositories: typing.Optional[typing.Sequence[str]] = OMIT,
        regions: typing.Optional[typing.Sequence[RescaleRegion]] = OMIT,
        region_settings: typing.Optional[typing.Sequence[HtcRegionSettings]] = OMIT,
        project_folder_path: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HtcProject:
        """
        This endpoint will create a project. A project is a collection of tasks and container images used to run jobs. Several projects can belong to a single workspace.

        Parameters
        ----------
        project_name : str

        project_description : str

        project_id : typing.Optional[str]

        created_by : typing.Optional[str]

        workspace_id : typing.Optional[str]

        organization_code : typing.Optional[str]

        created_at : typing.Optional[str]

        container_registry : typing.Optional[str]

        repositories : typing.Optional[typing.Sequence[str]]

        regions : typing.Optional[typing.Sequence[RescaleRegion]]

        region_settings : typing.Optional[typing.Sequence[HtcRegionSettings]]

        project_folder_path : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HtcProject
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.project_resource.create_project(
                project_name="my-project",
                project_description="my-first-project",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_project(
            project_name=project_name,
            project_description=project_description,
            project_id=project_id,
            created_by=created_by,
            workspace_id=workspace_id,
            organization_code=organization_code,
            created_at=created_at,
            container_registry=container_registry,
            repositories=repositories,
            regions=regions,
            region_settings=region_settings,
            project_folder_path=project_folder_path,
            request_options=request_options,
        )
        return _response.data

    async def get_project(
        self, project_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HtcProject:
        """
        This endpoint will get a project by id

        Parameters
        ----------
        project_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HtcProject
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.project_resource.get_project(
                project_id="projectId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_project(project_id, request_options=request_options)
        return _response.data

    async def update_project_regions(
        self,
        project_id: str,
        *,
        regions: typing.Optional[typing.Sequence[RescaleRegion]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HtcProject:
        """
        This endpoint allows for updating a project's regions.

        Parameters
        ----------
        project_id : str

        regions : typing.Optional[typing.Sequence[RescaleRegion]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HtcProject
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.project_resource.update_project_regions(
                project_id="projectId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_project_regions(
            project_id, regions=regions, request_options=request_options
        )
        return _response.data

    async def get_project_dimensions(
        self, project_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[HtcComputeEnvironment]:
        """
        This endpoint is designed to retrieve the current set of dimension combinations configured for a specific project so that users can understand the existing computing environment constraints of a project. It returns a list of dimension combinations such as pricing priority, geographical region, compute scaling policy, and hyperthreading options.

        Any user who _belongs to the workspace this project belongs to_ can use this endpoint to verify or audit the current configuration of a project. This can be helpful in ensuring that the project's settings align with expectations.

        The payload also includes a read-only set of `derived` dimensions which help describe the currently configured `machineType`

        Parameters
        ----------
        project_id : str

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
            await client.project_resource.get_project_dimensions(
                project_id="projectId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_project_dimensions(project_id, request_options=request_options)
        return _response.data

    async def modify_project_dimensions(
        self,
        project_id: str,
        *,
        request: typing.Sequence[HtcComputeEnvironment],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[HtcComputeEnvironment]:
        """
        This endpoint allows _workspace_, _organization_, and _Rescale administrators_ to _create_, _update_, or _delete_ the dimension combinations for a project. It accepts a list of dimension combinations, each specifying a unique set of computing environment attributes to tailor the computing environment(s) of a project to match specific job requirements.

        For example, a project’s dimensions can be configured to require jobs to run on a particular type of processor architecture, within a certain region, and with or without hyperthreading.

        It's important to note that the dimensions set through this endpoint must align with the available dimensions at the workspace level.

        **In the event that a project's dimension requirements need to be reset to allow for a broader range of job types, sending an empty list to this endpoint will remove all existing dimension restrictions, returning the project to a state where it can accommodate any dimension available in the workspace.**

        Parameters
        ----------
        project_id : str

        request : typing.Sequence[HtcComputeEnvironment]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[HtcComputeEnvironment]
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, HtcComputeEnvironment

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.project_resource.modify_project_dimensions(
                project_id="projectId",
                request=[HtcComputeEnvironment()],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.modify_project_dimensions(
            project_id, request=request, request_options=request_options
        )
        return _response.data

    async def get_project_limits(
        self, project_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[HtcProjectLimit]:
        """
        This endpoint will list all resource limitations associated with this project.

        A job running in this project will be subject to all resulting limits as well as any associated with the workspace (see `/htc/workspaces/{workspaceId}/limits`)

        Parameters
        ----------
        project_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[HtcProjectLimit]
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.project_resource.get_project_limits(
                project_id="projectId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_project_limits(project_id, request_options=request_options)
        return _response.data

    async def create_a_project_limit(
        self,
        project_id: str,
        *,
        v_cp_us: int,
        modifier_role: ModifierRole,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HtcProjectLimit:
        """
        This endpoint will add a new limit to this project or overwrite an existing limit if one already exists with the provided `modifierRole`.

        Jobs submitted to this project will only run when the active resource count falls below the minimum of all limits associated with this project.

        Any user who belongs the project's workspace can modify the `PROJECT_ADMIN` limit. Higher permissions are required to modify the `WORKSPACE_ADMIN` limit

        Parameters
        ----------
        project_id : str

        v_cp_us : int

        modifier_role : ModifierRole

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HtcProjectLimit
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, ModifierRole

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.project_resource.create_a_project_limit(
                project_id="projectId",
                v_cp_us=1,
                modifier_role=ModifierRole.WORKSPACE_ADMIN,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_a_project_limit(
            project_id, v_cp_us=v_cp_us, modifier_role=modifier_role, request_options=request_options
        )
        return _response.data

    async def delete_project_limits(
        self, project_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        This endpoint will remove all resource limits associated with this project.

        Any jobs `SUBMITTED_TO_RESCALE` will transition to `SUBMITTED_TO_PROVIDER` if no other limits apply

        Parameters
        ----------
        project_id : str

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
            await client.project_resource.delete_project_limits(
                project_id="projectId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_project_limits(project_id, request_options=request_options)
        return _response.data

    async def get_project_limit(
        self, project_id: str, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HtcProjectLimit:
        """
        This endpoint will get either the `PROJECT_ADMIN` or `WORKSPACE_ADMIN` limit for this project

        Parameters
        ----------
        project_id : str

        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HtcProjectLimit
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.project_resource.get_project_limit(
                project_id="projectId",
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_project_limit(project_id, id, request_options=request_options)
        return _response.data

    async def delete_a_project_limit(
        self, project_id: str, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        This endpoint will remove a single resource limit associated with this project if it exists

        Parameters
        ----------
        project_id : str

        id : int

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
            await client.project_resource.delete_a_project_limit(
                project_id="projectId",
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_a_project_limit(project_id, id, request_options=request_options)
        return _response.data

    async def update_project_limit(
        self, project_id: str, id: int, *, v_cp_us: int, request_options: typing.Optional[RequestOptions] = None
    ) -> HtcProjectLimit:
        """
        This endpoint will update one of the existing resource limits associated with this project.

        Any user who belongs the project's workspace can modify the `PROJECT_ADMIN` limit. Higher permissions are required to modify the `WORKSPACE_ADMIN` limit

        Parameters
        ----------
        project_id : str

        id : int

        v_cp_us : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HtcProjectLimit
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.project_resource.update_project_limit(
                project_id="projectId",
                id=1,
                v_cp_us=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_project_limit(
            project_id, id, v_cp_us=v_cp_us, request_options=request_options
        )
        return _response.data

    async def get_project_storage_presigned_url(
        self, project_id: str, *, file_path: str, request_options: typing.Optional[RequestOptions] = None
    ) -> PresignedPutUrlResponse:
        """
        This endpoint will get a presigned url for project storage

        Parameters
        ----------
        project_id : str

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
            await client.project_resource.get_project_storage_presigned_url(
                project_id="projectId",
                file_path="filePath",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_project_storage_presigned_url(
            project_id, file_path=file_path, request_options=request_options
        )
        return _response.data

    async def get_project_storage_token(
        self, project_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> StorageAccessToken:
        """
        This endpoint will get temporary access information for a project storage

        Parameters
        ----------
        project_id : str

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
            await client.project_resource.get_project_storage_token(
                project_id="projectId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_project_storage_token(project_id, request_options=request_options)
        return _response.data

    async def get_project_storage_token_for_a_region(
        self,
        project_id: str,
        region: SupportedRescaleRegion,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StorageAccessToken:
        """
        This endpoint will get temporary access information for a project storage given a region

        Parameters
        ----------
        project_id : str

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
            await client.project_resource.get_project_storage_token_for_a_region(
                project_id="projectId",
                region=SupportedRescaleRegion.AWS_AP_SOUTHEAST1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_project_storage_token_for_a_region(
            project_id, region, request_options=request_options
        )
        return _response.data

    async def get_all_project_storage_tokens(
        self, project_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> StorageAccessTokens:
        """
        This endpoint will get temporary access information for all project storages

        Parameters
        ----------
        project_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StorageAccessTokens
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.project_resource.get_all_project_storage_tokens(
                project_id="projectId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_project_storage_tokens(project_id, request_options=request_options)
        return _response.data

    async def get_project_task_retention_policy(
        self, project_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TaskRetentionPolicy:
        """
        This endpoint is used to retrieve the current task retention policy of a specific project. The task retention policy is necessary in managing the lifecycle of tasks within a project. The task retention policy includes two key aspects:

        * **Deletion Grace Period**: The `deleteAfter` field represents the duration (in hours) after which an archived task is automatically deleted. Archived tasks can be unarchived during this period, protecting users from prematurely deleting task resources.

        * **Auto-Archive After Inactivity**: The `archiveAfter` field represents the duration (in hours) of inactivity after which an active task is automatically archived. This feature helps in keeping the project organized by archiving active tasks, ensuring that storage resources are freed optimistically.

        Setting either value to `0` will result in disabling of that feature. For example, a project's task retention policy with `deleteAfter` set to `0` will result in tasks within that project never auto-deleting.

        If no policy is set at the project level (i.e., the response is a 404), the policy at the workspace level will apply. If the policy has archiveAfter or deleteAfter set to 0, it means that auto-archival or auto-deletion is disabled at the project level and any workspace level policy is ignored

        Parameters
        ----------
        project_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TaskRetentionPolicy
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.project_resource.get_project_task_retention_policy(
                project_id="projectId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_project_task_retention_policy(
            project_id, request_options=request_options
        )
        return _response.data

    async def modify_project_task_retention_policy(
        self,
        project_id_: str,
        *,
        delete_after: int,
        archive_after: int,
        project_id: typing.Optional[str] = OMIT,
        created_at: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TaskRetentionPolicy:
        """
        This endpoint enables project administrators to define or update the task retention policy for a specific project. The task retention policy includes two key aspects:

        * **Deletion Grace Period**: The `deleteAfter` field allows administrators to set the duration (in hours) after which an archived task is automatically deleted. This control allows for flexibility in managing the lifecycle of tasks, ensuring that data is retained for an adequate period before being permanently deleted. Archived tasks can be unarchived during this period, protecting users from prematurely deleting task resources

        * **Auto-Archive After Inactivity**: The `archiveAfter` field allows administrators to specify the duration (in hours) of inactivity after which an active task is automatically archived. This feature helps in keeping the project organized by archiving active tasks, ensuring that storage resources are freed optimistically.

        Setting either value to `0` will result in disabling of that feature. For example, a project's task retention policy with `deleteAfter` set to `0` will result in tasks within that project never auto-deleting.If no policy is set at the project level, the workspace-level policy (if any) will be applied to the project.

        Parameters
        ----------
        project_id_ : str

        delete_after : int
            The time in hours before an archived task is deleted. A value of `0` disables auto-deletion, keeping the task archived indefinitely.

        archive_after : int
            The time in hours of inactivity after which an active task is automatically archived. Setting this to `0` turns off auto-archiving, leaving the task active indefinitely.

        project_id : typing.Optional[str]

        created_at : typing.Optional[str]
            When this TaskRetentionPolicy was applied to this project.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TaskRetentionPolicy
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.project_resource.modify_project_task_retention_policy(
                project_id_="projectId",
                delete_after=24,
                archive_after=168,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.modify_project_task_retention_policy(
            project_id_,
            delete_after=delete_after,
            archive_after=archive_after,
            project_id=project_id,
            created_at=created_at,
            request_options=request_options,
        )
        return _response.data

    async def delete_project_task_retention_policy(
        self, project_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        This endpoint allows users to delete the task retention policy for the specified project. When a project-level policy is deleted, the auto-archival and auto-deletion behavior for tasks within the project will fall back to the workspace-level policy (if any). If no workspace-level policy is set, tasks within the project will not be subject to any auto-archival or auto-deletion.

        Parameters
        ----------
        project_id : str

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
            await client.project_resource.delete_project_task_retention_policy(
                project_id="projectId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_project_task_retention_policy(
            project_id, request_options=request_options
        )
        return _response.data



import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.blueprint_id import BlueprintId
from ..types.blueprint_patch import BlueprintPatch
from ..types.blueprint_patch_with_results import BlueprintPatchWithResults
from ..types.detect_changes_result import DetectChangesResult
from ..types.org_patch_execution import OrgPatchExecution
from ..types.patch_resource_diff import PatchResourceDiff
from .raw_client import AsyncRawPatchesClient, RawPatchesClient
from .types.list_patches_response import ListPatchesResponse


OMIT = typing.cast(typing.Any, ...)


class PatchesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawPatchesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawPatchesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawPatchesClient
        """
        return self._raw_client

    def detect_patch_changes(
        self,
        blueprint_id: BlueprintId,
        *,
        source_org_id: typing.Optional[str] = OMIT,
        dest_org_id: typing.Optional[str] = OMIT,
        dest_blueprint_id: typing.Optional[str] = OMIT,
        rollout_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DetectChangesResult:
        """
        Detect changes between the current state of a blueprint's resources and its tfstate baseline.
        Returns field-level diffs for resources that have been modified since the blueprint was last installed/exported.

        Parameters
        ----------
        blueprint_id : BlueprintId

        source_org_id : typing.Optional[str]
            Organization ID of the source org where changes were made

        dest_org_id : typing.Optional[str]
            Organization ID of a destination org (used to load tfstate baseline)

        dest_blueprint_id : typing.Optional[str]
            Blueprint ID in the destination org (used to locate tfstate in S3)

        rollout_id : typing.Optional[str]
            ID of the mass rollout

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DetectChangesResult
            Detected changes

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.patches.detect_patch_changes(
            blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
        )
        """
        _response = self._raw_client.detect_patch_changes(
            blueprint_id,
            source_org_id=source_org_id,
            dest_org_id=dest_org_id,
            dest_blueprint_id=dest_blueprint_id,
            rollout_id=rollout_id,
            request_options=request_options,
        )
        return _response.data

    def list_patches(
        self, blueprint_id: BlueprintId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ListPatchesResponse:
        """
        List all patches for a blueprint.

        Parameters
        ----------
        blueprint_id : BlueprintId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListPatchesResponse
            List of patches

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.patches.list_patches(
            blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
        )
        """
        _response = self._raw_client.list_patches(blueprint_id, request_options=request_options)
        return _response.data

    def create_patch(
        self,
        blueprint_id_path_param: BlueprintId,
        *,
        blueprint_id: BlueprintId,
        rollout_id: str,
        source_org_id: str,
        name: str,
        resources: typing.Sequence[PatchResourceDiff],
        description: typing.Optional[str] = OMIT,
        changelog: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BlueprintPatch:
        """
        Create a new patch for a blueprint.

        Parameters
        ----------
        blueprint_id_path_param : BlueprintId

        blueprint_id : BlueprintId

        rollout_id : str

        source_org_id : str

        name : str

        resources : typing.Sequence[PatchResourceDiff]

        description : typing.Optional[str]

        changelog : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BlueprintPatch
            Patch created

        Examples
        --------
        from fern import FernApi, PatchResourceDiff

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.patches.create_patch(
            blueprint_id_path_param="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
            blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
            rollout_id="rollout_id",
            source_org_id="source_org_id",
            name="name",
            resources=[PatchResourceDiff()],
        )
        """
        _response = self._raw_client.create_patch(
            blueprint_id_path_param,
            blueprint_id=blueprint_id,
            rollout_id=rollout_id,
            source_org_id=source_org_id,
            name=name,
            resources=resources,
            description=description,
            changelog=changelog,
            request_options=request_options,
        )
        return _response.data

    def get_patch(
        self, blueprint_id: BlueprintId, patch_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BlueprintPatchWithResults:
        """
        Get a patch by ID, including per-org execution results.

        Parameters
        ----------
        blueprint_id : BlueprintId

        patch_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BlueprintPatchWithResults
            Patch details

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.patches.get_patch(
            blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
            patch_id="patch_id",
        )
        """
        _response = self._raw_client.get_patch(blueprint_id, patch_id, request_options=request_options)
        return _response.data

    def apply_patch(
        self,
        blueprint_id: BlueprintId,
        patch_id: str,
        *,
        org_id: str,
        org_name: str,
        dest_blueprint_id: str,
        dest_org_id: typing.Optional[str] = OMIT,
        destination_auth_token: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OrgPatchExecution:
        """
        Apply a patch to a single destination org.

        Parameters
        ----------
        blueprint_id : BlueprintId

        patch_id : str

        org_id : str

        org_name : str

        dest_blueprint_id : str

        dest_org_id : typing.Optional[str]

        destination_auth_token : typing.Optional[str]
            Auth token with access to the destination org (e.g. pipeline token)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OrgPatchExecution
            Patch execution result

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.patches.apply_patch(
            blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
            patch_id="patch_id",
            org_id="org_id",
            org_name="org_name",
            dest_blueprint_id="dest_blueprint_id",
        )
        """
        _response = self._raw_client.apply_patch(
            blueprint_id,
            patch_id,
            org_id=org_id,
            org_name=org_name,
            dest_blueprint_id=dest_blueprint_id,
            dest_org_id=dest_org_id,
            destination_auth_token=destination_auth_token,
            request_options=request_options,
        )
        return _response.data

    def retry_patch_org(
        self,
        blueprint_id: BlueprintId,
        patch_id: str,
        org_id: str,
        *,
        org_name: typing.Optional[str] = OMIT,
        dest_blueprint_id: typing.Optional[str] = OMIT,
        destination_auth_token: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OrgPatchExecution:
        """
        Retry a failed patch execution for a specific org.

        Parameters
        ----------
        blueprint_id : BlueprintId

        patch_id : str

        org_id : str

        org_name : typing.Optional[str]

        dest_blueprint_id : typing.Optional[str]

        destination_auth_token : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OrgPatchExecution
            Retry execution result

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.patches.retry_patch_org(
            blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
            patch_id="patch_id",
            org_id="org_id",
        )
        """
        _response = self._raw_client.retry_patch_org(
            blueprint_id,
            patch_id,
            org_id,
            org_name=org_name,
            dest_blueprint_id=dest_blueprint_id,
            destination_auth_token=destination_auth_token,
            request_options=request_options,
        )
        return _response.data


class AsyncPatchesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawPatchesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawPatchesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawPatchesClient
        """
        return self._raw_client

    async def detect_patch_changes(
        self,
        blueprint_id: BlueprintId,
        *,
        source_org_id: typing.Optional[str] = OMIT,
        dest_org_id: typing.Optional[str] = OMIT,
        dest_blueprint_id: typing.Optional[str] = OMIT,
        rollout_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DetectChangesResult:
        """
        Detect changes between the current state of a blueprint's resources and its tfstate baseline.
        Returns field-level diffs for resources that have been modified since the blueprint was last installed/exported.

        Parameters
        ----------
        blueprint_id : BlueprintId

        source_org_id : typing.Optional[str]
            Organization ID of the source org where changes were made

        dest_org_id : typing.Optional[str]
            Organization ID of a destination org (used to load tfstate baseline)

        dest_blueprint_id : typing.Optional[str]
            Blueprint ID in the destination org (used to locate tfstate in S3)

        rollout_id : typing.Optional[str]
            ID of the mass rollout

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DetectChangesResult
            Detected changes

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.patches.detect_patch_changes(
                blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.detect_patch_changes(
            blueprint_id,
            source_org_id=source_org_id,
            dest_org_id=dest_org_id,
            dest_blueprint_id=dest_blueprint_id,
            rollout_id=rollout_id,
            request_options=request_options,
        )
        return _response.data

    async def list_patches(
        self, blueprint_id: BlueprintId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ListPatchesResponse:
        """
        List all patches for a blueprint.

        Parameters
        ----------
        blueprint_id : BlueprintId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListPatchesResponse
            List of patches

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.patches.list_patches(
                blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_patches(blueprint_id, request_options=request_options)
        return _response.data

    async def create_patch(
        self,
        blueprint_id_path_param: BlueprintId,
        *,
        blueprint_id: BlueprintId,
        rollout_id: str,
        source_org_id: str,
        name: str,
        resources: typing.Sequence[PatchResourceDiff],
        description: typing.Optional[str] = OMIT,
        changelog: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BlueprintPatch:
        """
        Create a new patch for a blueprint.

        Parameters
        ----------
        blueprint_id_path_param : BlueprintId

        blueprint_id : BlueprintId

        rollout_id : str

        source_org_id : str

        name : str

        resources : typing.Sequence[PatchResourceDiff]

        description : typing.Optional[str]

        changelog : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BlueprintPatch
            Patch created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, PatchResourceDiff

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.patches.create_patch(
                blueprint_id_path_param="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
                blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
                rollout_id="rollout_id",
                source_org_id="source_org_id",
                name="name",
                resources=[PatchResourceDiff()],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_patch(
            blueprint_id_path_param,
            blueprint_id=blueprint_id,
            rollout_id=rollout_id,
            source_org_id=source_org_id,
            name=name,
            resources=resources,
            description=description,
            changelog=changelog,
            request_options=request_options,
        )
        return _response.data

    async def get_patch(
        self, blueprint_id: BlueprintId, patch_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BlueprintPatchWithResults:
        """
        Get a patch by ID, including per-org execution results.

        Parameters
        ----------
        blueprint_id : BlueprintId

        patch_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BlueprintPatchWithResults
            Patch details

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.patches.get_patch(
                blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
                patch_id="patch_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_patch(blueprint_id, patch_id, request_options=request_options)
        return _response.data

    async def apply_patch(
        self,
        blueprint_id: BlueprintId,
        patch_id: str,
        *,
        org_id: str,
        org_name: str,
        dest_blueprint_id: str,
        dest_org_id: typing.Optional[str] = OMIT,
        destination_auth_token: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OrgPatchExecution:
        """
        Apply a patch to a single destination org.

        Parameters
        ----------
        blueprint_id : BlueprintId

        patch_id : str

        org_id : str

        org_name : str

        dest_blueprint_id : str

        dest_org_id : typing.Optional[str]

        destination_auth_token : typing.Optional[str]
            Auth token with access to the destination org (e.g. pipeline token)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OrgPatchExecution
            Patch execution result

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.patches.apply_patch(
                blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
                patch_id="patch_id",
                org_id="org_id",
                org_name="org_name",
                dest_blueprint_id="dest_blueprint_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.apply_patch(
            blueprint_id,
            patch_id,
            org_id=org_id,
            org_name=org_name,
            dest_blueprint_id=dest_blueprint_id,
            dest_org_id=dest_org_id,
            destination_auth_token=destination_auth_token,
            request_options=request_options,
        )
        return _response.data

    async def retry_patch_org(
        self,
        blueprint_id: BlueprintId,
        patch_id: str,
        org_id: str,
        *,
        org_name: typing.Optional[str] = OMIT,
        dest_blueprint_id: typing.Optional[str] = OMIT,
        destination_auth_token: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OrgPatchExecution:
        """
        Retry a failed patch execution for a specific org.

        Parameters
        ----------
        blueprint_id : BlueprintId

        patch_id : str

        org_id : str

        org_name : typing.Optional[str]

        dest_blueprint_id : typing.Optional[str]

        destination_auth_token : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OrgPatchExecution
            Retry execution result

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.patches.retry_patch_org(
                blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
                patch_id="patch_id",
                org_id="org_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.retry_patch_org(
            blueprint_id,
            patch_id,
            org_id,
            org_name=org_name,
            dest_blueprint_id=dest_blueprint_id,
            destination_auth_token=destination_auth_token,
            request_options=request_options,
        )
        return _response.data



import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.job_id import JobId
from ..types.resource_replacement import ResourceReplacement
from .raw_client import AsyncRawImportClient, RawImportClient
from .types.apply_plan_response import ApplyPlanResponse
from .types.create_plan_request import CreatePlanRequest
from .types.create_plan_response import CreatePlanResponse
from .types.upload_manifest_response import UploadManifestResponse


OMIT = typing.cast(typing.Any, ...)


class ImportClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawImportClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawImportClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawImportClient
        """
        return self._raw_client

    def upload_manifest(
        self, *, filename: str, request_options: typing.Optional[RequestOptions] = None
    ) -> UploadManifestResponse:
        """
        Create pre-signed S3 URL to upload a manifest file.

        Parameters
        ----------
        filename : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UploadManifestResponse
            Pre-signed URL for POST / PUT upload

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.import_.upload_manifest(
            filename="example.manifest.zip",
        )
        """
        _response = self._raw_client.upload_manifest(filename=filename, request_options=request_options)
        return _response.data

    def create_plan(
        self, *, request: CreatePlanRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> CreatePlanResponse:
        """
        Creates a new import job from an uploaded manifest file and returns the plan.

        Creates an updated plan for an installed manifest when `manifest_id` is passed

        Parameters
        ----------
        request : CreatePlanRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreatePlanResponse
            Created Import Job ID

        Examples
        --------
        from fern.import_ import CreatePlanRequestS3Ref, CreatePlanRequestS3RefS3Ref

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.import_.create_plan(
            request=CreatePlanRequestS3Ref(
                s3ref=CreatePlanRequestS3RefS3Ref(
                    bucket="blueprint-manifest-prod-blueprintsv2bucket-sybpsryropzw",
                    key="templates/main.tf",
                ),
            ),
        )
        """
        _response = self._raw_client.create_plan(request=request, request_options=request_options)
        return _response.data

    def apply_plan(
        self,
        job_id: JobId,
        *,
        resources_to_ignore: typing.Optional[typing.Sequence[str]] = OMIT,
        resource_replacements: typing.Optional[typing.Sequence[ResourceReplacement]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApplyPlanResponse:
        """
        Apply a plan returned by `createPlan`.

        Parameters
        ----------
        job_id : JobId
            ID of an import or export job

        resources_to_ignore : typing.Optional[typing.Sequence[str]]
            List of resources to ignore changes for

        resource_replacements : typing.Optional[typing.Sequence[ResourceReplacement]]
            List of resource replacements to apply during import

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApplyPlanResponse
            Applied Import Job ID

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.import_.apply_plan(
            job_id="4854bb2a-94f9-424d-a968-3fb17fb0bf89",
        )
        """
        _response = self._raw_client.apply_plan(
            job_id,
            resources_to_ignore=resources_to_ignore,
            resource_replacements=resource_replacements,
            request_options=request_options,
        )
        return _response.data


class AsyncImportClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawImportClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawImportClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawImportClient
        """
        return self._raw_client

    async def upload_manifest(
        self, *, filename: str, request_options: typing.Optional[RequestOptions] = None
    ) -> UploadManifestResponse:
        """
        Create pre-signed S3 URL to upload a manifest file.

        Parameters
        ----------
        filename : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UploadManifestResponse
            Pre-signed URL for POST / PUT upload

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.import_.upload_manifest(
                filename="example.manifest.zip",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.upload_manifest(filename=filename, request_options=request_options)
        return _response.data

    async def create_plan(
        self, *, request: CreatePlanRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> CreatePlanResponse:
        """
        Creates a new import job from an uploaded manifest file and returns the plan.

        Creates an updated plan for an installed manifest when `manifest_id` is passed

        Parameters
        ----------
        request : CreatePlanRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreatePlanResponse
            Created Import Job ID

        Examples
        --------
        import asyncio

        from fern.import_ import CreatePlanRequestS3Ref, CreatePlanRequestS3RefS3Ref

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.import_.create_plan(
                request=CreatePlanRequestS3Ref(
                    s3ref=CreatePlanRequestS3RefS3Ref(
                        bucket="blueprint-manifest-prod-blueprintsv2bucket-sybpsryropzw",
                        key="templates/main.tf",
                    ),
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_plan(request=request, request_options=request_options)
        return _response.data

    async def apply_plan(
        self,
        job_id: JobId,
        *,
        resources_to_ignore: typing.Optional[typing.Sequence[str]] = OMIT,
        resource_replacements: typing.Optional[typing.Sequence[ResourceReplacement]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApplyPlanResponse:
        """
        Apply a plan returned by `createPlan`.

        Parameters
        ----------
        job_id : JobId
            ID of an import or export job

        resources_to_ignore : typing.Optional[typing.Sequence[str]]
            List of resources to ignore changes for

        resource_replacements : typing.Optional[typing.Sequence[ResourceReplacement]]
            List of resource replacements to apply during import

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApplyPlanResponse
            Applied Import Job ID

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.import_.apply_plan(
                job_id="4854bb2a-94f9-424d-a968-3fb17fb0bf89",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.apply_plan(
            job_id,
            resources_to_ignore=resources_to_ignore,
            resource_replacements=resource_replacements,
            request_options=request_options,
        )
        return _response.data



import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.job_id import JobId
from .raw_client import AsyncRawExportClient, RawExportClient
from .types.create_export_request_resources_item import CreateExportRequestResourcesItem
from .types.create_export_response import CreateExportResponse
from .types.export_manifest_request_language import ExportManifestRequestLanguage
from .types.export_manifest_request_metadata import ExportManifestRequestMetadata
from .types.export_manifest_response import ExportManifestResponse


OMIT = typing.cast(typing.Any, ...)


class ExportClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawExportClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawExportClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawExportClient
        """
        return self._raw_client

    def create_export(
        self,
        *,
        resources: typing.Sequence[CreateExportRequestResourcesItem],
        job_id: typing.Optional[JobId] = OMIT,
        is_exporting_multiple_resources: typing.Optional[bool] = OMIT,
        pipeline_id: typing.Optional[str] = OMIT,
        manifest_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateExportResponse:
        """
        Creates a new Export Job with a list of available resources to export from the passed root resource.

        Multiple root resources can be added by calling this multiple times with the same jobId

        Parameters
        ----------
        resources : typing.Sequence[CreateExportRequestResourcesItem]

        job_id : typing.Optional[JobId]

        is_exporting_multiple_resources : typing.Optional[bool]
            Temporary flag to indicate if multiple resources are being exported

        pipeline_id : typing.Optional[str]
            Pipeline ID selected when doing the sandbox sync

        manifest_id : typing.Optional[str]
            ID of the installed manifest to load the resource addresses from

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateExportResponse
            Created Export Job ID

        Examples
        --------
        from fern.export import CreateExportRequestResourcesItem

        from fern import FernApi, ResourceNodeType

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.export.create_export(
            resources=[
                CreateExportRequestResourcesItem(
                    type=ResourceNodeType.DESIGNBUILDER,
                    id="id",
                )
            ],
        )
        """
        _response = self._raw_client.create_export(
            resources=resources,
            job_id=job_id,
            is_exporting_multiple_resources=is_exporting_multiple_resources,
            pipeline_id=pipeline_id,
            manifest_id=manifest_id,
            request_options=request_options,
        )
        return _response.data

    def manifest(
        self,
        job_id: JobId,
        *,
        selected_resource_ids: typing.Sequence[str],
        resource_name: str,
        metadata: typing.Optional[ExportManifestRequestMetadata] = OMIT,
        is_exporting_multiple_resources: typing.Optional[bool] = OMIT,
        generate_ai_summary: typing.Optional[bool] = OMIT,
        language: typing.Optional[ExportManifestRequestLanguage] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ExportManifestResponse:
        """
        Triggers exporting a manifest file using selected resoruce ids for a job created with `createExportJob`

        Parameters
        ----------
        job_id : JobId
            ID of an import or export job

        selected_resource_ids : typing.Sequence[str]
            An array of resource IDs to export

        resource_name : str

        metadata : typing.Optional[ExportManifestRequestMetadata]

        is_exporting_multiple_resources : typing.Optional[bool]
            Temporary flag to indicate if multiple resources are being exported

        generate_ai_summary : typing.Optional[bool]

        language : typing.Optional[ExportManifestRequestLanguage]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ExportManifestResponse
            Export Job ID

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.export.manifest(
            job_id="4854bb2a-94f9-424d-a968-3fb17fb0bf89",
            selected_resource_ids=["selectedResourceIds"],
            resource_name="journey_HouseConnectionJourney",
        )
        """
        _response = self._raw_client.manifest(
            job_id,
            selected_resource_ids=selected_resource_ids,
            resource_name=resource_name,
            metadata=metadata,
            is_exporting_multiple_resources=is_exporting_multiple_resources,
            generate_ai_summary=generate_ai_summary,
            language=language,
            request_options=request_options,
        )
        return _response.data


class AsyncExportClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawExportClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawExportClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawExportClient
        """
        return self._raw_client

    async def create_export(
        self,
        *,
        resources: typing.Sequence[CreateExportRequestResourcesItem],
        job_id: typing.Optional[JobId] = OMIT,
        is_exporting_multiple_resources: typing.Optional[bool] = OMIT,
        pipeline_id: typing.Optional[str] = OMIT,
        manifest_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateExportResponse:
        """
        Creates a new Export Job with a list of available resources to export from the passed root resource.

        Multiple root resources can be added by calling this multiple times with the same jobId

        Parameters
        ----------
        resources : typing.Sequence[CreateExportRequestResourcesItem]

        job_id : typing.Optional[JobId]

        is_exporting_multiple_resources : typing.Optional[bool]
            Temporary flag to indicate if multiple resources are being exported

        pipeline_id : typing.Optional[str]
            Pipeline ID selected when doing the sandbox sync

        manifest_id : typing.Optional[str]
            ID of the installed manifest to load the resource addresses from

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateExportResponse
            Created Export Job ID

        Examples
        --------
        import asyncio

        from fern.export import CreateExportRequestResourcesItem

        from fern import AsyncFernApi, ResourceNodeType

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.export.create_export(
                resources=[
                    CreateExportRequestResourcesItem(
                        type=ResourceNodeType.DESIGNBUILDER,
                        id="id",
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_export(
            resources=resources,
            job_id=job_id,
            is_exporting_multiple_resources=is_exporting_multiple_resources,
            pipeline_id=pipeline_id,
            manifest_id=manifest_id,
            request_options=request_options,
        )
        return _response.data

    async def manifest(
        self,
        job_id: JobId,
        *,
        selected_resource_ids: typing.Sequence[str],
        resource_name: str,
        metadata: typing.Optional[ExportManifestRequestMetadata] = OMIT,
        is_exporting_multiple_resources: typing.Optional[bool] = OMIT,
        generate_ai_summary: typing.Optional[bool] = OMIT,
        language: typing.Optional[ExportManifestRequestLanguage] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ExportManifestResponse:
        """
        Triggers exporting a manifest file using selected resoruce ids for a job created with `createExportJob`

        Parameters
        ----------
        job_id : JobId
            ID of an import or export job

        selected_resource_ids : typing.Sequence[str]
            An array of resource IDs to export

        resource_name : str

        metadata : typing.Optional[ExportManifestRequestMetadata]

        is_exporting_multiple_resources : typing.Optional[bool]
            Temporary flag to indicate if multiple resources are being exported

        generate_ai_summary : typing.Optional[bool]

        language : typing.Optional[ExportManifestRequestLanguage]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ExportManifestResponse
            Export Job ID

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.export.manifest(
                job_id="4854bb2a-94f9-424d-a968-3fb17fb0bf89",
                selected_resource_ids=["selectedResourceIds"],
                resource_name="journey_HouseConnectionJourney",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.manifest(
            job_id,
            selected_resource_ids=selected_resource_ids,
            resource_name=resource_name,
            metadata=metadata,
            is_exporting_multiple_resources=is_exporting_multiple_resources,
            generate_ai_summary=generate_ai_summary,
            language=language,
            request_options=request_options,
        )
        return _response.data

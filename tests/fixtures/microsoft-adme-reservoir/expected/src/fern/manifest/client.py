

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.acl_dto import AclDto
from ..types.legaltags_dto import LegaltagsDto
from ..types.technical_assurance_dto import TechnicalAssuranceDto
from .raw_client import AsyncRawManifestClient, RawManifestClient
from .types.objects_manifest_api_get_manifest_response_item import ObjectsManifestApiGetManifestResponseItem


OMIT = typing.cast(typing.Any, ...)


class ManifestClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawManifestClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawManifestClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawManifestClient
        """
        return self._raw_client

    def objects_manifest_api_get_manifest(
        self,
        *,
        uris: typing.Sequence[str],
        acl: typing.Optional[AclDto] = OMIT,
        create_missing_references: typing.Optional[bool] = OMIT,
        file_collection: typing.Optional[str] = OMIT,
        legal: typing.Optional[LegaltagsDto] = OMIT,
        tags: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        technical_assurances: typing.Optional[typing.Sequence[TechnicalAssuranceDto]] = OMIT,
        type_patterns: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[ObjectsManifestApiGetManifestResponseItem]:
        """
        Create the OSDU manifest for several resources.

        Parameters
        ----------
        uris : typing.Sequence[str]
            Uris of resources or dataspaces to generate a manifest for.

        acl : typing.Optional[AclDto]
            OSDU access control list information to apply.

        create_missing_references : typing.Optional[bool]
            If true, an entry corresponding to all references not currently present in OSDU storage will be added, else missing references will be added to an error list.

        file_collection : typing.Optional[str]
            When resources also included in file, provide file information to be added to manifest resources.

        legal : typing.Optional[LegaltagsDto]
            OSDU legal information to apply.

        tags : typing.Optional[typing.Dict[str, typing.Any]]
            Additional tags to add to all resources.

        technical_assurances : typing.Optional[typing.Sequence[TechnicalAssuranceDto]]
            Technical Assurance information.

        type_patterns : typing.Optional[typing.Sequence[str]]
            Energistics types to restrict search against when indexing entire dataspaces, accept * and . wildcard.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ObjectsManifestApiGetManifestResponseItem]
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            data_partition_id="YOUR_DATA_PARTITION_ID",
            token="YOUR_TOKEN",
        )
        client.manifest.objects_manifest_api_get_manifest(
            uris=[
                "eml:///dataspace('demo/Volve')/resqml20.obj_TriangulatedSetRepresentation(a3f31b20-c93a-4682-8f6c-71be087202a4)",
                "eml:///dataspace('demo/Volve')/resqml20.obj_ContinuousProperty(1615d8d2-2a2d-482c-885e-14225b89e90c)",
            ],
        )
        """
        _response = self._raw_client.objects_manifest_api_get_manifest(
            uris=uris,
            acl=acl,
            create_missing_references=create_missing_references,
            file_collection=file_collection,
            legal=legal,
            tags=tags,
            technical_assurances=technical_assurances,
            type_patterns=type_patterns,
            request_options=request_options,
        )
        return _response.data


class AsyncManifestClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawManifestClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawManifestClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawManifestClient
        """
        return self._raw_client

    async def objects_manifest_api_get_manifest(
        self,
        *,
        uris: typing.Sequence[str],
        acl: typing.Optional[AclDto] = OMIT,
        create_missing_references: typing.Optional[bool] = OMIT,
        file_collection: typing.Optional[str] = OMIT,
        legal: typing.Optional[LegaltagsDto] = OMIT,
        tags: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        technical_assurances: typing.Optional[typing.Sequence[TechnicalAssuranceDto]] = OMIT,
        type_patterns: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[ObjectsManifestApiGetManifestResponseItem]:
        """
        Create the OSDU manifest for several resources.

        Parameters
        ----------
        uris : typing.Sequence[str]
            Uris of resources or dataspaces to generate a manifest for.

        acl : typing.Optional[AclDto]
            OSDU access control list information to apply.

        create_missing_references : typing.Optional[bool]
            If true, an entry corresponding to all references not currently present in OSDU storage will be added, else missing references will be added to an error list.

        file_collection : typing.Optional[str]
            When resources also included in file, provide file information to be added to manifest resources.

        legal : typing.Optional[LegaltagsDto]
            OSDU legal information to apply.

        tags : typing.Optional[typing.Dict[str, typing.Any]]
            Additional tags to add to all resources.

        technical_assurances : typing.Optional[typing.Sequence[TechnicalAssuranceDto]]
            Technical Assurance information.

        type_patterns : typing.Optional[typing.Sequence[str]]
            Energistics types to restrict search against when indexing entire dataspaces, accept * and . wildcard.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ObjectsManifestApiGetManifestResponseItem]
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            data_partition_id="YOUR_DATA_PARTITION_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.manifest.objects_manifest_api_get_manifest(
                uris=[
                    "eml:///dataspace('demo/Volve')/resqml20.obj_TriangulatedSetRepresentation(a3f31b20-c93a-4682-8f6c-71be087202a4)",
                    "eml:///dataspace('demo/Volve')/resqml20.obj_ContinuousProperty(1615d8d2-2a2d-482c-885e-14225b89e90c)",
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.objects_manifest_api_get_manifest(
            uris=uris,
            acl=acl,
            create_missing_references=create_missing_references,
            file_collection=file_collection,
            legal=legal,
            tags=tags,
            technical_assurances=technical_assurances,
            type_patterns=type_patterns,
            request_options=request_options,
        )
        return _response.data



import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.manifest import Manifest
from ..types.manifest_id import ManifestId
from .raw_client import AsyncRawManifestsClient, RawManifestsClient
from .types.list_installed_manifests_response import ListInstalledManifestsResponse
from .types.put_manifest_payload_deployed_to_item import PutManifestPayloadDeployedToItem


OMIT = typing.cast(typing.Any, ...)


class ManifestsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawManifestsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawManifestsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawManifestsClient
        """
        return self._raw_client

    def list_installed_manifests(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ListInstalledManifestsResponse:
        """
        List Blueprint Manifests installed to the organization

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListInstalledManifestsResponse
            Installed Blueprint Manifests in the organization

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.manifests.list_installed_manifests()
        """
        _response = self._raw_client.list_installed_manifests(request_options=request_options)
        return _response.data

    def get_manifest(
        self, manifest_id: ManifestId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Manifest:
        """
        Get installed Manifest by ID

        Parameters
        ----------
        manifest_id : ManifestId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Manifest
            Installed Blueprint Manifest in the Organization

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.manifests.get_manifest(
            manifest_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
        )
        """
        _response = self._raw_client.get_manifest(manifest_id, request_options=request_options)
        return _response.data

    def update_manifest(
        self,
        manifest_id: ManifestId,
        *,
        source_blueprint_name: typing.Optional[str] = OMIT,
        markdown: typing.Optional[str] = OMIT,
        ready_resources: typing.Optional[typing.Sequence[str]] = OMIT,
        deployed_to: typing.Optional[typing.Sequence[PutManifestPayloadDeployedToItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Manifest:
        """
        Update an installed manifest

        Parameters
        ----------
        manifest_id : ManifestId

        source_blueprint_name : typing.Optional[str]
            Name of the source blueprint

        markdown : typing.Optional[str]
            Markdown content of the manifest

        ready_resources : typing.Optional[typing.Sequence[str]]
            Array of ids of resources selected to be ready by the user

        deployed_to : typing.Optional[typing.Sequence[PutManifestPayloadDeployedToItem]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Manifest
            The updated Manifest

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.manifests.update_manifest(
            manifest_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
        )
        """
        _response = self._raw_client.update_manifest(
            manifest_id,
            source_blueprint_name=source_blueprint_name,
            markdown=markdown,
            ready_resources=ready_resources,
            deployed_to=deployed_to,
            request_options=request_options,
        )
        return _response.data

    def delete_manifest(
        self, manifest_id: ManifestId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Manifest:
        """
        Remove installed manifest from the org

        Note that this does not delete the installed resources of the Manifest!

        Parameters
        ----------
        manifest_id : ManifestId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Manifest
            The deleted Manifest

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.manifests.delete_manifest(
            manifest_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
        )
        """
        _response = self._raw_client.delete_manifest(manifest_id, request_options=request_options)
        return _response.data


class AsyncManifestsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawManifestsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawManifestsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawManifestsClient
        """
        return self._raw_client

    async def list_installed_manifests(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ListInstalledManifestsResponse:
        """
        List Blueprint Manifests installed to the organization

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListInstalledManifestsResponse
            Installed Blueprint Manifests in the organization

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.manifests.list_installed_manifests()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_installed_manifests(request_options=request_options)
        return _response.data

    async def get_manifest(
        self, manifest_id: ManifestId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Manifest:
        """
        Get installed Manifest by ID

        Parameters
        ----------
        manifest_id : ManifestId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Manifest
            Installed Blueprint Manifest in the Organization

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.manifests.get_manifest(
                manifest_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_manifest(manifest_id, request_options=request_options)
        return _response.data

    async def update_manifest(
        self,
        manifest_id: ManifestId,
        *,
        source_blueprint_name: typing.Optional[str] = OMIT,
        markdown: typing.Optional[str] = OMIT,
        ready_resources: typing.Optional[typing.Sequence[str]] = OMIT,
        deployed_to: typing.Optional[typing.Sequence[PutManifestPayloadDeployedToItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Manifest:
        """
        Update an installed manifest

        Parameters
        ----------
        manifest_id : ManifestId

        source_blueprint_name : typing.Optional[str]
            Name of the source blueprint

        markdown : typing.Optional[str]
            Markdown content of the manifest

        ready_resources : typing.Optional[typing.Sequence[str]]
            Array of ids of resources selected to be ready by the user

        deployed_to : typing.Optional[typing.Sequence[PutManifestPayloadDeployedToItem]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Manifest
            The updated Manifest

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.manifests.update_manifest(
                manifest_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_manifest(
            manifest_id,
            source_blueprint_name=source_blueprint_name,
            markdown=markdown,
            ready_resources=ready_resources,
            deployed_to=deployed_to,
            request_options=request_options,
        )
        return _response.data

    async def delete_manifest(
        self, manifest_id: ManifestId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Manifest:
        """
        Remove installed manifest from the org

        Note that this does not delete the installed resources of the Manifest!

        Parameters
        ----------
        manifest_id : ManifestId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Manifest
            The deleted Manifest

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.manifests.delete_manifest(
                manifest_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_manifest(manifest_id, request_options=request_options)
        return _response.data

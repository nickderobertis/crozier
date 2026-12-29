

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.htc_image_status import HtcImageStatus
from ..types.htc_images import HtcImages
from ..types.htc_repository import HtcRepository
from .raw_client import AsyncRawContainerRegistryResourceClient, RawContainerRegistryResourceClient


class ContainerRegistryResourceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawContainerRegistryResourceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawContainerRegistryResourceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawContainerRegistryResourceClient
        """
        return self._raw_client

    def get_all_images(self, project_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> HtcImages:
        """
        This endpoint will list all images for a project

        Parameters
        ----------
        project_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HtcImages
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.container_registry_resource.get_all_images(
            project_id="projectId",
        )
        """
        _response = self._raw_client.get_all_images(project_id, request_options=request_options)
        return _response.data

    def get_image_status(
        self, project_id: str, image_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HtcImageStatus:
        """
        Retrieves the current status of an image across cloud providers. The status indicates whether the image is ready for use or still being processed. Returns READY when the image is available in all cloud providers, PENDING while the image is being replicated, and a 404 if the image does not exist.

        Parameters
        ----------
        project_id : str

        image_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HtcImageStatus
            Successfully retrieved image status

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.container_registry_resource.get_image_status(
            project_id="projectId",
            image_name="imageName",
        )
        """
        _response = self._raw_client.get_image_status(project_id, image_name, request_options=request_options)
        return _response.data

    def create_a_private_repo(
        self, project_id: str, repo_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HtcRepository:
        """
        This endpoint will create a private container repository belonging to this project

        Private container registries are collections of repositories, and private repositories are collections of container images. These images are referenced when running jobs within this project. In order to upload an image to a repository, you will need the `registryURI`, the `repositoryName`, and the token (see `/htc/projects/:projectId/container-registry/token`).

        Parameters
        ----------
        project_id : str

        repo_name : str
            must match the regex '(?:[a-z0-9]+(?:[._-][a-z0-9]+)* /)*[a-z0-9]+(?:[._-][a-z0-9]+)*'

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HtcRepository
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.container_registry_resource.create_a_private_repo(
            project_id="projectId",
            repo_name="repoName",
        )
        """
        _response = self._raw_client.create_a_private_repo(project_id, repo_name, request_options=request_options)
        return _response.data

    def get_container_registry_token(
        self, project_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        This endpoint will get a container registry authorization token.

         To use this token run `docker login --username AWS --password {TOKEN} {CONTAINER_REGISTRY_DOMAIN}`.

        e.g. `docker login --username AWS --password "eyJwYXlsb2FkIjoiZHhtSzJuQ0x..." 183929446192.dkr.ecr.us-west-2.amazonaws.com`

        Parameters
        ----------
        project_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.container_registry_resource.get_container_registry_token(
            project_id="projectId",
        )
        """
        _response = self._raw_client.get_container_registry_token(project_id, request_options=request_options)
        return _response.data


class AsyncContainerRegistryResourceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawContainerRegistryResourceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawContainerRegistryResourceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawContainerRegistryResourceClient
        """
        return self._raw_client

    async def get_all_images(
        self, project_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HtcImages:
        """
        This endpoint will list all images for a project

        Parameters
        ----------
        project_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HtcImages
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.container_registry_resource.get_all_images(
                project_id="projectId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_images(project_id, request_options=request_options)
        return _response.data

    async def get_image_status(
        self, project_id: str, image_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HtcImageStatus:
        """
        Retrieves the current status of an image across cloud providers. The status indicates whether the image is ready for use or still being processed. Returns READY when the image is available in all cloud providers, PENDING while the image is being replicated, and a 404 if the image does not exist.

        Parameters
        ----------
        project_id : str

        image_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HtcImageStatus
            Successfully retrieved image status

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.container_registry_resource.get_image_status(
                project_id="projectId",
                image_name="imageName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_image_status(project_id, image_name, request_options=request_options)
        return _response.data

    async def create_a_private_repo(
        self, project_id: str, repo_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HtcRepository:
        """
        This endpoint will create a private container repository belonging to this project

        Private container registries are collections of repositories, and private repositories are collections of container images. These images are referenced when running jobs within this project. In order to upload an image to a repository, you will need the `registryURI`, the `repositoryName`, and the token (see `/htc/projects/:projectId/container-registry/token`).

        Parameters
        ----------
        project_id : str

        repo_name : str
            must match the regex '(?:[a-z0-9]+(?:[._-][a-z0-9]+)* /)*[a-z0-9]+(?:[._-][a-z0-9]+)*'

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HtcRepository
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.container_registry_resource.create_a_private_repo(
                project_id="projectId",
                repo_name="repoName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_a_private_repo(project_id, repo_name, request_options=request_options)
        return _response.data

    async def get_container_registry_token(
        self, project_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        This endpoint will get a container registry authorization token.

         To use this token run `docker login --username AWS --password {TOKEN} {CONTAINER_REGISTRY_DOMAIN}`.

        e.g. `docker login --username AWS --password "eyJwYXlsb2FkIjoiZHhtSzJuQ0x..." 183929446192.dkr.ecr.us-west-2.amazonaws.com`

        Parameters
        ----------
        project_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.container_registry_resource.get_container_registry_token(
                project_id="projectId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_container_registry_token(project_id, request_options=request_options)
        return _response.data

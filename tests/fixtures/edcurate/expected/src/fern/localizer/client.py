

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.artifact_list_response import ArtifactListResponse
from ..types.generated_artifact_response import GeneratedArtifactResponse
from ..types.generation_options import GenerationOptions
from .raw_client import AsyncRawLocalizerClient, RawLocalizerClient
from .types.generate_artifact_request_artifact_type import GenerateArtifactRequestArtifactType


OMIT = typing.cast(typing.Any, ...)


class LocalizerClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawLocalizerClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawLocalizerClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawLocalizerClient
        """
        return self._raw_client

    def generate_artifact_endpoint(
        self,
        *,
        preset_id: str,
        saved_resource_ids: typing.Sequence[str],
        artifact_type: GenerateArtifactRequestArtifactType,
        options: typing.Optional[GenerationOptions] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GeneratedArtifactResponse:
        """
        Generate a learning artifact from saved resources via NotebookLM.

        Parameters
        ----------
        preset_id : str

        saved_resource_ids : typing.Sequence[str]

        artifact_type : GenerateArtifactRequestArtifactType

        options : typing.Optional[GenerationOptions]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GeneratedArtifactResponse
            Successful Response

        Examples
        --------
        from fern.localizer import GenerateArtifactRequestArtifactType

        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.localizer.generate_artifact_endpoint(
            preset_id="preset_id",
            saved_resource_ids=["saved_resource_ids"],
            artifact_type=GenerateArtifactRequestArtifactType.QUIZ,
        )
        """
        _response = self._raw_client.generate_artifact_endpoint(
            preset_id=preset_id,
            saved_resource_ids=saved_resource_ids,
            artifact_type=artifact_type,
            options=options,
            request_options=request_options,
        )
        return _response.data

    def list_artifacts_endpoint(
        self, *, preset_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ArtifactListResponse:
        """
        List generated artifacts for a preset.

        Parameters
        ----------
        preset_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ArtifactListResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.localizer.list_artifacts_endpoint(
            preset_id="preset_id",
        )
        """
        _response = self._raw_client.list_artifacts_endpoint(preset_id=preset_id, request_options=request_options)
        return _response.data

    def get_artifact_endpoint(
        self, artifact_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GeneratedArtifactResponse:
        """
        Get a single generated artifact.

        Parameters
        ----------
        artifact_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GeneratedArtifactResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.localizer.get_artifact_endpoint(
            artifact_id="artifact_id",
        )
        """
        _response = self._raw_client.get_artifact_endpoint(artifact_id, request_options=request_options)
        return _response.data

    def delete_artifact_endpoint(
        self, artifact_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete a generated artifact.

        Parameters
        ----------
        artifact_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.localizer.delete_artifact_endpoint(
            artifact_id="artifact_id",
        )
        """
        _response = self._raw_client.delete_artifact_endpoint(artifact_id, request_options=request_options)
        return _response.data


class AsyncLocalizerClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawLocalizerClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawLocalizerClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawLocalizerClient
        """
        return self._raw_client

    async def generate_artifact_endpoint(
        self,
        *,
        preset_id: str,
        saved_resource_ids: typing.Sequence[str],
        artifact_type: GenerateArtifactRequestArtifactType,
        options: typing.Optional[GenerationOptions] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GeneratedArtifactResponse:
        """
        Generate a learning artifact from saved resources via NotebookLM.

        Parameters
        ----------
        preset_id : str

        saved_resource_ids : typing.Sequence[str]

        artifact_type : GenerateArtifactRequestArtifactType

        options : typing.Optional[GenerationOptions]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GeneratedArtifactResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern.localizer import GenerateArtifactRequestArtifactType

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.localizer.generate_artifact_endpoint(
                preset_id="preset_id",
                saved_resource_ids=["saved_resource_ids"],
                artifact_type=GenerateArtifactRequestArtifactType.QUIZ,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.generate_artifact_endpoint(
            preset_id=preset_id,
            saved_resource_ids=saved_resource_ids,
            artifact_type=artifact_type,
            options=options,
            request_options=request_options,
        )
        return _response.data

    async def list_artifacts_endpoint(
        self, *, preset_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ArtifactListResponse:
        """
        List generated artifacts for a preset.

        Parameters
        ----------
        preset_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ArtifactListResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.localizer.list_artifacts_endpoint(
                preset_id="preset_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_artifacts_endpoint(preset_id=preset_id, request_options=request_options)
        return _response.data

    async def get_artifact_endpoint(
        self, artifact_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GeneratedArtifactResponse:
        """
        Get a single generated artifact.

        Parameters
        ----------
        artifact_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GeneratedArtifactResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.localizer.get_artifact_endpoint(
                artifact_id="artifact_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_artifact_endpoint(artifact_id, request_options=request_options)
        return _response.data

    async def delete_artifact_endpoint(
        self, artifact_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete a generated artifact.

        Parameters
        ----------
        artifact_id : str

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.localizer.delete_artifact_endpoint(
                artifact_id="artifact_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_artifact_endpoint(artifact_id, request_options=request_options)
        return _response.data



import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.artifact import Artifact
from .raw_client import AsyncRawArtifactsClient, RawArtifactsClient
from .types.download_artifact_request_archive_format import DownloadArtifactRequestArchiveFormat
from .types.list_artifacts_for_repo_response import ListArtifactsForRepoResponse
from .types.list_workflow_run_artifacts_response import ListWorkflowRunArtifactsResponse


class ArtifactsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawArtifactsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawArtifactsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawArtifactsClient
        """
        return self._raw_client

    def list_artifacts_for_repo(
        self,
        owner: str,
        repo: str,
        *,
        name: typing.Optional[str] = None,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListArtifactsForRepoResponse:
        """
        Lists all artifacts for a repository.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        name : typing.Optional[str]

        per_page : typing.Optional[int]
            The number of results per page (max 100).

        page : typing.Optional[int]
            The page number of the results to fetch.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListArtifactsForRepoResponse
            Successfully retrieved artifacts

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.artifacts.list_artifacts_for_repo(
            owner="owner",
            repo="repo",
            name="Example Title",
        )
        """
        _response = self._raw_client.list_artifacts_for_repo(
            owner, repo, name=name, per_page=per_page, page=page, request_options=request_options
        )
        return _response.data

    def get_artifact(
        self, owner: str, repo: str, artifact_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Artifact:
        """
        Gets a specific artifact for a workflow run.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        artifact_id : int
            The unique identifier of the artifact.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Artifact
            Successfully retrieved artifact

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.artifacts.get_artifact(
            owner="owner",
            repo="repo",
            artifact_id=1,
        )
        """
        _response = self._raw_client.get_artifact(owner, repo, artifact_id, request_options=request_options)
        return _response.data

    def delete_artifact(
        self, owner: str, repo: str, artifact_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Deletes an artifact for a workflow run.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        artifact_id : int
            The unique identifier of the artifact.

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
        client.artifacts.delete_artifact(
            owner="owner",
            repo="repo",
            artifact_id=1,
        )
        """
        _response = self._raw_client.delete_artifact(owner, repo, artifact_id, request_options=request_options)
        return _response.data

    def download_artifact(
        self,
        owner: str,
        repo: str,
        artifact_id: int,
        archive_format: DownloadArtifactRequestArchiveFormat,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Gets a redirect URL to download an archive for a repository. The archive_format must be zip.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        artifact_id : int
            The unique identifier of the artifact.

        archive_format : DownloadArtifactRequestArchiveFormat

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern.artifacts import DownloadArtifactRequestArchiveFormat

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.artifacts.download_artifact(
            owner="owner",
            repo="repo",
            artifact_id=1,
            archive_format=DownloadArtifactRequestArchiveFormat.ZIP,
        )
        """
        _response = self._raw_client.download_artifact(
            owner, repo, artifact_id, archive_format, request_options=request_options
        )
        return _response.data

    def list_workflow_run_artifacts(
        self,
        owner: str,
        repo: str,
        run_id: int,
        *,
        name: typing.Optional[str] = None,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListWorkflowRunArtifactsResponse:
        """
        Lists artifacts for a workflow run.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        run_id : int
            The unique identifier of the workflow run.

        name : typing.Optional[str]

        per_page : typing.Optional[int]
            The number of results per page (max 100).

        page : typing.Optional[int]
            The page number of the results to fetch.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListWorkflowRunArtifactsResponse
            Successfully retrieved artifacts

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.artifacts.list_workflow_run_artifacts(
            owner="owner",
            repo="repo",
            run_id=1,
            name="Example Title",
        )
        """
        _response = self._raw_client.list_workflow_run_artifacts(
            owner, repo, run_id, name=name, per_page=per_page, page=page, request_options=request_options
        )
        return _response.data


class AsyncArtifactsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawArtifactsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawArtifactsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawArtifactsClient
        """
        return self._raw_client

    async def list_artifacts_for_repo(
        self,
        owner: str,
        repo: str,
        *,
        name: typing.Optional[str] = None,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListArtifactsForRepoResponse:
        """
        Lists all artifacts for a repository.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        name : typing.Optional[str]

        per_page : typing.Optional[int]
            The number of results per page (max 100).

        page : typing.Optional[int]
            The page number of the results to fetch.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListArtifactsForRepoResponse
            Successfully retrieved artifacts

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.artifacts.list_artifacts_for_repo(
                owner="owner",
                repo="repo",
                name="Example Title",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_artifacts_for_repo(
            owner, repo, name=name, per_page=per_page, page=page, request_options=request_options
        )
        return _response.data

    async def get_artifact(
        self, owner: str, repo: str, artifact_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Artifact:
        """
        Gets a specific artifact for a workflow run.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        artifact_id : int
            The unique identifier of the artifact.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Artifact
            Successfully retrieved artifact

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.artifacts.get_artifact(
                owner="owner",
                repo="repo",
                artifact_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_artifact(owner, repo, artifact_id, request_options=request_options)
        return _response.data

    async def delete_artifact(
        self, owner: str, repo: str, artifact_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Deletes an artifact for a workflow run.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        artifact_id : int
            The unique identifier of the artifact.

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
            await client.artifacts.delete_artifact(
                owner="owner",
                repo="repo",
                artifact_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_artifact(owner, repo, artifact_id, request_options=request_options)
        return _response.data

    async def download_artifact(
        self,
        owner: str,
        repo: str,
        artifact_id: int,
        archive_format: DownloadArtifactRequestArchiveFormat,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Gets a redirect URL to download an archive for a repository. The archive_format must be zip.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        artifact_id : int
            The unique identifier of the artifact.

        archive_format : DownloadArtifactRequestArchiveFormat

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern.artifacts import DownloadArtifactRequestArchiveFormat

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.artifacts.download_artifact(
                owner="owner",
                repo="repo",
                artifact_id=1,
                archive_format=DownloadArtifactRequestArchiveFormat.ZIP,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.download_artifact(
            owner, repo, artifact_id, archive_format, request_options=request_options
        )
        return _response.data

    async def list_workflow_run_artifacts(
        self,
        owner: str,
        repo: str,
        run_id: int,
        *,
        name: typing.Optional[str] = None,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListWorkflowRunArtifactsResponse:
        """
        Lists artifacts for a workflow run.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        run_id : int
            The unique identifier of the workflow run.

        name : typing.Optional[str]

        per_page : typing.Optional[int]
            The number of results per page (max 100).

        page : typing.Optional[int]
            The page number of the results to fetch.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListWorkflowRunArtifactsResponse
            Successfully retrieved artifacts

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.artifacts.list_workflow_run_artifacts(
                owner="owner",
                repo="repo",
                run_id=1,
                name="Example Title",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_workflow_run_artifacts(
            owner, repo, run_id, name=name, per_page=per_page, page=page, request_options=request_options
        )
        return _response.data

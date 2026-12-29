

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.authentication_token import AuthenticationToken
from ..types.runner_application import RunnerApplication
from ..types.self_hosted_runner import SelfHostedRunner
from .raw_client import AsyncRawSelfHostedRunnersClient, RawSelfHostedRunnersClient
from .types.add_custom_labels_to_self_hosted_runner_for_repo_response import (
    AddCustomLabelsToSelfHostedRunnerForRepoResponse,
)
from .types.list_labels_for_self_hosted_runner_for_repo_response import ListLabelsForSelfHostedRunnerForRepoResponse
from .types.list_self_hosted_runners_for_repo_response import ListSelfHostedRunnersForRepoResponse
from .types.remove_all_custom_labels_from_self_hosted_runner_for_repo_response import (
    RemoveAllCustomLabelsFromSelfHostedRunnerForRepoResponse,
)
from .types.remove_custom_label_from_self_hosted_runner_for_repo_response import (
    RemoveCustomLabelFromSelfHostedRunnerForRepoResponse,
)
from .types.set_custom_labels_for_self_hosted_runner_for_repo_response import (
    SetCustomLabelsForSelfHostedRunnerForRepoResponse,
)


OMIT = typing.cast(typing.Any, ...)


class SelfHostedRunnersClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSelfHostedRunnersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSelfHostedRunnersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSelfHostedRunnersClient
        """
        return self._raw_client

    def list_self_hosted_runners_for_repo(
        self,
        owner: str,
        repo: str,
        *,
        name: typing.Optional[str] = None,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListSelfHostedRunnersForRepoResponse:
        """
        Lists all self-hosted runners configured in a repository.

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
        ListSelfHostedRunnersForRepoResponse
            Successfully retrieved runners

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.self_hosted_runners.list_self_hosted_runners_for_repo(
            owner="owner",
            repo="repo",
            name="Example Title",
        )
        """
        _response = self._raw_client.list_self_hosted_runners_for_repo(
            owner, repo, name=name, per_page=per_page, page=page, request_options=request_options
        )
        return _response.data

    def get_self_hosted_runner_for_repo(
        self, owner: str, repo: str, runner_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SelfHostedRunner:
        """
        Gets a specific self-hosted runner configured in a repository.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        runner_id : int
            Unique identifier of the self-hosted runner.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SelfHostedRunner
            Successfully retrieved runner

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.self_hosted_runners.get_self_hosted_runner_for_repo(
            owner="owner",
            repo="repo",
            runner_id=1,
        )
        """
        _response = self._raw_client.get_self_hosted_runner_for_repo(
            owner, repo, runner_id, request_options=request_options
        )
        return _response.data

    def delete_self_hosted_runner_from_repo(
        self, owner: str, repo: str, runner_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Forces the removal of a self-hosted runner from a repository.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        runner_id : int
            Unique identifier of the self-hosted runner.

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
        client.self_hosted_runners.delete_self_hosted_runner_from_repo(
            owner="owner",
            repo="repo",
            runner_id=1,
        )
        """
        _response = self._raw_client.delete_self_hosted_runner_from_repo(
            owner, repo, runner_id, request_options=request_options
        )
        return _response.data

    def list_runner_applications_for_repo(
        self, owner: str, repo: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[RunnerApplication]:
        """
        Lists binaries for the runner application that you can download.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[RunnerApplication]
            Successfully retrieved runner applications

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.self_hosted_runners.list_runner_applications_for_repo(
            owner="owner",
            repo="repo",
        )
        """
        _response = self._raw_client.list_runner_applications_for_repo(owner, repo, request_options=request_options)
        return _response.data

    def create_registration_token_for_repo(
        self, owner: str, repo: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AuthenticationToken:
        """
        Returns a token that you can pass to the config script for a self-hosted runner.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuthenticationToken
            Successfully created registration token

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.self_hosted_runners.create_registration_token_for_repo(
            owner="owner",
            repo="repo",
        )
        """
        _response = self._raw_client.create_registration_token_for_repo(owner, repo, request_options=request_options)
        return _response.data

    def create_remove_token_for_repo(
        self, owner: str, repo: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AuthenticationToken:
        """
        Returns a token that you can pass to remove a self-hosted runner from a repository.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuthenticationToken
            Successfully created remove token

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.self_hosted_runners.create_remove_token_for_repo(
            owner="owner",
            repo="repo",
        )
        """
        _response = self._raw_client.create_remove_token_for_repo(owner, repo, request_options=request_options)
        return _response.data

    def list_labels_for_self_hosted_runner_for_repo(
        self, owner: str, repo: str, runner_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ListLabelsForSelfHostedRunnerForRepoResponse:
        """
        Lists all labels for a self-hosted runner configured in a repository.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        runner_id : int
            Unique identifier of the self-hosted runner.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListLabelsForSelfHostedRunnerForRepoResponse
            Successfully retrieved labels

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.self_hosted_runners.list_labels_for_self_hosted_runner_for_repo(
            owner="owner",
            repo="repo",
            runner_id=1,
        )
        """
        _response = self._raw_client.list_labels_for_self_hosted_runner_for_repo(
            owner, repo, runner_id, request_options=request_options
        )
        return _response.data

    def add_custom_labels_to_self_hosted_runner_for_repo(
        self,
        owner: str,
        repo: str,
        runner_id: int,
        *,
        labels: typing.Sequence[str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AddCustomLabelsToSelfHostedRunnerForRepoResponse:
        """
        Adds custom labels to a self-hosted runner configured in a repository.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        runner_id : int
            Unique identifier of the self-hosted runner.

        labels : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AddCustomLabelsToSelfHostedRunnerForRepoResponse
            Successfully added labels

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.self_hosted_runners.add_custom_labels_to_self_hosted_runner_for_repo(
            owner="owner",
            repo="repo",
            runner_id=1,
            labels=["example_value"],
        )
        """
        _response = self._raw_client.add_custom_labels_to_self_hosted_runner_for_repo(
            owner, repo, runner_id, labels=labels, request_options=request_options
        )
        return _response.data

    def set_custom_labels_for_self_hosted_runner_for_repo(
        self,
        owner: str,
        repo: str,
        runner_id: int,
        *,
        labels: typing.Sequence[str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SetCustomLabelsForSelfHostedRunnerForRepoResponse:
        """
        Remove all previous custom labels and set the new custom labels for a specific self-hosted runner.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        runner_id : int
            Unique identifier of the self-hosted runner.

        labels : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SetCustomLabelsForSelfHostedRunnerForRepoResponse
            Successfully set labels

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.self_hosted_runners.set_custom_labels_for_self_hosted_runner_for_repo(
            owner="owner",
            repo="repo",
            runner_id=1,
            labels=["example_value"],
        )
        """
        _response = self._raw_client.set_custom_labels_for_self_hosted_runner_for_repo(
            owner, repo, runner_id, labels=labels, request_options=request_options
        )
        return _response.data

    def remove_all_custom_labels_from_self_hosted_runner_for_repo(
        self, owner: str, repo: str, runner_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> RemoveAllCustomLabelsFromSelfHostedRunnerForRepoResponse:
        """
        Remove all custom labels from a self-hosted runner configured in a repository.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        runner_id : int
            Unique identifier of the self-hosted runner.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RemoveAllCustomLabelsFromSelfHostedRunnerForRepoResponse
            Successfully removed all custom labels

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.self_hosted_runners.remove_all_custom_labels_from_self_hosted_runner_for_repo(
            owner="owner",
            repo="repo",
            runner_id=1,
        )
        """
        _response = self._raw_client.remove_all_custom_labels_from_self_hosted_runner_for_repo(
            owner, repo, runner_id, request_options=request_options
        )
        return _response.data

    def remove_custom_label_from_self_hosted_runner_for_repo(
        self,
        owner: str,
        repo: str,
        runner_id: int,
        name: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RemoveCustomLabelFromSelfHostedRunnerForRepoResponse:
        """
        Remove a custom label from a self-hosted runner configured in a repository.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        runner_id : int
            Unique identifier of the self-hosted runner.

        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RemoveCustomLabelFromSelfHostedRunnerForRepoResponse
            Successfully removed label

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.self_hosted_runners.remove_custom_label_from_self_hosted_runner_for_repo(
            owner="owner",
            repo="repo",
            runner_id=1,
            name="Example Title",
        )
        """
        _response = self._raw_client.remove_custom_label_from_self_hosted_runner_for_repo(
            owner, repo, runner_id, name, request_options=request_options
        )
        return _response.data


class AsyncSelfHostedRunnersClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSelfHostedRunnersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSelfHostedRunnersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSelfHostedRunnersClient
        """
        return self._raw_client

    async def list_self_hosted_runners_for_repo(
        self,
        owner: str,
        repo: str,
        *,
        name: typing.Optional[str] = None,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListSelfHostedRunnersForRepoResponse:
        """
        Lists all self-hosted runners configured in a repository.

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
        ListSelfHostedRunnersForRepoResponse
            Successfully retrieved runners

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.self_hosted_runners.list_self_hosted_runners_for_repo(
                owner="owner",
                repo="repo",
                name="Example Title",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_self_hosted_runners_for_repo(
            owner, repo, name=name, per_page=per_page, page=page, request_options=request_options
        )
        return _response.data

    async def get_self_hosted_runner_for_repo(
        self, owner: str, repo: str, runner_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SelfHostedRunner:
        """
        Gets a specific self-hosted runner configured in a repository.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        runner_id : int
            Unique identifier of the self-hosted runner.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SelfHostedRunner
            Successfully retrieved runner

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.self_hosted_runners.get_self_hosted_runner_for_repo(
                owner="owner",
                repo="repo",
                runner_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_self_hosted_runner_for_repo(
            owner, repo, runner_id, request_options=request_options
        )
        return _response.data

    async def delete_self_hosted_runner_from_repo(
        self, owner: str, repo: str, runner_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Forces the removal of a self-hosted runner from a repository.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        runner_id : int
            Unique identifier of the self-hosted runner.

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
            await client.self_hosted_runners.delete_self_hosted_runner_from_repo(
                owner="owner",
                repo="repo",
                runner_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_self_hosted_runner_from_repo(
            owner, repo, runner_id, request_options=request_options
        )
        return _response.data

    async def list_runner_applications_for_repo(
        self, owner: str, repo: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[RunnerApplication]:
        """
        Lists binaries for the runner application that you can download.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[RunnerApplication]
            Successfully retrieved runner applications

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.self_hosted_runners.list_runner_applications_for_repo(
                owner="owner",
                repo="repo",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_runner_applications_for_repo(
            owner, repo, request_options=request_options
        )
        return _response.data

    async def create_registration_token_for_repo(
        self, owner: str, repo: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AuthenticationToken:
        """
        Returns a token that you can pass to the config script for a self-hosted runner.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuthenticationToken
            Successfully created registration token

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.self_hosted_runners.create_registration_token_for_repo(
                owner="owner",
                repo="repo",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_registration_token_for_repo(
            owner, repo, request_options=request_options
        )
        return _response.data

    async def create_remove_token_for_repo(
        self, owner: str, repo: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AuthenticationToken:
        """
        Returns a token that you can pass to remove a self-hosted runner from a repository.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuthenticationToken
            Successfully created remove token

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.self_hosted_runners.create_remove_token_for_repo(
                owner="owner",
                repo="repo",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_remove_token_for_repo(owner, repo, request_options=request_options)
        return _response.data

    async def list_labels_for_self_hosted_runner_for_repo(
        self, owner: str, repo: str, runner_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ListLabelsForSelfHostedRunnerForRepoResponse:
        """
        Lists all labels for a self-hosted runner configured in a repository.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        runner_id : int
            Unique identifier of the self-hosted runner.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListLabelsForSelfHostedRunnerForRepoResponse
            Successfully retrieved labels

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.self_hosted_runners.list_labels_for_self_hosted_runner_for_repo(
                owner="owner",
                repo="repo",
                runner_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_labels_for_self_hosted_runner_for_repo(
            owner, repo, runner_id, request_options=request_options
        )
        return _response.data

    async def add_custom_labels_to_self_hosted_runner_for_repo(
        self,
        owner: str,
        repo: str,
        runner_id: int,
        *,
        labels: typing.Sequence[str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AddCustomLabelsToSelfHostedRunnerForRepoResponse:
        """
        Adds custom labels to a self-hosted runner configured in a repository.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        runner_id : int
            Unique identifier of the self-hosted runner.

        labels : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AddCustomLabelsToSelfHostedRunnerForRepoResponse
            Successfully added labels

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.self_hosted_runners.add_custom_labels_to_self_hosted_runner_for_repo(
                owner="owner",
                repo="repo",
                runner_id=1,
                labels=["example_value"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_custom_labels_to_self_hosted_runner_for_repo(
            owner, repo, runner_id, labels=labels, request_options=request_options
        )
        return _response.data

    async def set_custom_labels_for_self_hosted_runner_for_repo(
        self,
        owner: str,
        repo: str,
        runner_id: int,
        *,
        labels: typing.Sequence[str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SetCustomLabelsForSelfHostedRunnerForRepoResponse:
        """
        Remove all previous custom labels and set the new custom labels for a specific self-hosted runner.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        runner_id : int
            Unique identifier of the self-hosted runner.

        labels : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SetCustomLabelsForSelfHostedRunnerForRepoResponse
            Successfully set labels

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.self_hosted_runners.set_custom_labels_for_self_hosted_runner_for_repo(
                owner="owner",
                repo="repo",
                runner_id=1,
                labels=["example_value"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_custom_labels_for_self_hosted_runner_for_repo(
            owner, repo, runner_id, labels=labels, request_options=request_options
        )
        return _response.data

    async def remove_all_custom_labels_from_self_hosted_runner_for_repo(
        self, owner: str, repo: str, runner_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> RemoveAllCustomLabelsFromSelfHostedRunnerForRepoResponse:
        """
        Remove all custom labels from a self-hosted runner configured in a repository.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        runner_id : int
            Unique identifier of the self-hosted runner.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RemoveAllCustomLabelsFromSelfHostedRunnerForRepoResponse
            Successfully removed all custom labels

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.self_hosted_runners.remove_all_custom_labels_from_self_hosted_runner_for_repo(
                owner="owner",
                repo="repo",
                runner_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_all_custom_labels_from_self_hosted_runner_for_repo(
            owner, repo, runner_id, request_options=request_options
        )
        return _response.data

    async def remove_custom_label_from_self_hosted_runner_for_repo(
        self,
        owner: str,
        repo: str,
        runner_id: int,
        name: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RemoveCustomLabelFromSelfHostedRunnerForRepoResponse:
        """
        Remove a custom label from a self-hosted runner configured in a repository.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        runner_id : int
            Unique identifier of the self-hosted runner.

        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RemoveCustomLabelFromSelfHostedRunnerForRepoResponse
            Successfully removed label

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.self_hosted_runners.remove_custom_label_from_self_hosted_runner_for_repo(
                owner="owner",
                repo="repo",
                runner_id=1,
                name="Example Title",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_custom_label_from_self_hosted_runner_for_repo(
            owner, repo, runner_id, name, request_options=request_options
        )
        return _response.data



import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.actions_default_workflow_permissions import ActionsDefaultWorkflowPermissions
from ..types.actions_default_workflow_permissions_default_workflow_permissions import (
    ActionsDefaultWorkflowPermissionsDefaultWorkflowPermissions,
)
from ..types.actions_organization_permissions import ActionsOrganizationPermissions
from ..types.actions_organization_permissions_allowed_actions import ActionsOrganizationPermissionsAllowedActions
from ..types.actions_organization_permissions_enabled_repositories import (
    ActionsOrganizationPermissionsEnabledRepositories,
)
from ..types.actions_repository_permissions import ActionsRepositoryPermissions
from ..types.actions_repository_permissions_allowed_actions import ActionsRepositoryPermissionsAllowedActions
from .raw_client import AsyncRawPermissionsClient, RawPermissionsClient


OMIT = typing.cast(typing.Any, ...)


class PermissionsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawPermissionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawPermissionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawPermissionsClient
        """
        return self._raw_client

    def get_github_actions_permissions_repo(
        self, owner: str, repo: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionsRepositoryPermissions:
        """
        Gets the GitHub Actions permissions policy for a repository.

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
        ActionsRepositoryPermissions
            Successfully retrieved permissions

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.permissions.get_github_actions_permissions_repo(
            owner="owner",
            repo="repo",
        )
        """
        _response = self._raw_client.get_github_actions_permissions_repo(owner, repo, request_options=request_options)
        return _response.data

    def set_github_actions_permissions_repo(
        self,
        owner: str,
        repo: str,
        *,
        enabled: typing.Optional[bool] = OMIT,
        allowed_actions: typing.Optional[ActionsRepositoryPermissionsAllowedActions] = OMIT,
        selected_actions_url: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Sets the GitHub Actions permissions policy for enabling GitHub Actions and allowed actions and reusable workflows in the repository.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        enabled : typing.Optional[bool]

        allowed_actions : typing.Optional[ActionsRepositoryPermissionsAllowedActions]

        selected_actions_url : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import ActionsRepositoryPermissionsAllowedActions, FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.permissions.set_github_actions_permissions_repo(
            owner="owner",
            repo="repo",
            enabled=True,
            allowed_actions=ActionsRepositoryPermissionsAllowedActions.ALL,
            selected_actions_url="https://www.example.com",
        )
        """
        _response = self._raw_client.set_github_actions_permissions_repo(
            owner,
            repo,
            enabled=enabled,
            allowed_actions=allowed_actions,
            selected_actions_url=selected_actions_url,
            request_options=request_options,
        )
        return _response.data

    def get_github_actions_default_workflow_permissions_repo(
        self, owner: str, repo: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionsDefaultWorkflowPermissions:
        """
        Gets the default workflow permissions granted to the GITHUB_TOKEN when running workflows in a repository.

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
        ActionsDefaultWorkflowPermissions
            Successfully retrieved default workflow permissions

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.permissions.get_github_actions_default_workflow_permissions_repo(
            owner="owner",
            repo="repo",
        )
        """
        _response = self._raw_client.get_github_actions_default_workflow_permissions_repo(
            owner, repo, request_options=request_options
        )
        return _response.data

    def set_github_actions_default_workflow_permissions_repo(
        self,
        owner: str,
        repo: str,
        *,
        default_workflow_permissions: typing.Optional[
            ActionsDefaultWorkflowPermissionsDefaultWorkflowPermissions
        ] = OMIT,
        can_approve_pull_request_reviews: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Sets the default workflow permissions granted to the GITHUB_TOKEN when running workflows in a repository.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        default_workflow_permissions : typing.Optional[ActionsDefaultWorkflowPermissionsDefaultWorkflowPermissions]

        can_approve_pull_request_reviews : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import (
            ActionsDefaultWorkflowPermissionsDefaultWorkflowPermissions,
            FernApi,
        )

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.permissions.set_github_actions_default_workflow_permissions_repo(
            owner="owner",
            repo="repo",
            default_workflow_permissions=ActionsDefaultWorkflowPermissionsDefaultWorkflowPermissions.READ,
            can_approve_pull_request_reviews=True,
        )
        """
        _response = self._raw_client.set_github_actions_default_workflow_permissions_repo(
            owner,
            repo,
            default_workflow_permissions=default_workflow_permissions,
            can_approve_pull_request_reviews=can_approve_pull_request_reviews,
            request_options=request_options,
        )
        return _response.data

    def get_github_actions_permissions_org(
        self, org: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionsOrganizationPermissions:
        """
        Gets the GitHub Actions permissions policy for repositories and allowed actions and reusable workflows in an organization.

        Parameters
        ----------
        org : str
            The organization name.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionsOrganizationPermissions
            Successfully retrieved permissions

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.permissions.get_github_actions_permissions_org(
            org="org",
        )
        """
        _response = self._raw_client.get_github_actions_permissions_org(org, request_options=request_options)
        return _response.data

    def set_github_actions_permissions_org(
        self,
        org: str,
        *,
        enabled_repositories: typing.Optional[ActionsOrganizationPermissionsEnabledRepositories] = OMIT,
        selected_repositories_url: typing.Optional[str] = OMIT,
        allowed_actions: typing.Optional[ActionsOrganizationPermissionsAllowedActions] = OMIT,
        selected_actions_url: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Sets the GitHub Actions permissions policy for repositories and allowed actions and reusable workflows in an organization.

        Parameters
        ----------
        org : str
            The organization name.

        enabled_repositories : typing.Optional[ActionsOrganizationPermissionsEnabledRepositories]

        selected_repositories_url : typing.Optional[str]

        allowed_actions : typing.Optional[ActionsOrganizationPermissionsAllowedActions]

        selected_actions_url : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import (
            ActionsOrganizationPermissionsAllowedActions,
            ActionsOrganizationPermissionsEnabledRepositories,
            FernApi,
        )

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.permissions.set_github_actions_permissions_org(
            org="org",
            enabled_repositories=ActionsOrganizationPermissionsEnabledRepositories.ALL,
            selected_repositories_url="https://www.example.com",
            allowed_actions=ActionsOrganizationPermissionsAllowedActions.ALL,
            selected_actions_url="https://www.example.com",
        )
        """
        _response = self._raw_client.set_github_actions_permissions_org(
            org,
            enabled_repositories=enabled_repositories,
            selected_repositories_url=selected_repositories_url,
            allowed_actions=allowed_actions,
            selected_actions_url=selected_actions_url,
            request_options=request_options,
        )
        return _response.data


class AsyncPermissionsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawPermissionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawPermissionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawPermissionsClient
        """
        return self._raw_client

    async def get_github_actions_permissions_repo(
        self, owner: str, repo: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionsRepositoryPermissions:
        """
        Gets the GitHub Actions permissions policy for a repository.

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
        ActionsRepositoryPermissions
            Successfully retrieved permissions

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.permissions.get_github_actions_permissions_repo(
                owner="owner",
                repo="repo",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_github_actions_permissions_repo(
            owner, repo, request_options=request_options
        )
        return _response.data

    async def set_github_actions_permissions_repo(
        self,
        owner: str,
        repo: str,
        *,
        enabled: typing.Optional[bool] = OMIT,
        allowed_actions: typing.Optional[ActionsRepositoryPermissionsAllowedActions] = OMIT,
        selected_actions_url: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Sets the GitHub Actions permissions policy for enabling GitHub Actions and allowed actions and reusable workflows in the repository.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        enabled : typing.Optional[bool]

        allowed_actions : typing.Optional[ActionsRepositoryPermissionsAllowedActions]

        selected_actions_url : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import ActionsRepositoryPermissionsAllowedActions, AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.permissions.set_github_actions_permissions_repo(
                owner="owner",
                repo="repo",
                enabled=True,
                allowed_actions=ActionsRepositoryPermissionsAllowedActions.ALL,
                selected_actions_url="https://www.example.com",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_github_actions_permissions_repo(
            owner,
            repo,
            enabled=enabled,
            allowed_actions=allowed_actions,
            selected_actions_url=selected_actions_url,
            request_options=request_options,
        )
        return _response.data

    async def get_github_actions_default_workflow_permissions_repo(
        self, owner: str, repo: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionsDefaultWorkflowPermissions:
        """
        Gets the default workflow permissions granted to the GITHUB_TOKEN when running workflows in a repository.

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
        ActionsDefaultWorkflowPermissions
            Successfully retrieved default workflow permissions

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.permissions.get_github_actions_default_workflow_permissions_repo(
                owner="owner",
                repo="repo",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_github_actions_default_workflow_permissions_repo(
            owner, repo, request_options=request_options
        )
        return _response.data

    async def set_github_actions_default_workflow_permissions_repo(
        self,
        owner: str,
        repo: str,
        *,
        default_workflow_permissions: typing.Optional[
            ActionsDefaultWorkflowPermissionsDefaultWorkflowPermissions
        ] = OMIT,
        can_approve_pull_request_reviews: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Sets the default workflow permissions granted to the GITHUB_TOKEN when running workflows in a repository.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        default_workflow_permissions : typing.Optional[ActionsDefaultWorkflowPermissionsDefaultWorkflowPermissions]

        can_approve_pull_request_reviews : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import (
            ActionsDefaultWorkflowPermissionsDefaultWorkflowPermissions,
            AsyncFernApi,
        )

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.permissions.set_github_actions_default_workflow_permissions_repo(
                owner="owner",
                repo="repo",
                default_workflow_permissions=ActionsDefaultWorkflowPermissionsDefaultWorkflowPermissions.READ,
                can_approve_pull_request_reviews=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_github_actions_default_workflow_permissions_repo(
            owner,
            repo,
            default_workflow_permissions=default_workflow_permissions,
            can_approve_pull_request_reviews=can_approve_pull_request_reviews,
            request_options=request_options,
        )
        return _response.data

    async def get_github_actions_permissions_org(
        self, org: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionsOrganizationPermissions:
        """
        Gets the GitHub Actions permissions policy for repositories and allowed actions and reusable workflows in an organization.

        Parameters
        ----------
        org : str
            The organization name.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionsOrganizationPermissions
            Successfully retrieved permissions

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.permissions.get_github_actions_permissions_org(
                org="org",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_github_actions_permissions_org(org, request_options=request_options)
        return _response.data

    async def set_github_actions_permissions_org(
        self,
        org: str,
        *,
        enabled_repositories: typing.Optional[ActionsOrganizationPermissionsEnabledRepositories] = OMIT,
        selected_repositories_url: typing.Optional[str] = OMIT,
        allowed_actions: typing.Optional[ActionsOrganizationPermissionsAllowedActions] = OMIT,
        selected_actions_url: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Sets the GitHub Actions permissions policy for repositories and allowed actions and reusable workflows in an organization.

        Parameters
        ----------
        org : str
            The organization name.

        enabled_repositories : typing.Optional[ActionsOrganizationPermissionsEnabledRepositories]

        selected_repositories_url : typing.Optional[str]

        allowed_actions : typing.Optional[ActionsOrganizationPermissionsAllowedActions]

        selected_actions_url : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import (
            ActionsOrganizationPermissionsAllowedActions,
            ActionsOrganizationPermissionsEnabledRepositories,
            AsyncFernApi,
        )

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.permissions.set_github_actions_permissions_org(
                org="org",
                enabled_repositories=ActionsOrganizationPermissionsEnabledRepositories.ALL,
                selected_repositories_url="https://www.example.com",
                allowed_actions=ActionsOrganizationPermissionsAllowedActions.ALL,
                selected_actions_url="https://www.example.com",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_github_actions_permissions_org(
            org,
            enabled_repositories=enabled_repositories,
            selected_repositories_url=selected_repositories_url,
            allowed_actions=allowed_actions,
            selected_actions_url=selected_actions_url,
            request_options=request_options,
        )
        return _response.data

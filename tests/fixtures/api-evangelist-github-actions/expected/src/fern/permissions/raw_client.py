

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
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
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawPermissionsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_github_actions_permissions_repo(
        self, owner: str, repo: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ActionsRepositoryPermissions]:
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
        HttpResponse[ActionsRepositoryPermissions]
            Successfully retrieved permissions
        """
        _response = self._client_wrapper.httpx_client.request(
            f"repos/{encode_path_param(owner)}/{encode_path_param(repo)}/actions/permissions",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ActionsRepositoryPermissions,
                    parse_obj_as(
                        type_=ActionsRepositoryPermissions,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def set_github_actions_permissions_repo(
        self,
        owner: str,
        repo: str,
        *,
        enabled: typing.Optional[bool] = OMIT,
        allowed_actions: typing.Optional[ActionsRepositoryPermissionsAllowedActions] = OMIT,
        selected_actions_url: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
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
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"repos/{encode_path_param(owner)}/{encode_path_param(repo)}/actions/permissions",
            method="PUT",
            json={
                "enabled": enabled,
                "allowed_actions": allowed_actions,
                "selected_actions_url": selected_actions_url,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_github_actions_default_workflow_permissions_repo(
        self, owner: str, repo: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ActionsDefaultWorkflowPermissions]:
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
        HttpResponse[ActionsDefaultWorkflowPermissions]
            Successfully retrieved default workflow permissions
        """
        _response = self._client_wrapper.httpx_client.request(
            f"repos/{encode_path_param(owner)}/{encode_path_param(repo)}/actions/permissions/workflow",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ActionsDefaultWorkflowPermissions,
                    parse_obj_as(
                        type_=ActionsDefaultWorkflowPermissions,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[None]:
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
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"repos/{encode_path_param(owner)}/{encode_path_param(repo)}/actions/permissions/workflow",
            method="PUT",
            json={
                "default_workflow_permissions": default_workflow_permissions,
                "can_approve_pull_request_reviews": can_approve_pull_request_reviews,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_github_actions_permissions_org(
        self, org: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ActionsOrganizationPermissions]:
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
        HttpResponse[ActionsOrganizationPermissions]
            Successfully retrieved permissions
        """
        _response = self._client_wrapper.httpx_client.request(
            f"orgs/{encode_path_param(org)}/actions/permissions",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ActionsOrganizationPermissions,
                    parse_obj_as(
                        type_=ActionsOrganizationPermissions,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def set_github_actions_permissions_org(
        self,
        org: str,
        *,
        enabled_repositories: typing.Optional[ActionsOrganizationPermissionsEnabledRepositories] = OMIT,
        selected_repositories_url: typing.Optional[str] = OMIT,
        allowed_actions: typing.Optional[ActionsOrganizationPermissionsAllowedActions] = OMIT,
        selected_actions_url: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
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
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"orgs/{encode_path_param(org)}/actions/permissions",
            method="PUT",
            json={
                "enabled_repositories": enabled_repositories,
                "selected_repositories_url": selected_repositories_url,
                "allowed_actions": allowed_actions,
                "selected_actions_url": selected_actions_url,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawPermissionsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_github_actions_permissions_repo(
        self, owner: str, repo: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ActionsRepositoryPermissions]:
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
        AsyncHttpResponse[ActionsRepositoryPermissions]
            Successfully retrieved permissions
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"repos/{encode_path_param(owner)}/{encode_path_param(repo)}/actions/permissions",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ActionsRepositoryPermissions,
                    parse_obj_as(
                        type_=ActionsRepositoryPermissions,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def set_github_actions_permissions_repo(
        self,
        owner: str,
        repo: str,
        *,
        enabled: typing.Optional[bool] = OMIT,
        allowed_actions: typing.Optional[ActionsRepositoryPermissionsAllowedActions] = OMIT,
        selected_actions_url: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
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
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"repos/{encode_path_param(owner)}/{encode_path_param(repo)}/actions/permissions",
            method="PUT",
            json={
                "enabled": enabled,
                "allowed_actions": allowed_actions,
                "selected_actions_url": selected_actions_url,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_github_actions_default_workflow_permissions_repo(
        self, owner: str, repo: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ActionsDefaultWorkflowPermissions]:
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
        AsyncHttpResponse[ActionsDefaultWorkflowPermissions]
            Successfully retrieved default workflow permissions
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"repos/{encode_path_param(owner)}/{encode_path_param(repo)}/actions/permissions/workflow",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ActionsDefaultWorkflowPermissions,
                    parse_obj_as(
                        type_=ActionsDefaultWorkflowPermissions,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[None]:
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
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"repos/{encode_path_param(owner)}/{encode_path_param(repo)}/actions/permissions/workflow",
            method="PUT",
            json={
                "default_workflow_permissions": default_workflow_permissions,
                "can_approve_pull_request_reviews": can_approve_pull_request_reviews,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_github_actions_permissions_org(
        self, org: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ActionsOrganizationPermissions]:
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
        AsyncHttpResponse[ActionsOrganizationPermissions]
            Successfully retrieved permissions
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"orgs/{encode_path_param(org)}/actions/permissions",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ActionsOrganizationPermissions,
                    parse_obj_as(
                        type_=ActionsOrganizationPermissions,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def set_github_actions_permissions_org(
        self,
        org: str,
        *,
        enabled_repositories: typing.Optional[ActionsOrganizationPermissionsEnabledRepositories] = OMIT,
        selected_repositories_url: typing.Optional[str] = OMIT,
        allowed_actions: typing.Optional[ActionsOrganizationPermissionsAllowedActions] = OMIT,
        selected_actions_url: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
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
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"orgs/{encode_path_param(org)}/actions/permissions",
            method="PUT",
            json={
                "enabled_repositories": enabled_repositories,
                "selected_repositories_url": selected_repositories_url,
                "allowed_actions": allowed_actions,
                "selected_actions_url": selected_actions_url,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

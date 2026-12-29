

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.runner_group import RunnerGroup
from .types.create_self_hosted_runner_group_for_org_request_visibility import (
    CreateSelfHostedRunnerGroupForOrgRequestVisibility,
)
from .types.list_self_hosted_runner_groups_for_org_response import ListSelfHostedRunnerGroupsForOrgResponse
from .types.update_self_hosted_runner_group_for_org_request_visibility import (
    UpdateSelfHostedRunnerGroupForOrgRequestVisibility,
)
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawSelfHostedRunnerGroupsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_self_hosted_runner_groups_for_org(
        self,
        org: str,
        *,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ListSelfHostedRunnerGroupsForOrgResponse]:
        """
        Lists all self-hosted runner groups configured in an organization.

        Parameters
        ----------
        org : str
            The organization name.

        per_page : typing.Optional[int]
            The number of results per page (max 100).

        page : typing.Optional[int]
            The page number of the results to fetch.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ListSelfHostedRunnerGroupsForOrgResponse]
            Successfully retrieved runner groups
        """
        _response = self._client_wrapper.httpx_client.request(
            f"orgs/{encode_path_param(org)}/actions/runner-groups",
            method="GET",
            params={
                "per_page": per_page,
                "page": page,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListSelfHostedRunnerGroupsForOrgResponse,
                    parse_obj_as(
                        type_=ListSelfHostedRunnerGroupsForOrgResponse,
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

    def create_self_hosted_runner_group_for_org(
        self,
        org: str,
        *,
        name: str,
        visibility: typing.Optional[CreateSelfHostedRunnerGroupForOrgRequestVisibility] = OMIT,
        selected_repository_ids: typing.Optional[typing.Sequence[int]] = OMIT,
        runners: typing.Optional[typing.Sequence[int]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[RunnerGroup]:
        """
        Creates a new self-hosted runner group for an organization.

        Parameters
        ----------
        org : str
            The organization name.

        name : str

        visibility : typing.Optional[CreateSelfHostedRunnerGroupForOrgRequestVisibility]

        selected_repository_ids : typing.Optional[typing.Sequence[int]]

        runners : typing.Optional[typing.Sequence[int]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[RunnerGroup]
            Successfully created runner group
        """
        _response = self._client_wrapper.httpx_client.request(
            f"orgs/{encode_path_param(org)}/actions/runner-groups",
            method="POST",
            json={
                "name": name,
                "visibility": visibility,
                "selected_repository_ids": selected_repository_ids,
                "runners": runners,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RunnerGroup,
                    parse_obj_as(
                        type_=RunnerGroup,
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

    def get_self_hosted_runner_group_for_org(
        self, org: str, runner_group_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[RunnerGroup]:
        """
        Gets a specific self-hosted runner group for an organization.

        Parameters
        ----------
        org : str
            The organization name.

        runner_group_id : int
            Unique identifier of the self-hosted runner group.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[RunnerGroup]
            Successfully retrieved runner group
        """
        _response = self._client_wrapper.httpx_client.request(
            f"orgs/{encode_path_param(org)}/actions/runner-groups/{encode_path_param(runner_group_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RunnerGroup,
                    parse_obj_as(
                        type_=RunnerGroup,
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

    def delete_self_hosted_runner_group_from_org(
        self, org: str, runner_group_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Deletes a self-hosted runner group from an organization.

        Parameters
        ----------
        org : str
            The organization name.

        runner_group_id : int
            Unique identifier of the self-hosted runner group.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"orgs/{encode_path_param(org)}/actions/runner-groups/{encode_path_param(runner_group_id)}",
            method="DELETE",
            request_options=request_options,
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

    def update_self_hosted_runner_group_for_org(
        self,
        org: str,
        runner_group_id: int,
        *,
        name: str,
        visibility: typing.Optional[UpdateSelfHostedRunnerGroupForOrgRequestVisibility] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[RunnerGroup]:
        """
        Updates the name and visibility of a self-hosted runner group in an organization.

        Parameters
        ----------
        org : str
            The organization name.

        runner_group_id : int
            Unique identifier of the self-hosted runner group.

        name : str

        visibility : typing.Optional[UpdateSelfHostedRunnerGroupForOrgRequestVisibility]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[RunnerGroup]
            Successfully updated runner group
        """
        _response = self._client_wrapper.httpx_client.request(
            f"orgs/{encode_path_param(org)}/actions/runner-groups/{encode_path_param(runner_group_id)}",
            method="PATCH",
            json={
                "name": name,
                "visibility": visibility,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RunnerGroup,
                    parse_obj_as(
                        type_=RunnerGroup,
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


class AsyncRawSelfHostedRunnerGroupsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_self_hosted_runner_groups_for_org(
        self,
        org: str,
        *,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ListSelfHostedRunnerGroupsForOrgResponse]:
        """
        Lists all self-hosted runner groups configured in an organization.

        Parameters
        ----------
        org : str
            The organization name.

        per_page : typing.Optional[int]
            The number of results per page (max 100).

        page : typing.Optional[int]
            The page number of the results to fetch.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ListSelfHostedRunnerGroupsForOrgResponse]
            Successfully retrieved runner groups
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"orgs/{encode_path_param(org)}/actions/runner-groups",
            method="GET",
            params={
                "per_page": per_page,
                "page": page,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListSelfHostedRunnerGroupsForOrgResponse,
                    parse_obj_as(
                        type_=ListSelfHostedRunnerGroupsForOrgResponse,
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

    async def create_self_hosted_runner_group_for_org(
        self,
        org: str,
        *,
        name: str,
        visibility: typing.Optional[CreateSelfHostedRunnerGroupForOrgRequestVisibility] = OMIT,
        selected_repository_ids: typing.Optional[typing.Sequence[int]] = OMIT,
        runners: typing.Optional[typing.Sequence[int]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[RunnerGroup]:
        """
        Creates a new self-hosted runner group for an organization.

        Parameters
        ----------
        org : str
            The organization name.

        name : str

        visibility : typing.Optional[CreateSelfHostedRunnerGroupForOrgRequestVisibility]

        selected_repository_ids : typing.Optional[typing.Sequence[int]]

        runners : typing.Optional[typing.Sequence[int]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[RunnerGroup]
            Successfully created runner group
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"orgs/{encode_path_param(org)}/actions/runner-groups",
            method="POST",
            json={
                "name": name,
                "visibility": visibility,
                "selected_repository_ids": selected_repository_ids,
                "runners": runners,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RunnerGroup,
                    parse_obj_as(
                        type_=RunnerGroup,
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

    async def get_self_hosted_runner_group_for_org(
        self, org: str, runner_group_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[RunnerGroup]:
        """
        Gets a specific self-hosted runner group for an organization.

        Parameters
        ----------
        org : str
            The organization name.

        runner_group_id : int
            Unique identifier of the self-hosted runner group.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[RunnerGroup]
            Successfully retrieved runner group
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"orgs/{encode_path_param(org)}/actions/runner-groups/{encode_path_param(runner_group_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RunnerGroup,
                    parse_obj_as(
                        type_=RunnerGroup,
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

    async def delete_self_hosted_runner_group_from_org(
        self, org: str, runner_group_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Deletes a self-hosted runner group from an organization.

        Parameters
        ----------
        org : str
            The organization name.

        runner_group_id : int
            Unique identifier of the self-hosted runner group.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"orgs/{encode_path_param(org)}/actions/runner-groups/{encode_path_param(runner_group_id)}",
            method="DELETE",
            request_options=request_options,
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

    async def update_self_hosted_runner_group_for_org(
        self,
        org: str,
        runner_group_id: int,
        *,
        name: str,
        visibility: typing.Optional[UpdateSelfHostedRunnerGroupForOrgRequestVisibility] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[RunnerGroup]:
        """
        Updates the name and visibility of a self-hosted runner group in an organization.

        Parameters
        ----------
        org : str
            The organization name.

        runner_group_id : int
            Unique identifier of the self-hosted runner group.

        name : str

        visibility : typing.Optional[UpdateSelfHostedRunnerGroupForOrgRequestVisibility]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[RunnerGroup]
            Successfully updated runner group
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"orgs/{encode_path_param(org)}/actions/runner-groups/{encode_path_param(runner_group_id)}",
            method="PATCH",
            json={
                "name": name,
                "visibility": visibility,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RunnerGroup,
                    parse_obj_as(
                        type_=RunnerGroup,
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

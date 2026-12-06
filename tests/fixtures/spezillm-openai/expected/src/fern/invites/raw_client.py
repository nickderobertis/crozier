

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..types.invite import Invite
from ..types.invite_delete_response import InviteDeleteResponse
from ..types.invite_list_response import InviteListResponse
from .types.invite_request_projects_item import InviteRequestProjectsItem
from .types.invite_request_role import InviteRequestRole
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawInvitesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_invites(
        self,
        *,
        limit: typing.Optional[int] = None,
        after: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[InviteListResponse]:
        """
        Parameters
        ----------
        limit : typing.Optional[int]
            A limit on the number of objects to be returned. Limit can range between 1 and 100, and the default is 20.

        after : typing.Optional[str]
            A cursor for use in pagination. `after` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with obj_foo, your subsequent call can include after=obj_foo in order to fetch the next page of the list.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[InviteListResponse]
            Invites listed successfully.
        """
        _response = self._client_wrapper.httpx_client.request(
            "organization/invites",
            method="GET",
            params={
                "limit": limit,
                "after": after,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    InviteListResponse,
                    parse_obj_as(
                        type_=InviteListResponse,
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

    def invite_user(
        self,
        *,
        email: str,
        role: InviteRequestRole,
        projects: typing.Optional[typing.Sequence[InviteRequestProjectsItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Invite]:
        """
        Parameters
        ----------
        email : str
            Send an email to this address

        role : InviteRequestRole
            `owner` or `reader`

        projects : typing.Optional[typing.Sequence[InviteRequestProjectsItem]]
            An array of projects to which membership is granted at the same time the org invite is accepted. If omitted, the user will be invited to the default project for compatibility with legacy behavior.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Invite]
            User invited successfully.
        """
        _response = self._client_wrapper.httpx_client.request(
            "organization/invites",
            method="POST",
            json={
                "email": email,
                "role": role,
                "projects": convert_and_respect_annotation_metadata(
                    object_=projects, annotation=typing.Sequence[InviteRequestProjectsItem], direction="write"
                ),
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
                    Invite,
                    parse_obj_as(
                        type_=Invite,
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

    def retrieve_invite(
        self, invite_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Invite]:
        """
        Parameters
        ----------
        invite_id : str
            The ID of the invite to retrieve.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Invite]
            Invite retrieved successfully.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"organization/invites/{encode_path_param(invite_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Invite,
                    parse_obj_as(
                        type_=Invite,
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

    def delete_invite(
        self, invite_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[InviteDeleteResponse]:
        """
        Parameters
        ----------
        invite_id : str
            The ID of the invite to delete.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[InviteDeleteResponse]
            Invite deleted successfully.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"organization/invites/{encode_path_param(invite_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    InviteDeleteResponse,
                    parse_obj_as(
                        type_=InviteDeleteResponse,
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


class AsyncRawInvitesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_invites(
        self,
        *,
        limit: typing.Optional[int] = None,
        after: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[InviteListResponse]:
        """
        Parameters
        ----------
        limit : typing.Optional[int]
            A limit on the number of objects to be returned. Limit can range between 1 and 100, and the default is 20.

        after : typing.Optional[str]
            A cursor for use in pagination. `after` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with obj_foo, your subsequent call can include after=obj_foo in order to fetch the next page of the list.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[InviteListResponse]
            Invites listed successfully.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "organization/invites",
            method="GET",
            params={
                "limit": limit,
                "after": after,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    InviteListResponse,
                    parse_obj_as(
                        type_=InviteListResponse,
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

    async def invite_user(
        self,
        *,
        email: str,
        role: InviteRequestRole,
        projects: typing.Optional[typing.Sequence[InviteRequestProjectsItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Invite]:
        """
        Parameters
        ----------
        email : str
            Send an email to this address

        role : InviteRequestRole
            `owner` or `reader`

        projects : typing.Optional[typing.Sequence[InviteRequestProjectsItem]]
            An array of projects to which membership is granted at the same time the org invite is accepted. If omitted, the user will be invited to the default project for compatibility with legacy behavior.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Invite]
            User invited successfully.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "organization/invites",
            method="POST",
            json={
                "email": email,
                "role": role,
                "projects": convert_and_respect_annotation_metadata(
                    object_=projects, annotation=typing.Sequence[InviteRequestProjectsItem], direction="write"
                ),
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
                    Invite,
                    parse_obj_as(
                        type_=Invite,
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

    async def retrieve_invite(
        self, invite_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Invite]:
        """
        Parameters
        ----------
        invite_id : str
            The ID of the invite to retrieve.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Invite]
            Invite retrieved successfully.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"organization/invites/{encode_path_param(invite_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Invite,
                    parse_obj_as(
                        type_=Invite,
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

    async def delete_invite(
        self, invite_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[InviteDeleteResponse]:
        """
        Parameters
        ----------
        invite_id : str
            The ID of the invite to delete.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[InviteDeleteResponse]
            Invite deleted successfully.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"organization/invites/{encode_path_param(invite_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    InviteDeleteResponse,
                    parse_obj_as(
                        type_=InviteDeleteResponse,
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



import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.kit_v1assign_kit_to_user_response import KitV1AssignKitToUserResponse
from ..types.kit_v1get_available_kits_response import KitV1GetAvailableKitsResponse
from ..types.kit_v1list_user_assignments_response import KitV1ListUserAssignmentsResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawKitserviceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def getavailablekits(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[KitV1GetAvailableKitsResponse]:
        """
        Get all available kits that can be assigned to users.

         Errors:
           - INTERNAL (500): database failure

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[KitV1GetAvailableKitsResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/kits",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    KitV1GetAvailableKitsResponse,
                    parse_obj_as(
                        type_=KitV1GetAvailableKitsResponse,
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

    def assignkittouser(
        self,
        kit_name_path_param: str,
        *,
        user_id: typing.Optional[str] = OMIT,
        user_game_name: typing.Optional[str] = OMIT,
        kit_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[KitV1AssignKitToUserResponse]:
        """
        Assign a specific kit to a user. Requires admin privileges.

         Errors:
           - INVALID_ARGUMENT (400): missing required fields or invalid timestamps
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        kit_name_path_param : str

        user_id : typing.Optional[str]

        user_game_name : typing.Optional[str]

        kit_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[KitV1AssignKitToUserResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/kits/{encode_path_param(kit_name_path_param)}:assign",
            method="POST",
            json={
                "user_id": user_id,
                "user_game_name": user_game_name,
                "kit_name": kit_name,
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
                    KitV1AssignKitToUserResponse,
                    parse_obj_as(
                        type_=KitV1AssignKitToUserResponse,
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

    def listuserassignments(
        self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[KitV1ListUserAssignmentsResponse]:
        """
        List all kit assignments for a specific user. Caller must match user_id.

         Errors:
           - PERMISSION_DENIED (403): cannot list assignments for another user
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        user_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[KitV1ListUserAssignmentsResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/users/{encode_path_param(user_id)}/kits/assignments",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    KitV1ListUserAssignmentsResponse,
                    parse_obj_as(
                        type_=KitV1ListUserAssignmentsResponse,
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


class AsyncRawKitserviceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def getavailablekits(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[KitV1GetAvailableKitsResponse]:
        """
        Get all available kits that can be assigned to users.

         Errors:
           - INTERNAL (500): database failure

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[KitV1GetAvailableKitsResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/kits",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    KitV1GetAvailableKitsResponse,
                    parse_obj_as(
                        type_=KitV1GetAvailableKitsResponse,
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

    async def assignkittouser(
        self,
        kit_name_path_param: str,
        *,
        user_id: typing.Optional[str] = OMIT,
        user_game_name: typing.Optional[str] = OMIT,
        kit_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[KitV1AssignKitToUserResponse]:
        """
        Assign a specific kit to a user. Requires admin privileges.

         Errors:
           - INVALID_ARGUMENT (400): missing required fields or invalid timestamps
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        kit_name_path_param : str

        user_id : typing.Optional[str]

        user_game_name : typing.Optional[str]

        kit_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[KitV1AssignKitToUserResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/kits/{encode_path_param(kit_name_path_param)}:assign",
            method="POST",
            json={
                "user_id": user_id,
                "user_game_name": user_game_name,
                "kit_name": kit_name,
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
                    KitV1AssignKitToUserResponse,
                    parse_obj_as(
                        type_=KitV1AssignKitToUserResponse,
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

    async def listuserassignments(
        self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[KitV1ListUserAssignmentsResponse]:
        """
        List all kit assignments for a specific user. Caller must match user_id.

         Errors:
           - PERMISSION_DENIED (403): cannot list assignments for another user
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        user_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[KitV1ListUserAssignmentsResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/users/{encode_path_param(user_id)}/kits/assignments",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    KitV1ListUserAssignmentsResponse,
                    parse_obj_as(
                        type_=KitV1ListUserAssignmentsResponse,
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



import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.kitdef_v1list_kits_response import KitdefV1ListKitsResponse
from ..types.kitdef_v1rename_kit_response import KitdefV1RenameKitResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawKitdefserviceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def listkits(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[KitdefV1ListKitsResponse]:
        """
        Returns all kits in one response — attr_snapshot is not exposed.

         Errors:
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): missing kit:edit scope
           - INTERNAL (500): database failure

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[KitdefV1ListKitsResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/kitdefs",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    KitdefV1ListKitsResponse,
                    parse_obj_as(
                        type_=KitdefV1ListKitsResponse,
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

    def renamekit(
        self, code: str, *, title: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[KitdefV1RenameKitResponse]:
        """
        NotFound when the kit was never captured by the game — vsservice does not
         insert. Only the title changes; code/items/created_at stay the game's.

         Errors:
           - INVALID_ARGUMENT (400): empty code or title
           - NOT_FOUND (404): kit was never captured
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): missing kit:edit scope
           - INTERNAL (500): database failure

        Parameters
        ----------
        code : str
            Upsert key of the kit to rename.

        title : str
            New display title.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[KitdefV1RenameKitResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/kitdefs/{encode_path_param(code)}:rename",
            method="POST",
            json={
                "title": title,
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
                    KitdefV1RenameKitResponse,
                    parse_obj_as(
                        type_=KitdefV1RenameKitResponse,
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


class AsyncRawKitdefserviceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def listkits(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[KitdefV1ListKitsResponse]:
        """
        Returns all kits in one response — attr_snapshot is not exposed.

         Errors:
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): missing kit:edit scope
           - INTERNAL (500): database failure

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[KitdefV1ListKitsResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/kitdefs",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    KitdefV1ListKitsResponse,
                    parse_obj_as(
                        type_=KitdefV1ListKitsResponse,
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

    async def renamekit(
        self, code: str, *, title: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[KitdefV1RenameKitResponse]:
        """
        NotFound when the kit was never captured by the game — vsservice does not
         insert. Only the title changes; code/items/created_at stay the game's.

         Errors:
           - INVALID_ARGUMENT (400): empty code or title
           - NOT_FOUND (404): kit was never captured
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): missing kit:edit scope
           - INTERNAL (500): database failure

        Parameters
        ----------
        code : str
            Upsert key of the kit to rename.

        title : str
            New display title.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[KitdefV1RenameKitResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/kitdefs/{encode_path_param(code)}:rename",
            method="POST",
            json={
                "title": title,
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
                    KitdefV1RenameKitResponse,
                    parse_obj_as(
                        type_=KitdefV1RenameKitResponse,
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



import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.annotation import Annotation
from .types.get_api_annotations_request_visibility import GetApiAnnotationsRequestVisibility
from .types.get_api_annotations_response import GetApiAnnotationsResponse
from .types.patch_api_annotations_id_request_tag import PatchApiAnnotationsIdRequestTag
from .types.patch_api_annotations_id_request_visibility import PatchApiAnnotationsIdRequestVisibility
from .types.post_api_annotations_request_tag import PostApiAnnotationsRequestTag
from .types.post_api_annotations_request_visibility import PostApiAnnotationsRequestVisibility
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawAnnotationsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_annotations(
        self,
        *,
        app_id: typing.Optional[int] = None,
        visibility: typing.Optional[GetApiAnnotationsRequestVisibility] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetApiAnnotationsResponse]:
        """
        Parameters
        ----------
        app_id : typing.Optional[int]
            Filter to one app.

        visibility : typing.Optional[GetApiAnnotationsRequestVisibility]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetApiAnnotationsResponse]
            Annotation list.
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/annotations",
            method="GET",
            params={
                "appId": app_id,
                "visibility": visibility,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetApiAnnotationsResponse,
                    parse_obj_as(
                        type_=GetApiAnnotationsResponse,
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

    def create_an_annotation(
        self,
        *,
        app_id: int,
        body: str,
        tag: PostApiAnnotationsRequestTag,
        visibility: PostApiAnnotationsRequestVisibility,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Annotation]:
        """
        Parameters
        ----------
        app_id : int

        body : str

        tag : PostApiAnnotationsRequestTag

        visibility : PostApiAnnotationsRequestVisibility

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Annotation]
            Created.
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/annotations",
            method="POST",
            json={
                "appId": app_id,
                "body": body,
                "tag": tag,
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
                    Annotation,
                    parse_obj_as(
                        type_=Annotation,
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

    def restore_a_soft_deleted_annotation(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Used by the 30-second undo affordance.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/annotations/{encode_path_param(id)}",
            method="PUT",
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

    def soft_delete_an_annotation(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Marks the annotation deleted. A 30-second undo window is enforced client-side; after that it stays soft-deleted.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/annotations/{encode_path_param(id)}",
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

    def update_an_annotation(
        self,
        id: int,
        *,
        body: typing.Optional[str] = OMIT,
        tag: typing.Optional[PatchApiAnnotationsIdRequestTag] = OMIT,
        visibility: typing.Optional[PatchApiAnnotationsIdRequestVisibility] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        id : int

        body : typing.Optional[str]

        tag : typing.Optional[PatchApiAnnotationsIdRequestTag]

        visibility : typing.Optional[PatchApiAnnotationsIdRequestVisibility]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/annotations/{encode_path_param(id)}",
            method="PATCH",
            json={
                "body": body,
                "tag": tag,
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
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawAnnotationsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_annotations(
        self,
        *,
        app_id: typing.Optional[int] = None,
        visibility: typing.Optional[GetApiAnnotationsRequestVisibility] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetApiAnnotationsResponse]:
        """
        Parameters
        ----------
        app_id : typing.Optional[int]
            Filter to one app.

        visibility : typing.Optional[GetApiAnnotationsRequestVisibility]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetApiAnnotationsResponse]
            Annotation list.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/annotations",
            method="GET",
            params={
                "appId": app_id,
                "visibility": visibility,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetApiAnnotationsResponse,
                    parse_obj_as(
                        type_=GetApiAnnotationsResponse,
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

    async def create_an_annotation(
        self,
        *,
        app_id: int,
        body: str,
        tag: PostApiAnnotationsRequestTag,
        visibility: PostApiAnnotationsRequestVisibility,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Annotation]:
        """
        Parameters
        ----------
        app_id : int

        body : str

        tag : PostApiAnnotationsRequestTag

        visibility : PostApiAnnotationsRequestVisibility

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Annotation]
            Created.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/annotations",
            method="POST",
            json={
                "appId": app_id,
                "body": body,
                "tag": tag,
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
                    Annotation,
                    parse_obj_as(
                        type_=Annotation,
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

    async def restore_a_soft_deleted_annotation(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Used by the 30-second undo affordance.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/annotations/{encode_path_param(id)}",
            method="PUT",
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

    async def soft_delete_an_annotation(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Marks the annotation deleted. A 30-second undo window is enforced client-side; after that it stays soft-deleted.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/annotations/{encode_path_param(id)}",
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

    async def update_an_annotation(
        self,
        id: int,
        *,
        body: typing.Optional[str] = OMIT,
        tag: typing.Optional[PatchApiAnnotationsIdRequestTag] = OMIT,
        visibility: typing.Optional[PatchApiAnnotationsIdRequestVisibility] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        id : int

        body : typing.Optional[str]

        tag : typing.Optional[PatchApiAnnotationsIdRequestTag]

        visibility : typing.Optional[PatchApiAnnotationsIdRequestVisibility]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/annotations/{encode_path_param(id)}",
            method="PATCH",
            json={
                "body": body,
                "tag": tag,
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
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

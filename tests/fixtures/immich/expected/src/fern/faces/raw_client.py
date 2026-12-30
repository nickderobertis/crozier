

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.asset_face_response_dto import AssetFaceResponseDto
from ..types.person_response_dto import PersonResponseDto
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawFacesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_faces(
        self, *, id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[AssetFaceResponseDto]]:
        """
        Retrieve all faces belonging to an asset.

        Parameters
        ----------
        id : str
            Face ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[AssetFaceResponseDto]]

        """
        _response = self._client_wrapper.httpx_client.request(
            "faces",
            method="GET",
            params={
                "id": id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[AssetFaceResponseDto],
                    parse_obj_as(
                        type_=typing.List[AssetFaceResponseDto],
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

    def create_face(
        self,
        *,
        asset_id: str,
        height: int,
        image_height: int,
        image_width: int,
        person_id: str,
        width: int,
        x: int,
        y: int,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Create a new face that has not been discovered by facial recognition. The content of the bounding box is considered a face.

        Parameters
        ----------
        asset_id : str
            Asset ID

        height : int
            Face bounding box height

        image_height : int
            Image height in pixels

        image_width : int
            Image width in pixels

        person_id : str
            Person ID

        width : int
            Face bounding box width

        x : int
            Face bounding box X coordinate

        y : int
            Face bounding box Y coordinate

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "faces",
            method="POST",
            json={
                "assetId": asset_id,
                "height": height,
                "imageHeight": image_height,
                "imageWidth": image_width,
                "personId": person_id,
                "width": width,
                "x": x,
                "y": y,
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

    def reassign_faces_by_id(
        self, id_path_param: str, *, id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[PersonResponseDto]:
        """
        Re-assign the face provided in the body to the person identified by the id in the path parameter.

        Parameters
        ----------
        id_path_param : str

        id : str
            Face ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PersonResponseDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"faces/{encode_path_param(id_path_param)}",
            method="PUT",
            json={
                "id": id,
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
                    PersonResponseDto,
                    parse_obj_as(
                        type_=PersonResponseDto,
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

    def delete_face(
        self, id: str, *, force: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Delete a face identified by the id. Optionally can be force deleted.

        Parameters
        ----------
        id : str

        force : bool
            Force delete even if person has other faces

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"faces/{encode_path_param(id)}",
            method="DELETE",
            json={
                "force": force,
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


class AsyncRawFacesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_faces(
        self, *, id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[AssetFaceResponseDto]]:
        """
        Retrieve all faces belonging to an asset.

        Parameters
        ----------
        id : str
            Face ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[AssetFaceResponseDto]]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "faces",
            method="GET",
            params={
                "id": id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[AssetFaceResponseDto],
                    parse_obj_as(
                        type_=typing.List[AssetFaceResponseDto],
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

    async def create_face(
        self,
        *,
        asset_id: str,
        height: int,
        image_height: int,
        image_width: int,
        person_id: str,
        width: int,
        x: int,
        y: int,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Create a new face that has not been discovered by facial recognition. The content of the bounding box is considered a face.

        Parameters
        ----------
        asset_id : str
            Asset ID

        height : int
            Face bounding box height

        image_height : int
            Image height in pixels

        image_width : int
            Image width in pixels

        person_id : str
            Person ID

        width : int
            Face bounding box width

        x : int
            Face bounding box X coordinate

        y : int
            Face bounding box Y coordinate

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "faces",
            method="POST",
            json={
                "assetId": asset_id,
                "height": height,
                "imageHeight": image_height,
                "imageWidth": image_width,
                "personId": person_id,
                "width": width,
                "x": x,
                "y": y,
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

    async def reassign_faces_by_id(
        self, id_path_param: str, *, id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[PersonResponseDto]:
        """
        Re-assign the face provided in the body to the person identified by the id in the path parameter.

        Parameters
        ----------
        id_path_param : str

        id : str
            Face ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PersonResponseDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"faces/{encode_path_param(id_path_param)}",
            method="PUT",
            json={
                "id": id,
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
                    PersonResponseDto,
                    parse_obj_as(
                        type_=PersonResponseDto,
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

    async def delete_face(
        self, id: str, *, force: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Delete a face identified by the id. Optionally can be force deleted.

        Parameters
        ----------
        id : str

        force : bool
            Force delete even if person has other faces

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"faces/{encode_path_param(id)}",
            method="DELETE",
            json={
                "force": force,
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

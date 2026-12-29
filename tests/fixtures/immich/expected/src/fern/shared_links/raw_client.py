

import datetime as dt
import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.asset_ids_response_dto import AssetIdsResponseDto
from ..types.shared_link_response_dto import SharedLinkResponseDto
from ..types.shared_link_type import SharedLinkType
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawSharedLinksClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_all_shared_links(
        self,
        *,
        album_id: typing.Optional[str] = None,
        id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[SharedLinkResponseDto]]:
        """
        Retrieve a list of all shared links.

        Parameters
        ----------
        album_id : typing.Optional[str]
            Filter by album ID

        id : typing.Optional[str]
            Filter by shared link ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[SharedLinkResponseDto]]

        """
        _response = self._client_wrapper.httpx_client.request(
            "shared-links",
            method="GET",
            params={
                "albumId": album_id,
                "id": id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[SharedLinkResponseDto],
                    parse_obj_as(
                        type_=typing.List[SharedLinkResponseDto],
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

    def create_shared_link(
        self,
        *,
        type: SharedLinkType,
        album_id: typing.Optional[str] = OMIT,
        allow_download: typing.Optional[bool] = OMIT,
        allow_upload: typing.Optional[bool] = OMIT,
        asset_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        description: typing.Optional[str] = OMIT,
        expires_at: typing.Optional[dt.datetime] = OMIT,
        password: typing.Optional[str] = OMIT,
        show_metadata: typing.Optional[bool] = OMIT,
        slug: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SharedLinkResponseDto]:
        """
        Create a new shared link.

        Parameters
        ----------
        type : SharedLinkType

        album_id : typing.Optional[str]
            Album ID (for album sharing)

        allow_download : typing.Optional[bool]
            Allow downloads

        allow_upload : typing.Optional[bool]
            Allow uploads

        asset_ids : typing.Optional[typing.Sequence[str]]
            Asset IDs (for individual assets)

        description : typing.Optional[str]
            Link description

        expires_at : typing.Optional[dt.datetime]
            Expiration date

        password : typing.Optional[str]
            Link password

        show_metadata : typing.Optional[bool]
            Show metadata

        slug : typing.Optional[str]
            Custom URL slug

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SharedLinkResponseDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            "shared-links",
            method="POST",
            json={
                "albumId": album_id,
                "allowDownload": allow_download,
                "allowUpload": allow_upload,
                "assetIds": asset_ids,
                "description": description,
                "expiresAt": expires_at,
                "password": password,
                "showMetadata": show_metadata,
                "slug": slug,
                "type": type,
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
                    SharedLinkResponseDto,
                    parse_obj_as(
                        type_=SharedLinkResponseDto,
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

    def shared_link_login(
        self,
        *,
        password: str,
        key: typing.Optional[str] = None,
        slug: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SharedLinkResponseDto]:
        """
        Login to a password protected shared link

        Parameters
        ----------
        password : str
            Shared link password

        key : typing.Optional[str]

        slug : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SharedLinkResponseDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            "shared-links/login",
            method="POST",
            params={
                "key": key,
                "slug": slug,
            },
            json={
                "password": password,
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
                    SharedLinkResponseDto,
                    parse_obj_as(
                        type_=SharedLinkResponseDto,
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

    def get_my_shared_link(
        self,
        *,
        key: typing.Optional[str] = None,
        slug: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SharedLinkResponseDto]:
        """
        Retrieve the current shared link associated with authentication method.

        Parameters
        ----------
        key : typing.Optional[str]

        slug : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SharedLinkResponseDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            "shared-links/me",
            method="GET",
            params={
                "key": key,
                "slug": slug,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SharedLinkResponseDto,
                    parse_obj_as(
                        type_=SharedLinkResponseDto,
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

    def get_shared_link_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SharedLinkResponseDto]:
        """
        Retrieve a specific shared link by its ID.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SharedLinkResponseDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"shared-links/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SharedLinkResponseDto,
                    parse_obj_as(
                        type_=SharedLinkResponseDto,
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

    def remove_shared_link(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Delete a specific shared link by its ID.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"shared-links/{encode_path_param(id)}",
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

    def update_shared_link(
        self,
        id: str,
        *,
        allow_download: typing.Optional[bool] = OMIT,
        allow_upload: typing.Optional[bool] = OMIT,
        description: typing.Optional[str] = OMIT,
        expires_at: typing.Optional[dt.datetime] = OMIT,
        password: typing.Optional[str] = OMIT,
        show_metadata: typing.Optional[bool] = OMIT,
        slug: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SharedLinkResponseDto]:
        """
        Update an existing shared link by its ID.

        Parameters
        ----------
        id : str

        allow_download : typing.Optional[bool]
            Allow downloads

        allow_upload : typing.Optional[bool]
            Allow uploads

        description : typing.Optional[str]
            Link description

        expires_at : typing.Optional[dt.datetime]
            Expiration date

        password : typing.Optional[str]
            Link password

        show_metadata : typing.Optional[bool]
            Show metadata

        slug : typing.Optional[str]
            Custom URL slug

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SharedLinkResponseDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"shared-links/{encode_path_param(id)}",
            method="PATCH",
            json={
                "allowDownload": allow_download,
                "allowUpload": allow_upload,
                "description": description,
                "expiresAt": expires_at,
                "password": password,
                "showMetadata": show_metadata,
                "slug": slug,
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
                    SharedLinkResponseDto,
                    parse_obj_as(
                        type_=SharedLinkResponseDto,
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

    def add_shared_link_assets(
        self, id: str, *, asset_ids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[AssetIdsResponseDto]]:
        """
        Add assets to a specific shared link by its ID. This endpoint is only relevant for shared link of type individual.

        Parameters
        ----------
        id : str

        asset_ids : typing.Sequence[str]
            Asset IDs

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[AssetIdsResponseDto]]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"shared-links/{encode_path_param(id)}/assets",
            method="PUT",
            json={
                "assetIds": asset_ids,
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
                    typing.List[AssetIdsResponseDto],
                    parse_obj_as(
                        type_=typing.List[AssetIdsResponseDto],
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

    def remove_shared_link_assets(
        self, id: str, *, asset_ids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[AssetIdsResponseDto]]:
        """
        Remove assets from a specific shared link by its ID. This endpoint is only relevant for shared link of type individual.

        Parameters
        ----------
        id : str

        asset_ids : typing.Sequence[str]
            Asset IDs

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[AssetIdsResponseDto]]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"shared-links/{encode_path_param(id)}/assets",
            method="DELETE",
            json={
                "assetIds": asset_ids,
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
                    typing.List[AssetIdsResponseDto],
                    parse_obj_as(
                        type_=typing.List[AssetIdsResponseDto],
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


class AsyncRawSharedLinksClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_all_shared_links(
        self,
        *,
        album_id: typing.Optional[str] = None,
        id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[SharedLinkResponseDto]]:
        """
        Retrieve a list of all shared links.

        Parameters
        ----------
        album_id : typing.Optional[str]
            Filter by album ID

        id : typing.Optional[str]
            Filter by shared link ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[SharedLinkResponseDto]]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "shared-links",
            method="GET",
            params={
                "albumId": album_id,
                "id": id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[SharedLinkResponseDto],
                    parse_obj_as(
                        type_=typing.List[SharedLinkResponseDto],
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

    async def create_shared_link(
        self,
        *,
        type: SharedLinkType,
        album_id: typing.Optional[str] = OMIT,
        allow_download: typing.Optional[bool] = OMIT,
        allow_upload: typing.Optional[bool] = OMIT,
        asset_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        description: typing.Optional[str] = OMIT,
        expires_at: typing.Optional[dt.datetime] = OMIT,
        password: typing.Optional[str] = OMIT,
        show_metadata: typing.Optional[bool] = OMIT,
        slug: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SharedLinkResponseDto]:
        """
        Create a new shared link.

        Parameters
        ----------
        type : SharedLinkType

        album_id : typing.Optional[str]
            Album ID (for album sharing)

        allow_download : typing.Optional[bool]
            Allow downloads

        allow_upload : typing.Optional[bool]
            Allow uploads

        asset_ids : typing.Optional[typing.Sequence[str]]
            Asset IDs (for individual assets)

        description : typing.Optional[str]
            Link description

        expires_at : typing.Optional[dt.datetime]
            Expiration date

        password : typing.Optional[str]
            Link password

        show_metadata : typing.Optional[bool]
            Show metadata

        slug : typing.Optional[str]
            Custom URL slug

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SharedLinkResponseDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "shared-links",
            method="POST",
            json={
                "albumId": album_id,
                "allowDownload": allow_download,
                "allowUpload": allow_upload,
                "assetIds": asset_ids,
                "description": description,
                "expiresAt": expires_at,
                "password": password,
                "showMetadata": show_metadata,
                "slug": slug,
                "type": type,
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
                    SharedLinkResponseDto,
                    parse_obj_as(
                        type_=SharedLinkResponseDto,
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

    async def shared_link_login(
        self,
        *,
        password: str,
        key: typing.Optional[str] = None,
        slug: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SharedLinkResponseDto]:
        """
        Login to a password protected shared link

        Parameters
        ----------
        password : str
            Shared link password

        key : typing.Optional[str]

        slug : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SharedLinkResponseDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "shared-links/login",
            method="POST",
            params={
                "key": key,
                "slug": slug,
            },
            json={
                "password": password,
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
                    SharedLinkResponseDto,
                    parse_obj_as(
                        type_=SharedLinkResponseDto,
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

    async def get_my_shared_link(
        self,
        *,
        key: typing.Optional[str] = None,
        slug: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SharedLinkResponseDto]:
        """
        Retrieve the current shared link associated with authentication method.

        Parameters
        ----------
        key : typing.Optional[str]

        slug : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SharedLinkResponseDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "shared-links/me",
            method="GET",
            params={
                "key": key,
                "slug": slug,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SharedLinkResponseDto,
                    parse_obj_as(
                        type_=SharedLinkResponseDto,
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

    async def get_shared_link_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SharedLinkResponseDto]:
        """
        Retrieve a specific shared link by its ID.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SharedLinkResponseDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"shared-links/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SharedLinkResponseDto,
                    parse_obj_as(
                        type_=SharedLinkResponseDto,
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

    async def remove_shared_link(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Delete a specific shared link by its ID.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"shared-links/{encode_path_param(id)}",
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

    async def update_shared_link(
        self,
        id: str,
        *,
        allow_download: typing.Optional[bool] = OMIT,
        allow_upload: typing.Optional[bool] = OMIT,
        description: typing.Optional[str] = OMIT,
        expires_at: typing.Optional[dt.datetime] = OMIT,
        password: typing.Optional[str] = OMIT,
        show_metadata: typing.Optional[bool] = OMIT,
        slug: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SharedLinkResponseDto]:
        """
        Update an existing shared link by its ID.

        Parameters
        ----------
        id : str

        allow_download : typing.Optional[bool]
            Allow downloads

        allow_upload : typing.Optional[bool]
            Allow uploads

        description : typing.Optional[str]
            Link description

        expires_at : typing.Optional[dt.datetime]
            Expiration date

        password : typing.Optional[str]
            Link password

        show_metadata : typing.Optional[bool]
            Show metadata

        slug : typing.Optional[str]
            Custom URL slug

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SharedLinkResponseDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"shared-links/{encode_path_param(id)}",
            method="PATCH",
            json={
                "allowDownload": allow_download,
                "allowUpload": allow_upload,
                "description": description,
                "expiresAt": expires_at,
                "password": password,
                "showMetadata": show_metadata,
                "slug": slug,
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
                    SharedLinkResponseDto,
                    parse_obj_as(
                        type_=SharedLinkResponseDto,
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

    async def add_shared_link_assets(
        self, id: str, *, asset_ids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[AssetIdsResponseDto]]:
        """
        Add assets to a specific shared link by its ID. This endpoint is only relevant for shared link of type individual.

        Parameters
        ----------
        id : str

        asset_ids : typing.Sequence[str]
            Asset IDs

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[AssetIdsResponseDto]]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"shared-links/{encode_path_param(id)}/assets",
            method="PUT",
            json={
                "assetIds": asset_ids,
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
                    typing.List[AssetIdsResponseDto],
                    parse_obj_as(
                        type_=typing.List[AssetIdsResponseDto],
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

    async def remove_shared_link_assets(
        self, id: str, *, asset_ids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[AssetIdsResponseDto]]:
        """
        Remove assets from a specific shared link by its ID. This endpoint is only relevant for shared link of type individual.

        Parameters
        ----------
        id : str

        asset_ids : typing.Sequence[str]
            Asset IDs

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[AssetIdsResponseDto]]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"shared-links/{encode_path_param(id)}/assets",
            method="DELETE",
            json={
                "assetIds": asset_ids,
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
                    typing.List[AssetIdsResponseDto],
                    parse_obj_as(
                        type_=typing.List[AssetIdsResponseDto],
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

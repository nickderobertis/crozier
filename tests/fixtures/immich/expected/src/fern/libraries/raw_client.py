

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.library_response_dto import LibraryResponseDto
from ..types.library_stats_response_dto import LibraryStatsResponseDto
from ..types.validate_library_response_dto import ValidateLibraryResponseDto
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawLibrariesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_all_libraries(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[LibraryResponseDto]]:
        """
        Retrieve a list of external libraries.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[LibraryResponseDto]]

        """
        _response = self._client_wrapper.httpx_client.request(
            "libraries",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[LibraryResponseDto],
                    parse_obj_as(
                        type_=typing.List[LibraryResponseDto],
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

    def create_library(
        self,
        *,
        owner_id: str,
        exclusion_patterns: typing.Optional[typing.Sequence[str]] = OMIT,
        import_paths: typing.Optional[typing.Sequence[str]] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[LibraryResponseDto]:
        """
        Create a new external library.

        Parameters
        ----------
        owner_id : str
            Owner user ID

        exclusion_patterns : typing.Optional[typing.Sequence[str]]
            Exclusion patterns (max 128)

        import_paths : typing.Optional[typing.Sequence[str]]
            Import paths (max 128)

        name : typing.Optional[str]
            Library name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[LibraryResponseDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            "libraries",
            method="POST",
            json={
                "exclusionPatterns": exclusion_patterns,
                "importPaths": import_paths,
                "name": name,
                "ownerId": owner_id,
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
                    LibraryResponseDto,
                    parse_obj_as(
                        type_=LibraryResponseDto,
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

    def get_library(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[LibraryResponseDto]:
        """
        Retrieve an external library by its ID.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[LibraryResponseDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"libraries/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    LibraryResponseDto,
                    parse_obj_as(
                        type_=LibraryResponseDto,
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

    def update_library(
        self,
        id: str,
        *,
        exclusion_patterns: typing.Optional[typing.Sequence[str]] = OMIT,
        import_paths: typing.Optional[typing.Sequence[str]] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[LibraryResponseDto]:
        """
        Update an existing external library.

        Parameters
        ----------
        id : str

        exclusion_patterns : typing.Optional[typing.Sequence[str]]
            Exclusion patterns (max 128)

        import_paths : typing.Optional[typing.Sequence[str]]
            Import paths (max 128)

        name : typing.Optional[str]
            Library name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[LibraryResponseDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"libraries/{encode_path_param(id)}",
            method="PUT",
            json={
                "exclusionPatterns": exclusion_patterns,
                "importPaths": import_paths,
                "name": name,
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
                    LibraryResponseDto,
                    parse_obj_as(
                        type_=LibraryResponseDto,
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

    def delete_library(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[None]:
        """
        Delete an external library by its ID.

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
            f"libraries/{encode_path_param(id)}",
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

    def scan_library(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[None]:
        """
        Queue a scan for the external library to find and import new assets.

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
            f"libraries/{encode_path_param(id)}/scan",
            method="POST",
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

    def get_library_statistics(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[LibraryStatsResponseDto]:
        """
        Retrieve statistics for a specific external library, including number of videos, images, and storage usage.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[LibraryStatsResponseDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"libraries/{encode_path_param(id)}/statistics",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    LibraryStatsResponseDto,
                    parse_obj_as(
                        type_=LibraryStatsResponseDto,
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

    def validate(
        self,
        id: str,
        *,
        exclusion_patterns: typing.Optional[typing.Sequence[str]] = OMIT,
        import_paths: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ValidateLibraryResponseDto]:
        """
        Validate the settings of an external library.

        Parameters
        ----------
        id : str

        exclusion_patterns : typing.Optional[typing.Sequence[str]]
            Exclusion patterns (max 128)

        import_paths : typing.Optional[typing.Sequence[str]]
            Import paths to validate (max 128)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ValidateLibraryResponseDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"libraries/{encode_path_param(id)}/validate",
            method="POST",
            json={
                "exclusionPatterns": exclusion_patterns,
                "importPaths": import_paths,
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
                    ValidateLibraryResponseDto,
                    parse_obj_as(
                        type_=ValidateLibraryResponseDto,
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


class AsyncRawLibrariesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_all_libraries(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[LibraryResponseDto]]:
        """
        Retrieve a list of external libraries.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[LibraryResponseDto]]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "libraries",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[LibraryResponseDto],
                    parse_obj_as(
                        type_=typing.List[LibraryResponseDto],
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

    async def create_library(
        self,
        *,
        owner_id: str,
        exclusion_patterns: typing.Optional[typing.Sequence[str]] = OMIT,
        import_paths: typing.Optional[typing.Sequence[str]] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[LibraryResponseDto]:
        """
        Create a new external library.

        Parameters
        ----------
        owner_id : str
            Owner user ID

        exclusion_patterns : typing.Optional[typing.Sequence[str]]
            Exclusion patterns (max 128)

        import_paths : typing.Optional[typing.Sequence[str]]
            Import paths (max 128)

        name : typing.Optional[str]
            Library name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[LibraryResponseDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "libraries",
            method="POST",
            json={
                "exclusionPatterns": exclusion_patterns,
                "importPaths": import_paths,
                "name": name,
                "ownerId": owner_id,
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
                    LibraryResponseDto,
                    parse_obj_as(
                        type_=LibraryResponseDto,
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

    async def get_library(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[LibraryResponseDto]:
        """
        Retrieve an external library by its ID.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[LibraryResponseDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"libraries/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    LibraryResponseDto,
                    parse_obj_as(
                        type_=LibraryResponseDto,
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

    async def update_library(
        self,
        id: str,
        *,
        exclusion_patterns: typing.Optional[typing.Sequence[str]] = OMIT,
        import_paths: typing.Optional[typing.Sequence[str]] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[LibraryResponseDto]:
        """
        Update an existing external library.

        Parameters
        ----------
        id : str

        exclusion_patterns : typing.Optional[typing.Sequence[str]]
            Exclusion patterns (max 128)

        import_paths : typing.Optional[typing.Sequence[str]]
            Import paths (max 128)

        name : typing.Optional[str]
            Library name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[LibraryResponseDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"libraries/{encode_path_param(id)}",
            method="PUT",
            json={
                "exclusionPatterns": exclusion_patterns,
                "importPaths": import_paths,
                "name": name,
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
                    LibraryResponseDto,
                    parse_obj_as(
                        type_=LibraryResponseDto,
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

    async def delete_library(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Delete an external library by its ID.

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
            f"libraries/{encode_path_param(id)}",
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

    async def scan_library(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Queue a scan for the external library to find and import new assets.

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
            f"libraries/{encode_path_param(id)}/scan",
            method="POST",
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

    async def get_library_statistics(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[LibraryStatsResponseDto]:
        """
        Retrieve statistics for a specific external library, including number of videos, images, and storage usage.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[LibraryStatsResponseDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"libraries/{encode_path_param(id)}/statistics",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    LibraryStatsResponseDto,
                    parse_obj_as(
                        type_=LibraryStatsResponseDto,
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

    async def validate(
        self,
        id: str,
        *,
        exclusion_patterns: typing.Optional[typing.Sequence[str]] = OMIT,
        import_paths: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ValidateLibraryResponseDto]:
        """
        Validate the settings of an external library.

        Parameters
        ----------
        id : str

        exclusion_patterns : typing.Optional[typing.Sequence[str]]
            Exclusion patterns (max 128)

        import_paths : typing.Optional[typing.Sequence[str]]
            Import paths to validate (max 128)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ValidateLibraryResponseDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"libraries/{encode_path_param(id)}/validate",
            method="POST",
            json={
                "exclusionPatterns": exclusion_patterns,
                "importPaths": import_paths,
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
                    ValidateLibraryResponseDto,
                    parse_obj_as(
                        type_=ValidateLibraryResponseDto,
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

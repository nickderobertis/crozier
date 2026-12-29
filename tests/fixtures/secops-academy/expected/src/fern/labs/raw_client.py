

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.not_found_error import NotFoundError
from ..errors.unauthorized_error import UnauthorizedError
from ..types.error_response import ErrorResponse
from ..types.lab_detail import LabDetail
from ..types.lab_list_response import LabListResponse
from .types.get_labs_request_difficulty import GetLabsRequestDifficulty
from pydantic import ValidationError


class RawLabsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_labs(
        self,
        *,
        category: typing.Optional[str] = None,
        difficulty: typing.Optional[GetLabsRequestDifficulty] = None,
        page: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[LabListResponse]:
        """
        Retorna el catálogo completo de laboratorios. Permite filtrar por categoría
        de vulnerabilidad OWASP y por nivel de dificultad.

        Parameters
        ----------
        category : typing.Optional[str]
            Filtrar por categoría OWASP (e.g. injection, xss, broken-auth)

        difficulty : typing.Optional[GetLabsRequestDifficulty]
            Filtrar por nivel de dificultad

        page : typing.Optional[int]
            Número de página para paginación

        limit : typing.Optional[int]
            Cantidad de resultados por página

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[LabListResponse]
            Lista de laboratorios
        """
        _response = self._client_wrapper.httpx_client.request(
            "labs",
            method="GET",
            params={
                "category": category,
                "difficulty": difficulty,
                "page": page,
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    LabListResponse,
                    parse_obj_as(
                        type_=LabListResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_lab_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[LabDetail]:
        """
        Retorna el detalle completo de un laboratorio, incluyendo la descripción
        de la vulnerabilidad, el fragmento de código vulnerable y las actividades
        interactivas asociadas.

        Parameters
        ----------
        id : str
            Identificador único del laboratorio

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[LabDetail]
            Detalle del laboratorio
        """
        _response = self._client_wrapper.httpx_client.request(
            f"labs/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    LabDetail,
                    parse_obj_as(
                        type_=LabDetail,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawLabsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_labs(
        self,
        *,
        category: typing.Optional[str] = None,
        difficulty: typing.Optional[GetLabsRequestDifficulty] = None,
        page: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[LabListResponse]:
        """
        Retorna el catálogo completo de laboratorios. Permite filtrar por categoría
        de vulnerabilidad OWASP y por nivel de dificultad.

        Parameters
        ----------
        category : typing.Optional[str]
            Filtrar por categoría OWASP (e.g. injection, xss, broken-auth)

        difficulty : typing.Optional[GetLabsRequestDifficulty]
            Filtrar por nivel de dificultad

        page : typing.Optional[int]
            Número de página para paginación

        limit : typing.Optional[int]
            Cantidad de resultados por página

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[LabListResponse]
            Lista de laboratorios
        """
        _response = await self._client_wrapper.httpx_client.request(
            "labs",
            method="GET",
            params={
                "category": category,
                "difficulty": difficulty,
                "page": page,
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    LabListResponse,
                    parse_obj_as(
                        type_=LabListResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_lab_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[LabDetail]:
        """
        Retorna el detalle completo de un laboratorio, incluyendo la descripción
        de la vulnerabilidad, el fragmento de código vulnerable y las actividades
        interactivas asociadas.

        Parameters
        ----------
        id : str
            Identificador único del laboratorio

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[LabDetail]
            Detalle del laboratorio
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"labs/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    LabDetail,
                    parse_obj_as(
                        type_=LabDetail,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

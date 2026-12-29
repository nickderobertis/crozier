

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
from ..errors.bad_request_error import BadRequestError
from ..errors.not_found_error import NotFoundError
from ..errors.unauthorized_error import UnauthorizedError
from ..types.error_response import ErrorResponse
from ..types.submit_response import SubmitResponse
from .types.submit_request_answer import SubmitRequestAnswer
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawResolutionClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def submit_lab_answer(
        self,
        id: str,
        activity_id_path_param: str,
        *,
        activity_id: str,
        answer: SubmitRequestAnswer,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SubmitResponse]:
        """
        Valiga la respuesta del estudiante para una actividad del laboratorio.
        El sistema puede utilizar coincidencia exacta, lista de respuestas válidas
        o validación por palabras clave. Retorna retroalimentación inmediata y
        actualiza el puntaje del usuario.

        Parameters
        ----------
        id : str
            Identificador único del laboratorio

        activity_id_path_param : str
            Identificador único de la actividad

        activity_id : str

        answer : SubmitRequestAnswer
            Respuesta del estudiante (string, índice de opción o lista de strings).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SubmitResponse]
            Resultado de la validación con retroalimentación
        """
        _response = self._client_wrapper.httpx_client.request(
            f"labs/{encode_path_param(id)}/activities/{encode_path_param(activity_id_path_param)}/submit",
            method="POST",
            json={
                "activityId": activity_id,
                "answer": convert_and_respect_annotation_metadata(
                    object_=answer, annotation=SubmitRequestAnswer, direction="write"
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
                    SubmitResponse,
                    parse_obj_as(
                        type_=SubmitResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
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


class AsyncRawResolutionClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def submit_lab_answer(
        self,
        id: str,
        activity_id_path_param: str,
        *,
        activity_id: str,
        answer: SubmitRequestAnswer,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SubmitResponse]:
        """
        Valiga la respuesta del estudiante para una actividad del laboratorio.
        El sistema puede utilizar coincidencia exacta, lista de respuestas válidas
        o validación por palabras clave. Retorna retroalimentación inmediata y
        actualiza el puntaje del usuario.

        Parameters
        ----------
        id : str
            Identificador único del laboratorio

        activity_id_path_param : str
            Identificador único de la actividad

        activity_id : str

        answer : SubmitRequestAnswer
            Respuesta del estudiante (string, índice de opción o lista de strings).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SubmitResponse]
            Resultado de la validación con retroalimentación
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"labs/{encode_path_param(id)}/activities/{encode_path_param(activity_id_path_param)}/submit",
            method="POST",
            json={
                "activityId": activity_id,
                "answer": convert_and_respect_annotation_metadata(
                    object_=answer, annotation=SubmitRequestAnswer, direction="write"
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
                    SubmitResponse,
                    parse_obj_as(
                        type_=SubmitResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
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

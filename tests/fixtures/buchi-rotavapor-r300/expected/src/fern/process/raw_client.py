

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..errors.bad_request_error import BadRequestError
from ..errors.content_too_large_error import ContentTooLargeError
from ..errors.forbidden_error import ForbiddenError
from ..errors.internal_server_error import InternalServerError
from ..errors.method_not_allowed_error import MethodNotAllowedError
from ..errors.unauthorized_error import UnauthorizedError
from ..errors.unsupported_media_type_error import UnsupportedMediaTypeError
from ..types.error import Error
from ..types.process import Process
from ..types.process_cooling import ProcessCooling
from ..types.process_global_status import ProcessGlobalStatus
from ..types.process_heating import ProcessHeating
from ..types.process_lift import ProcessLift
from ..types.process_program import ProcessProgram
from ..types.process_rotation import ProcessRotation
from ..types.process_vacuum import ProcessVacuum
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawProcessClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_process(self, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[Process]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Process]
            Valid Process response.
        """
        _response = self._client_wrapper.httpx_client.request(
            "process",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Process,
                    parse_obj_as(
                        type_=Process,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Dict[str, typing.Any],
                        parse_obj_as(
                            type_=typing.Dict[str, typing.Any],
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 405:
                raise MethodNotAllowedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    def change_process(
        self,
        *,
        heating: typing.Optional[ProcessHeating] = OMIT,
        cooling: typing.Optional[ProcessCooling] = OMIT,
        vacuum: typing.Optional[ProcessVacuum] = OMIT,
        rotation: typing.Optional[ProcessRotation] = OMIT,
        lift: typing.Optional[ProcessLift] = OMIT,
        program: typing.Optional[ProcessProgram] = OMIT,
        global_status: typing.Optional[ProcessGlobalStatus] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Process]:
        """
        Parameters
        ----------
        heating : typing.Optional[ProcessHeating]
            Heating related parameters

        cooling : typing.Optional[ProcessCooling]
            Cooling related parameters

        vacuum : typing.Optional[ProcessVacuum]
            Vacuum related parameters.

        rotation : typing.Optional[ProcessRotation]
            Rotation related parameters

        lift : typing.Optional[ProcessLift]
            Evaporating flask lift related parameters.

        program : typing.Optional[ProcessProgram]
            The program currently in use.

        global_status : typing.Optional[ProcessGlobalStatus]
            Global instrument status.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Process]
            Valid Process response.
        """
        _response = self._client_wrapper.httpx_client.request(
            "process",
            method="PUT",
            json={
                "heating": convert_and_respect_annotation_metadata(
                    object_=heating, annotation=ProcessHeating, direction="write"
                ),
                "cooling": convert_and_respect_annotation_metadata(
                    object_=cooling, annotation=ProcessCooling, direction="write"
                ),
                "vacuum": convert_and_respect_annotation_metadata(
                    object_=vacuum, annotation=ProcessVacuum, direction="write"
                ),
                "rotation": convert_and_respect_annotation_metadata(
                    object_=rotation, annotation=ProcessRotation, direction="write"
                ),
                "lift": convert_and_respect_annotation_metadata(
                    object_=lift, annotation=ProcessLift, direction="write"
                ),
                "program": convert_and_respect_annotation_metadata(
                    object_=program, annotation=ProcessProgram, direction="write"
                ),
                "globalStatus": convert_and_respect_annotation_metadata(
                    object_=global_status, annotation=ProcessGlobalStatus, direction="write"
                ),
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Process,
                    parse_obj_as(
                        type_=Process,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Dict[str, typing.Any],
                        parse_obj_as(
                            type_=typing.Dict[str, typing.Any],
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 405:
                raise MethodNotAllowedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 413:
                raise ContentTooLargeError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 415:
                raise UnsupportedMediaTypeError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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


class AsyncRawProcessClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_process(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Process]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Process]
            Valid Process response.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "process",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Process,
                    parse_obj_as(
                        type_=Process,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Dict[str, typing.Any],
                        parse_obj_as(
                            type_=typing.Dict[str, typing.Any],
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 405:
                raise MethodNotAllowedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    async def change_process(
        self,
        *,
        heating: typing.Optional[ProcessHeating] = OMIT,
        cooling: typing.Optional[ProcessCooling] = OMIT,
        vacuum: typing.Optional[ProcessVacuum] = OMIT,
        rotation: typing.Optional[ProcessRotation] = OMIT,
        lift: typing.Optional[ProcessLift] = OMIT,
        program: typing.Optional[ProcessProgram] = OMIT,
        global_status: typing.Optional[ProcessGlobalStatus] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Process]:
        """
        Parameters
        ----------
        heating : typing.Optional[ProcessHeating]
            Heating related parameters

        cooling : typing.Optional[ProcessCooling]
            Cooling related parameters

        vacuum : typing.Optional[ProcessVacuum]
            Vacuum related parameters.

        rotation : typing.Optional[ProcessRotation]
            Rotation related parameters

        lift : typing.Optional[ProcessLift]
            Evaporating flask lift related parameters.

        program : typing.Optional[ProcessProgram]
            The program currently in use.

        global_status : typing.Optional[ProcessGlobalStatus]
            Global instrument status.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Process]
            Valid Process response.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "process",
            method="PUT",
            json={
                "heating": convert_and_respect_annotation_metadata(
                    object_=heating, annotation=ProcessHeating, direction="write"
                ),
                "cooling": convert_and_respect_annotation_metadata(
                    object_=cooling, annotation=ProcessCooling, direction="write"
                ),
                "vacuum": convert_and_respect_annotation_metadata(
                    object_=vacuum, annotation=ProcessVacuum, direction="write"
                ),
                "rotation": convert_and_respect_annotation_metadata(
                    object_=rotation, annotation=ProcessRotation, direction="write"
                ),
                "lift": convert_and_respect_annotation_metadata(
                    object_=lift, annotation=ProcessLift, direction="write"
                ),
                "program": convert_and_respect_annotation_metadata(
                    object_=program, annotation=ProcessProgram, direction="write"
                ),
                "globalStatus": convert_and_respect_annotation_metadata(
                    object_=global_status, annotation=ProcessGlobalStatus, direction="write"
                ),
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Process,
                    parse_obj_as(
                        type_=Process,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Dict[str, typing.Any],
                        parse_obj_as(
                            type_=typing.Dict[str, typing.Any],
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 405:
                raise MethodNotAllowedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 413:
                raise ContentTooLargeError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 415:
                raise UnsupportedMediaTypeError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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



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
from ..types.settings import Settings
from ..types.settings_cooling import SettingsCooling
from ..types.settings_display import SettingsDisplay
from ..types.settings_heating import SettingsHeating
from ..types.settings_lift import SettingsLift
from ..types.settings_network import SettingsNetwork
from ..types.settings_program import SettingsProgram
from ..types.settings_rotation import SettingsRotation
from ..types.settings_sounds import SettingsSounds
from ..types.settings_vacuum import SettingsVacuum
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawSettingsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_settings(self, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[Settings]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Settings]
            Valid Settings response.
        """
        _response = self._client_wrapper.httpx_client.request(
            "settings",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Settings,
                    parse_obj_as(
                        type_=Settings,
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

    def change_settings(
        self,
        *,
        network: typing.Optional[SettingsNetwork] = OMIT,
        display: typing.Optional[SettingsDisplay] = OMIT,
        sounds: typing.Optional[SettingsSounds] = OMIT,
        vacuum: typing.Optional[SettingsVacuum] = OMIT,
        rotation: typing.Optional[SettingsRotation] = OMIT,
        heating: typing.Optional[SettingsHeating] = OMIT,
        cooling: typing.Optional[SettingsCooling] = OMIT,
        lift: typing.Optional[SettingsLift] = OMIT,
        program: typing.Optional[SettingsProgram] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Settings]:
        """
        This endpoint is used to change current instrument settings.

        Parameters
        ----------
        network : typing.Optional[SettingsNetwork]
            Network settings.

        display : typing.Optional[SettingsDisplay]
            Interface display settings.

        sounds : typing.Optional[SettingsSounds]
            Sound settings.

        vacuum : typing.Optional[SettingsVacuum]
            Vacuum related settings.

        rotation : typing.Optional[SettingsRotation]
            Rotation related settings.

        heating : typing.Optional[SettingsHeating]
            Heating related settings.

        cooling : typing.Optional[SettingsCooling]
            Cooling related settings.

        lift : typing.Optional[SettingsLift]
            Lift related settings.

        program : typing.Optional[SettingsProgram]
            Program related settings.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Settings]
            Valid Settings response.
        """
        _response = self._client_wrapper.httpx_client.request(
            "settings",
            method="PUT",
            json={
                "network": convert_and_respect_annotation_metadata(
                    object_=network, annotation=SettingsNetwork, direction="write"
                ),
                "display": convert_and_respect_annotation_metadata(
                    object_=display, annotation=SettingsDisplay, direction="write"
                ),
                "sounds": convert_and_respect_annotation_metadata(
                    object_=sounds, annotation=SettingsSounds, direction="write"
                ),
                "vacuum": convert_and_respect_annotation_metadata(
                    object_=vacuum, annotation=SettingsVacuum, direction="write"
                ),
                "rotation": convert_and_respect_annotation_metadata(
                    object_=rotation, annotation=SettingsRotation, direction="write"
                ),
                "heating": convert_and_respect_annotation_metadata(
                    object_=heating, annotation=SettingsHeating, direction="write"
                ),
                "cooling": convert_and_respect_annotation_metadata(
                    object_=cooling, annotation=SettingsCooling, direction="write"
                ),
                "lift": convert_and_respect_annotation_metadata(
                    object_=lift, annotation=SettingsLift, direction="write"
                ),
                "program": convert_and_respect_annotation_metadata(
                    object_=program, annotation=SettingsProgram, direction="write"
                ),
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Settings,
                    parse_obj_as(
                        type_=Settings,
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


class AsyncRawSettingsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_settings(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Settings]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Settings]
            Valid Settings response.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "settings",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Settings,
                    parse_obj_as(
                        type_=Settings,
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

    async def change_settings(
        self,
        *,
        network: typing.Optional[SettingsNetwork] = OMIT,
        display: typing.Optional[SettingsDisplay] = OMIT,
        sounds: typing.Optional[SettingsSounds] = OMIT,
        vacuum: typing.Optional[SettingsVacuum] = OMIT,
        rotation: typing.Optional[SettingsRotation] = OMIT,
        heating: typing.Optional[SettingsHeating] = OMIT,
        cooling: typing.Optional[SettingsCooling] = OMIT,
        lift: typing.Optional[SettingsLift] = OMIT,
        program: typing.Optional[SettingsProgram] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Settings]:
        """
        This endpoint is used to change current instrument settings.

        Parameters
        ----------
        network : typing.Optional[SettingsNetwork]
            Network settings.

        display : typing.Optional[SettingsDisplay]
            Interface display settings.

        sounds : typing.Optional[SettingsSounds]
            Sound settings.

        vacuum : typing.Optional[SettingsVacuum]
            Vacuum related settings.

        rotation : typing.Optional[SettingsRotation]
            Rotation related settings.

        heating : typing.Optional[SettingsHeating]
            Heating related settings.

        cooling : typing.Optional[SettingsCooling]
            Cooling related settings.

        lift : typing.Optional[SettingsLift]
            Lift related settings.

        program : typing.Optional[SettingsProgram]
            Program related settings.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Settings]
            Valid Settings response.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "settings",
            method="PUT",
            json={
                "network": convert_and_respect_annotation_metadata(
                    object_=network, annotation=SettingsNetwork, direction="write"
                ),
                "display": convert_and_respect_annotation_metadata(
                    object_=display, annotation=SettingsDisplay, direction="write"
                ),
                "sounds": convert_and_respect_annotation_metadata(
                    object_=sounds, annotation=SettingsSounds, direction="write"
                ),
                "vacuum": convert_and_respect_annotation_metadata(
                    object_=vacuum, annotation=SettingsVacuum, direction="write"
                ),
                "rotation": convert_and_respect_annotation_metadata(
                    object_=rotation, annotation=SettingsRotation, direction="write"
                ),
                "heating": convert_and_respect_annotation_metadata(
                    object_=heating, annotation=SettingsHeating, direction="write"
                ),
                "cooling": convert_and_respect_annotation_metadata(
                    object_=cooling, annotation=SettingsCooling, direction="write"
                ),
                "lift": convert_and_respect_annotation_metadata(
                    object_=lift, annotation=SettingsLift, direction="write"
                ),
                "program": convert_and_respect_annotation_metadata(
                    object_=program, annotation=SettingsProgram, direction="write"
                ),
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Settings,
                    parse_obj_as(
                        type_=Settings,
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

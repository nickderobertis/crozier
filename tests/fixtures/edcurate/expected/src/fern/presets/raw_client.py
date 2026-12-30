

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
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.http_validation_error import HttpValidationError
from ..types.paginated_response_preset_response import PaginatedResponsePresetResponse
from ..types.preset_default_response import PresetDefaultResponse
from ..types.preset_response import PresetResponse
from ..types.source_weights import SourceWeights
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawPresetsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_presets(
        self,
        *,
        page: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PaginatedResponsePresetResponse]:
        """
        List classroom presets for the current user (paginated).

        Parameters
        ----------
        page : typing.Optional[int]

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PaginatedResponsePresetResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/presets/",
            method="GET",
            params={
                "page": page,
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PaginatedResponsePresetResponse,
                    parse_obj_as(
                        type_=PaginatedResponsePresetResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def create_preset(
        self,
        *,
        name: str,
        subject: str,
        year_level: str,
        country: str,
        is_default: typing.Optional[bool] = OMIT,
        curriculum_framework: typing.Optional[str] = OMIT,
        state_region: typing.Optional[str] = OMIT,
        city: typing.Optional[str] = OMIT,
        teaching_language: typing.Optional[str] = OMIT,
        class_size: typing.Optional[int] = OMIT,
        eal_d_students: typing.Optional[int] = OMIT,
        reading_support_students: typing.Optional[int] = OMIT,
        extension_students: typing.Optional[int] = OMIT,
        student_interests: typing.Optional[typing.Sequence[str]] = OMIT,
        language_backgrounds: typing.Optional[typing.Sequence[str]] = OMIT,
        average_reading_level: typing.Optional[str] = OMIT,
        source_weights: typing.Optional[SourceWeights] = OMIT,
        additional_notes: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PresetResponse]:
        """
        Create a new classroom preset.

        Parameters
        ----------
        name : str

        subject : str

        year_level : str

        country : str

        is_default : typing.Optional[bool]

        curriculum_framework : typing.Optional[str]

        state_region : typing.Optional[str]

        city : typing.Optional[str]

        teaching_language : typing.Optional[str]

        class_size : typing.Optional[int]

        eal_d_students : typing.Optional[int]

        reading_support_students : typing.Optional[int]

        extension_students : typing.Optional[int]

        student_interests : typing.Optional[typing.Sequence[str]]

        language_backgrounds : typing.Optional[typing.Sequence[str]]

        average_reading_level : typing.Optional[str]

        source_weights : typing.Optional[SourceWeights]

        additional_notes : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PresetResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/presets/",
            method="POST",
            json={
                "name": name,
                "is_default": is_default,
                "curriculum_framework": curriculum_framework,
                "subject": subject,
                "year_level": year_level,
                "country": country,
                "state_region": state_region,
                "city": city,
                "teaching_language": teaching_language,
                "class_size": class_size,
                "eal_d_students": eal_d_students,
                "reading_support_students": reading_support_students,
                "extension_students": extension_students,
                "student_interests": student_interests,
                "language_backgrounds": language_backgrounds,
                "average_reading_level": average_reading_level,
                "source_weights": convert_and_respect_annotation_metadata(
                    object_=source_weights, annotation=SourceWeights, direction="write"
                ),
                "additional_notes": additional_notes,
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
                    PresetResponse,
                    parse_obj_as(
                        type_=PresetResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def get_preset(
        self, preset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[PresetResponse]:
        """
        Get a single classroom preset by id.

        Parameters
        ----------
        preset_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PresetResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/presets/{encode_path_param(preset_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PresetResponse,
                    parse_obj_as(
                        type_=PresetResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def update_preset(
        self,
        preset_id: str,
        *,
        name: str,
        subject: str,
        year_level: str,
        country: str,
        is_default: typing.Optional[bool] = OMIT,
        curriculum_framework: typing.Optional[str] = OMIT,
        state_region: typing.Optional[str] = OMIT,
        city: typing.Optional[str] = OMIT,
        teaching_language: typing.Optional[str] = OMIT,
        class_size: typing.Optional[int] = OMIT,
        eal_d_students: typing.Optional[int] = OMIT,
        reading_support_students: typing.Optional[int] = OMIT,
        extension_students: typing.Optional[int] = OMIT,
        student_interests: typing.Optional[typing.Sequence[str]] = OMIT,
        language_backgrounds: typing.Optional[typing.Sequence[str]] = OMIT,
        average_reading_level: typing.Optional[str] = OMIT,
        source_weights: typing.Optional[SourceWeights] = OMIT,
        additional_notes: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PresetResponse]:
        """
        Full update of a classroom preset.

        Parameters
        ----------
        preset_id : str

        name : str

        subject : str

        year_level : str

        country : str

        is_default : typing.Optional[bool]

        curriculum_framework : typing.Optional[str]

        state_region : typing.Optional[str]

        city : typing.Optional[str]

        teaching_language : typing.Optional[str]

        class_size : typing.Optional[int]

        eal_d_students : typing.Optional[int]

        reading_support_students : typing.Optional[int]

        extension_students : typing.Optional[int]

        student_interests : typing.Optional[typing.Sequence[str]]

        language_backgrounds : typing.Optional[typing.Sequence[str]]

        average_reading_level : typing.Optional[str]

        source_weights : typing.Optional[SourceWeights]

        additional_notes : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PresetResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/presets/{encode_path_param(preset_id)}",
            method="PUT",
            json={
                "name": name,
                "is_default": is_default,
                "curriculum_framework": curriculum_framework,
                "subject": subject,
                "year_level": year_level,
                "country": country,
                "state_region": state_region,
                "city": city,
                "teaching_language": teaching_language,
                "class_size": class_size,
                "eal_d_students": eal_d_students,
                "reading_support_students": reading_support_students,
                "extension_students": extension_students,
                "student_interests": student_interests,
                "language_backgrounds": language_backgrounds,
                "average_reading_level": average_reading_level,
                "source_weights": convert_and_respect_annotation_metadata(
                    object_=source_weights, annotation=SourceWeights, direction="write"
                ),
                "additional_notes": additional_notes,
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
                    PresetResponse,
                    parse_obj_as(
                        type_=PresetResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def delete_preset(
        self, preset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Delete a classroom preset. Returns 409 if it is the default.

        Parameters
        ----------
        preset_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/presets/{encode_path_param(preset_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def set_default_preset(
        self, preset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[PresetDefaultResponse]:
        """
        Set a classroom preset as the default (atomic swap).

        Parameters
        ----------
        preset_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PresetDefaultResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/presets/{encode_path_param(preset_id)}/default",
            method="PATCH",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PresetDefaultResponse,
                    parse_obj_as(
                        type_=PresetDefaultResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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


class AsyncRawPresetsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_presets(
        self,
        *,
        page: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PaginatedResponsePresetResponse]:
        """
        List classroom presets for the current user (paginated).

        Parameters
        ----------
        page : typing.Optional[int]

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PaginatedResponsePresetResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/presets/",
            method="GET",
            params={
                "page": page,
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PaginatedResponsePresetResponse,
                    parse_obj_as(
                        type_=PaginatedResponsePresetResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def create_preset(
        self,
        *,
        name: str,
        subject: str,
        year_level: str,
        country: str,
        is_default: typing.Optional[bool] = OMIT,
        curriculum_framework: typing.Optional[str] = OMIT,
        state_region: typing.Optional[str] = OMIT,
        city: typing.Optional[str] = OMIT,
        teaching_language: typing.Optional[str] = OMIT,
        class_size: typing.Optional[int] = OMIT,
        eal_d_students: typing.Optional[int] = OMIT,
        reading_support_students: typing.Optional[int] = OMIT,
        extension_students: typing.Optional[int] = OMIT,
        student_interests: typing.Optional[typing.Sequence[str]] = OMIT,
        language_backgrounds: typing.Optional[typing.Sequence[str]] = OMIT,
        average_reading_level: typing.Optional[str] = OMIT,
        source_weights: typing.Optional[SourceWeights] = OMIT,
        additional_notes: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PresetResponse]:
        """
        Create a new classroom preset.

        Parameters
        ----------
        name : str

        subject : str

        year_level : str

        country : str

        is_default : typing.Optional[bool]

        curriculum_framework : typing.Optional[str]

        state_region : typing.Optional[str]

        city : typing.Optional[str]

        teaching_language : typing.Optional[str]

        class_size : typing.Optional[int]

        eal_d_students : typing.Optional[int]

        reading_support_students : typing.Optional[int]

        extension_students : typing.Optional[int]

        student_interests : typing.Optional[typing.Sequence[str]]

        language_backgrounds : typing.Optional[typing.Sequence[str]]

        average_reading_level : typing.Optional[str]

        source_weights : typing.Optional[SourceWeights]

        additional_notes : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PresetResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/presets/",
            method="POST",
            json={
                "name": name,
                "is_default": is_default,
                "curriculum_framework": curriculum_framework,
                "subject": subject,
                "year_level": year_level,
                "country": country,
                "state_region": state_region,
                "city": city,
                "teaching_language": teaching_language,
                "class_size": class_size,
                "eal_d_students": eal_d_students,
                "reading_support_students": reading_support_students,
                "extension_students": extension_students,
                "student_interests": student_interests,
                "language_backgrounds": language_backgrounds,
                "average_reading_level": average_reading_level,
                "source_weights": convert_and_respect_annotation_metadata(
                    object_=source_weights, annotation=SourceWeights, direction="write"
                ),
                "additional_notes": additional_notes,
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
                    PresetResponse,
                    parse_obj_as(
                        type_=PresetResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def get_preset(
        self, preset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[PresetResponse]:
        """
        Get a single classroom preset by id.

        Parameters
        ----------
        preset_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PresetResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/presets/{encode_path_param(preset_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PresetResponse,
                    parse_obj_as(
                        type_=PresetResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def update_preset(
        self,
        preset_id: str,
        *,
        name: str,
        subject: str,
        year_level: str,
        country: str,
        is_default: typing.Optional[bool] = OMIT,
        curriculum_framework: typing.Optional[str] = OMIT,
        state_region: typing.Optional[str] = OMIT,
        city: typing.Optional[str] = OMIT,
        teaching_language: typing.Optional[str] = OMIT,
        class_size: typing.Optional[int] = OMIT,
        eal_d_students: typing.Optional[int] = OMIT,
        reading_support_students: typing.Optional[int] = OMIT,
        extension_students: typing.Optional[int] = OMIT,
        student_interests: typing.Optional[typing.Sequence[str]] = OMIT,
        language_backgrounds: typing.Optional[typing.Sequence[str]] = OMIT,
        average_reading_level: typing.Optional[str] = OMIT,
        source_weights: typing.Optional[SourceWeights] = OMIT,
        additional_notes: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PresetResponse]:
        """
        Full update of a classroom preset.

        Parameters
        ----------
        preset_id : str

        name : str

        subject : str

        year_level : str

        country : str

        is_default : typing.Optional[bool]

        curriculum_framework : typing.Optional[str]

        state_region : typing.Optional[str]

        city : typing.Optional[str]

        teaching_language : typing.Optional[str]

        class_size : typing.Optional[int]

        eal_d_students : typing.Optional[int]

        reading_support_students : typing.Optional[int]

        extension_students : typing.Optional[int]

        student_interests : typing.Optional[typing.Sequence[str]]

        language_backgrounds : typing.Optional[typing.Sequence[str]]

        average_reading_level : typing.Optional[str]

        source_weights : typing.Optional[SourceWeights]

        additional_notes : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PresetResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/presets/{encode_path_param(preset_id)}",
            method="PUT",
            json={
                "name": name,
                "is_default": is_default,
                "curriculum_framework": curriculum_framework,
                "subject": subject,
                "year_level": year_level,
                "country": country,
                "state_region": state_region,
                "city": city,
                "teaching_language": teaching_language,
                "class_size": class_size,
                "eal_d_students": eal_d_students,
                "reading_support_students": reading_support_students,
                "extension_students": extension_students,
                "student_interests": student_interests,
                "language_backgrounds": language_backgrounds,
                "average_reading_level": average_reading_level,
                "source_weights": convert_and_respect_annotation_metadata(
                    object_=source_weights, annotation=SourceWeights, direction="write"
                ),
                "additional_notes": additional_notes,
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
                    PresetResponse,
                    parse_obj_as(
                        type_=PresetResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def delete_preset(
        self, preset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Delete a classroom preset. Returns 409 if it is the default.

        Parameters
        ----------
        preset_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/presets/{encode_path_param(preset_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def set_default_preset(
        self, preset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[PresetDefaultResponse]:
        """
        Set a classroom preset as the default (atomic swap).

        Parameters
        ----------
        preset_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PresetDefaultResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/presets/{encode_path_param(preset_id)}/default",
            method="PATCH",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PresetDefaultResponse,
                    parse_obj_as(
                        type_=PresetDefaultResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

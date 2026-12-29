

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
from ..errors.forbidden_error import ForbiddenError
from ..errors.internal_server_error import InternalServerError
from ..errors.not_found_error import NotFoundError
from ..errors.unauthorized_error import UnauthorizedError
from ..types.get_application_lists400response import GetApplicationLists400Response
from ..types.get_application_lists401response import GetApplicationLists401Response
from ..types.get_application_lists403response import GetApplicationLists403Response
from ..types.get_application_lists404response import GetApplicationLists404Response
from ..types.get_application_lists500response import GetApplicationLists500Response
from ..types.setting_name import SettingName
from ..types.setting_response import SettingResponse
from ..types.setting_types_response import SettingTypesResponse
from ..types.setting_value import SettingValue
from ..types.settings_request import SettingsRequest
from ..types.settings_response import SettingsResponse
from ..types.settings_response_object import SettingsResponseObject
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawRuleSettingsAndDefaultsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_policy_settings(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SettingsResponse]:
        """
        Get the global policy settings and rule defaults for the organization.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SettingsResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "settings",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettingsResponse,
                    parse_obj_as(
                        type_=SettingsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists400Response,
                        parse_obj_as(
                            type_=GetApplicationLists400Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists401Response,
                        parse_obj_as(
                            type_=GetApplicationLists401Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists403Response,
                        parse_obj_as(
                            type_=GetApplicationLists403Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists404Response,
                        parse_obj_as(
                            type_=GetApplicationLists404Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists500Response,
                        parse_obj_as(
                            type_=GetApplicationLists500Response,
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

    def put_policy_settings(
        self, *, request: SettingsRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SettingResponse]:
        """
        Update the rule defaults and global policy settings.

        Parameters
        ----------
        request : SettingsRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SettingResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "settings",
            method="PUT",
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=SettingsRequest, direction="write"
            ),
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettingResponse,
                    parse_obj_as(
                        type_=SettingResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists400Response,
                        parse_obj_as(
                            type_=GetApplicationLists400Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists401Response,
                        parse_obj_as(
                            type_=GetApplicationLists401Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists403Response,
                        parse_obj_as(
                            type_=GetApplicationLists403Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists404Response,
                        parse_obj_as(
                            type_=GetApplicationLists404Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists500Response,
                        parse_obj_as(
                            type_=GetApplicationLists500Response,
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

    def get_policy_setting(
        self, setting_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SettingsResponseObject]:
        """
        Get the policy setting identified by the setting name.

        Parameters
        ----------
        setting_name : str
            The name of the global setting on the policy.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SettingsResponseObject]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"settings/{encode_path_param(setting_name)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettingsResponseObject,
                    parse_obj_as(
                        type_=SettingsResponseObject,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists400Response,
                        parse_obj_as(
                            type_=GetApplicationLists400Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists401Response,
                        parse_obj_as(
                            type_=GetApplicationLists401Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists403Response,
                        parse_obj_as(
                            type_=GetApplicationLists403Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists404Response,
                        parse_obj_as(
                            type_=GetApplicationLists404Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists500Response,
                        parse_obj_as(
                            type_=GetApplicationLists500Response,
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

    def put_policy_setting(
        self,
        setting_name_path_param: str,
        *,
        setting_name: typing.Optional[SettingName] = OMIT,
        setting_value: typing.Optional[SettingValue] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SettingsResponseObject]:
        """
        Update the policy setting.

        Parameters
        ----------
        setting_name_path_param : str
            The name of the global setting on the policy.

        setting_name : typing.Optional[SettingName]

        setting_value : typing.Optional[SettingValue]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SettingsResponseObject]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"settings/{encode_path_param(setting_name_path_param)}",
            method="PUT",
            json={
                "settingName": setting_name,
                "settingValue": convert_and_respect_annotation_metadata(
                    object_=setting_value, annotation=SettingValue, direction="write"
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
                    SettingsResponseObject,
                    parse_obj_as(
                        type_=SettingsResponseObject,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists400Response,
                        parse_obj_as(
                            type_=GetApplicationLists400Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists401Response,
                        parse_obj_as(
                            type_=GetApplicationLists401Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists403Response,
                        parse_obj_as(
                            type_=GetApplicationLists403Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists404Response,
                        parse_obj_as(
                            type_=GetApplicationLists404Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists500Response,
                        parse_obj_as(
                            type_=GetApplicationLists500Response,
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

    def get_policy_setting_types(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SettingTypesResponse]:
        """
        List the policy setting types.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SettingTypesResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "settingTypes",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettingTypesResponse,
                    parse_obj_as(
                        type_=SettingTypesResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists400Response,
                        parse_obj_as(
                            type_=GetApplicationLists400Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists401Response,
                        parse_obj_as(
                            type_=GetApplicationLists401Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists403Response,
                        parse_obj_as(
                            type_=GetApplicationLists403Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists404Response,
                        parse_obj_as(
                            type_=GetApplicationLists404Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists500Response,
                        parse_obj_as(
                            type_=GetApplicationLists500Response,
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

    def get_setting_types_by_name(
        self, setting_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SettingTypesResponse]:
        """
        Get the type of the policy setting.

        Parameters
        ----------
        setting_name : str
            The name of the global setting on the policy.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SettingTypesResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"settingTypes/{encode_path_param(setting_name)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettingTypesResponse,
                    parse_obj_as(
                        type_=SettingTypesResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists400Response,
                        parse_obj_as(
                            type_=GetApplicationLists400Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists401Response,
                        parse_obj_as(
                            type_=GetApplicationLists401Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists403Response,
                        parse_obj_as(
                            type_=GetApplicationLists403Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists404Response,
                        parse_obj_as(
                            type_=GetApplicationLists404Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists500Response,
                        parse_obj_as(
                            type_=GetApplicationLists500Response,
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


class AsyncRawRuleSettingsAndDefaultsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_policy_settings(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SettingsResponse]:
        """
        Get the global policy settings and rule defaults for the organization.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SettingsResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "settings",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettingsResponse,
                    parse_obj_as(
                        type_=SettingsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists400Response,
                        parse_obj_as(
                            type_=GetApplicationLists400Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists401Response,
                        parse_obj_as(
                            type_=GetApplicationLists401Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists403Response,
                        parse_obj_as(
                            type_=GetApplicationLists403Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists404Response,
                        parse_obj_as(
                            type_=GetApplicationLists404Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists500Response,
                        parse_obj_as(
                            type_=GetApplicationLists500Response,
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

    async def put_policy_settings(
        self, *, request: SettingsRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SettingResponse]:
        """
        Update the rule defaults and global policy settings.

        Parameters
        ----------
        request : SettingsRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SettingResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "settings",
            method="PUT",
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=SettingsRequest, direction="write"
            ),
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettingResponse,
                    parse_obj_as(
                        type_=SettingResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists400Response,
                        parse_obj_as(
                            type_=GetApplicationLists400Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists401Response,
                        parse_obj_as(
                            type_=GetApplicationLists401Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists403Response,
                        parse_obj_as(
                            type_=GetApplicationLists403Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists404Response,
                        parse_obj_as(
                            type_=GetApplicationLists404Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists500Response,
                        parse_obj_as(
                            type_=GetApplicationLists500Response,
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

    async def get_policy_setting(
        self, setting_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SettingsResponseObject]:
        """
        Get the policy setting identified by the setting name.

        Parameters
        ----------
        setting_name : str
            The name of the global setting on the policy.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SettingsResponseObject]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"settings/{encode_path_param(setting_name)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettingsResponseObject,
                    parse_obj_as(
                        type_=SettingsResponseObject,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists400Response,
                        parse_obj_as(
                            type_=GetApplicationLists400Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists401Response,
                        parse_obj_as(
                            type_=GetApplicationLists401Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists403Response,
                        parse_obj_as(
                            type_=GetApplicationLists403Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists404Response,
                        parse_obj_as(
                            type_=GetApplicationLists404Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists500Response,
                        parse_obj_as(
                            type_=GetApplicationLists500Response,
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

    async def put_policy_setting(
        self,
        setting_name_path_param: str,
        *,
        setting_name: typing.Optional[SettingName] = OMIT,
        setting_value: typing.Optional[SettingValue] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SettingsResponseObject]:
        """
        Update the policy setting.

        Parameters
        ----------
        setting_name_path_param : str
            The name of the global setting on the policy.

        setting_name : typing.Optional[SettingName]

        setting_value : typing.Optional[SettingValue]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SettingsResponseObject]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"settings/{encode_path_param(setting_name_path_param)}",
            method="PUT",
            json={
                "settingName": setting_name,
                "settingValue": convert_and_respect_annotation_metadata(
                    object_=setting_value, annotation=SettingValue, direction="write"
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
                    SettingsResponseObject,
                    parse_obj_as(
                        type_=SettingsResponseObject,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists400Response,
                        parse_obj_as(
                            type_=GetApplicationLists400Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists401Response,
                        parse_obj_as(
                            type_=GetApplicationLists401Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists403Response,
                        parse_obj_as(
                            type_=GetApplicationLists403Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists404Response,
                        parse_obj_as(
                            type_=GetApplicationLists404Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists500Response,
                        parse_obj_as(
                            type_=GetApplicationLists500Response,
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

    async def get_policy_setting_types(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SettingTypesResponse]:
        """
        List the policy setting types.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SettingTypesResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "settingTypes",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettingTypesResponse,
                    parse_obj_as(
                        type_=SettingTypesResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists400Response,
                        parse_obj_as(
                            type_=GetApplicationLists400Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists401Response,
                        parse_obj_as(
                            type_=GetApplicationLists401Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists403Response,
                        parse_obj_as(
                            type_=GetApplicationLists403Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists404Response,
                        parse_obj_as(
                            type_=GetApplicationLists404Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists500Response,
                        parse_obj_as(
                            type_=GetApplicationLists500Response,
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

    async def get_setting_types_by_name(
        self, setting_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SettingTypesResponse]:
        """
        Get the type of the policy setting.

        Parameters
        ----------
        setting_name : str
            The name of the global setting on the policy.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SettingTypesResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"settingTypes/{encode_path_param(setting_name)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettingTypesResponse,
                    parse_obj_as(
                        type_=SettingTypesResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists400Response,
                        parse_obj_as(
                            type_=GetApplicationLists400Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists401Response,
                        parse_obj_as(
                            type_=GetApplicationLists401Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists403Response,
                        parse_obj_as(
                            type_=GetApplicationLists403Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists404Response,
                        parse_obj_as(
                            type_=GetApplicationLists404Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists500Response,
                        parse_obj_as(
                            type_=GetApplicationLists500Response,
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

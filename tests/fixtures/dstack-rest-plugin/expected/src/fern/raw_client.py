

import typing
from json.decoder import JSONDecodeError

from .core.api_error import ApiError
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.http_response import AsyncHttpResponse, HttpResponse
from .core.parse_error import ParsingError
from .core.pydantic_utilities import parse_obj_as
from .core.request_options import RequestOptions
from .core.serialization import convert_and_respect_annotation_metadata
from .errors.unprocessable_entity_error import UnprocessableEntityError
from .types.http_validation_error import HttpValidationError
from .types.spec_apply_request_spec import SpecApplyRequestSpec
from .types.spec_apply_response import SpecApplyResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawFernApi:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def on_run_apply_apply_policies_on_run_apply_post(
        self,
        *,
        user: str,
        project: str,
        spec: SpecApplyRequestSpec,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SpecApplyResponse]:
        """
        Parameters
        ----------
        user : str
            The name of the user making the apply request

        project : str
            The name of the project the request is for

        spec : SpecApplyRequestSpec
            The spec to be applied

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SpecApplyResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "apply_policies/on_run_apply",
            method="POST",
            json={
                "user": user,
                "project": project,
                "spec": convert_and_respect_annotation_metadata(
                    object_=spec, annotation=SpecApplyRequestSpec, direction="write"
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
                    SpecApplyResponse,
                    parse_obj_as(
                        type_=SpecApplyResponse,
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

    def on_fleet_apply_apply_policies_on_fleet_apply_post(
        self,
        *,
        user: str,
        project: str,
        spec: SpecApplyRequestSpec,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SpecApplyResponse]:
        """
        Parameters
        ----------
        user : str
            The name of the user making the apply request

        project : str
            The name of the project the request is for

        spec : SpecApplyRequestSpec
            The spec to be applied

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SpecApplyResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "apply_policies/on_fleet_apply",
            method="POST",
            json={
                "user": user,
                "project": project,
                "spec": convert_and_respect_annotation_metadata(
                    object_=spec, annotation=SpecApplyRequestSpec, direction="write"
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
                    SpecApplyResponse,
                    parse_obj_as(
                        type_=SpecApplyResponse,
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

    def on_volume_apply_apply_policies_on_volume_apply_post(
        self,
        *,
        user: str,
        project: str,
        spec: SpecApplyRequestSpec,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SpecApplyResponse]:
        """
        Parameters
        ----------
        user : str
            The name of the user making the apply request

        project : str
            The name of the project the request is for

        spec : SpecApplyRequestSpec
            The spec to be applied

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SpecApplyResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "apply_policies/on_volume_apply",
            method="POST",
            json={
                "user": user,
                "project": project,
                "spec": convert_and_respect_annotation_metadata(
                    object_=spec, annotation=SpecApplyRequestSpec, direction="write"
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
                    SpecApplyResponse,
                    parse_obj_as(
                        type_=SpecApplyResponse,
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

    def on_gateway_apply_apply_policies_on_gateway_apply_post(
        self,
        *,
        user: str,
        project: str,
        spec: SpecApplyRequestSpec,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SpecApplyResponse]:
        """
        Parameters
        ----------
        user : str
            The name of the user making the apply request

        project : str
            The name of the project the request is for

        spec : SpecApplyRequestSpec
            The spec to be applied

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SpecApplyResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "apply_policies/on_gateway_apply",
            method="POST",
            json={
                "user": user,
                "project": project,
                "spec": convert_and_respect_annotation_metadata(
                    object_=spec, annotation=SpecApplyRequestSpec, direction="write"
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
                    SpecApplyResponse,
                    parse_obj_as(
                        type_=SpecApplyResponse,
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


class AsyncRawFernApi:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def on_run_apply_apply_policies_on_run_apply_post(
        self,
        *,
        user: str,
        project: str,
        spec: SpecApplyRequestSpec,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SpecApplyResponse]:
        """
        Parameters
        ----------
        user : str
            The name of the user making the apply request

        project : str
            The name of the project the request is for

        spec : SpecApplyRequestSpec
            The spec to be applied

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SpecApplyResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "apply_policies/on_run_apply",
            method="POST",
            json={
                "user": user,
                "project": project,
                "spec": convert_and_respect_annotation_metadata(
                    object_=spec, annotation=SpecApplyRequestSpec, direction="write"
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
                    SpecApplyResponse,
                    parse_obj_as(
                        type_=SpecApplyResponse,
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

    async def on_fleet_apply_apply_policies_on_fleet_apply_post(
        self,
        *,
        user: str,
        project: str,
        spec: SpecApplyRequestSpec,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SpecApplyResponse]:
        """
        Parameters
        ----------
        user : str
            The name of the user making the apply request

        project : str
            The name of the project the request is for

        spec : SpecApplyRequestSpec
            The spec to be applied

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SpecApplyResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "apply_policies/on_fleet_apply",
            method="POST",
            json={
                "user": user,
                "project": project,
                "spec": convert_and_respect_annotation_metadata(
                    object_=spec, annotation=SpecApplyRequestSpec, direction="write"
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
                    SpecApplyResponse,
                    parse_obj_as(
                        type_=SpecApplyResponse,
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

    async def on_volume_apply_apply_policies_on_volume_apply_post(
        self,
        *,
        user: str,
        project: str,
        spec: SpecApplyRequestSpec,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SpecApplyResponse]:
        """
        Parameters
        ----------
        user : str
            The name of the user making the apply request

        project : str
            The name of the project the request is for

        spec : SpecApplyRequestSpec
            The spec to be applied

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SpecApplyResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "apply_policies/on_volume_apply",
            method="POST",
            json={
                "user": user,
                "project": project,
                "spec": convert_and_respect_annotation_metadata(
                    object_=spec, annotation=SpecApplyRequestSpec, direction="write"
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
                    SpecApplyResponse,
                    parse_obj_as(
                        type_=SpecApplyResponse,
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

    async def on_gateway_apply_apply_policies_on_gateway_apply_post(
        self,
        *,
        user: str,
        project: str,
        spec: SpecApplyRequestSpec,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SpecApplyResponse]:
        """
        Parameters
        ----------
        user : str
            The name of the user making the apply request

        project : str
            The name of the project the request is for

        spec : SpecApplyRequestSpec
            The spec to be applied

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SpecApplyResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "apply_policies/on_gateway_apply",
            method="POST",
            json={
                "user": user,
                "project": project,
                "spec": convert_and_respect_annotation_metadata(
                    object_=spec, annotation=SpecApplyRequestSpec, direction="write"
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
                    SpecApplyResponse,
                    parse_obj_as(
                        type_=SpecApplyResponse,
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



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
from ..errors.not_found_error import NotFoundError
from ..types.exports_list_request_filters import ExportsListRequestFilters
from .types.exports_create_request_filters import ExportsCreateRequestFilters
from .types.exports_create_response import ExportsCreateResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawExportsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def create(
        self,
        *,
        schema: typing.Dict[str, typing.Any],
        filters: typing.Optional[ExportsCreateRequestFilters] = OMIT,
        org_id: typing.Optional[str] = OMIT,
        project_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ExportsCreateResponse]:
        """
        Create a structured export of memories based on a provided schema.

        Parameters
        ----------
        schema : typing.Dict[str, typing.Any]
            Schema definition for the export

        filters : typing.Optional[ExportsCreateRequestFilters]
            Filters to apply while exporting memories. Available fields are: user_id, agent_id, app_id, run_id.

        org_id : typing.Optional[str]
            Filter exports by organization ID

        project_id : typing.Optional[str]
            Filter exports by project ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ExportsCreateResponse]
            Export created successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/exports/",
            method="POST",
            json={
                "schema": schema,
                "filters": convert_and_respect_annotation_metadata(
                    object_=filters, annotation=ExportsCreateRequestFilters, direction="write"
                ),
                "org_id": org_id,
                "project_id": project_id,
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
                    ExportsCreateResponse,
                    parse_obj_as(
                        type_=ExportsCreateResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    def list(
        self,
        *,
        filters: typing.Optional[ExportsListRequestFilters] = None,
        org_id: typing.Optional[str] = None,
        project_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.Dict[str, typing.Any]]:
        """
        Get the latest memory export.

        Parameters
        ----------
        filters : typing.Optional[ExportsListRequestFilters]
            Filters to apply while exporting memories. Available fields are: user_id, agent_id, app_id, run_id, created_at, updated_at.

        org_id : typing.Optional[str]
            Filter exports by organization ID

        project_id : typing.Optional[str]
            Filter exports by project ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Dict[str, typing.Any]]
            Successful export
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/exports/get",
            method="POST",
            params={
                "filters": convert_and_respect_annotation_metadata(
                    object_=filters, annotation=ExportsListRequestFilters, direction="write"
                ),
                "org_id": org_id,
                "project_id": project_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Dict[str, typing.Any],
                    parse_obj_as(
                        type_=typing.Dict[str, typing.Any],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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


class AsyncRawExportsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def create(
        self,
        *,
        schema: typing.Dict[str, typing.Any],
        filters: typing.Optional[ExportsCreateRequestFilters] = OMIT,
        org_id: typing.Optional[str] = OMIT,
        project_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ExportsCreateResponse]:
        """
        Create a structured export of memories based on a provided schema.

        Parameters
        ----------
        schema : typing.Dict[str, typing.Any]
            Schema definition for the export

        filters : typing.Optional[ExportsCreateRequestFilters]
            Filters to apply while exporting memories. Available fields are: user_id, agent_id, app_id, run_id.

        org_id : typing.Optional[str]
            Filter exports by organization ID

        project_id : typing.Optional[str]
            Filter exports by project ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ExportsCreateResponse]
            Export created successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/exports/",
            method="POST",
            json={
                "schema": schema,
                "filters": convert_and_respect_annotation_metadata(
                    object_=filters, annotation=ExportsCreateRequestFilters, direction="write"
                ),
                "org_id": org_id,
                "project_id": project_id,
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
                    ExportsCreateResponse,
                    parse_obj_as(
                        type_=ExportsCreateResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    async def list(
        self,
        *,
        filters: typing.Optional[ExportsListRequestFilters] = None,
        org_id: typing.Optional[str] = None,
        project_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.Dict[str, typing.Any]]:
        """
        Get the latest memory export.

        Parameters
        ----------
        filters : typing.Optional[ExportsListRequestFilters]
            Filters to apply while exporting memories. Available fields are: user_id, agent_id, app_id, run_id, created_at, updated_at.

        org_id : typing.Optional[str]
            Filter exports by organization ID

        project_id : typing.Optional[str]
            Filter exports by project ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Dict[str, typing.Any]]
            Successful export
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/exports/get",
            method="POST",
            params={
                "filters": convert_and_respect_annotation_metadata(
                    object_=filters, annotation=ExportsListRequestFilters, direction="write"
                ),
                "org_id": org_id,
                "project_id": project_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Dict[str, typing.Any],
                    parse_obj_as(
                        type_=typing.Dict[str, typing.Any],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

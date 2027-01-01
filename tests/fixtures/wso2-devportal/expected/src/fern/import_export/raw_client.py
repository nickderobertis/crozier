

import contextlib
import typing
from json.decoder import JSONDecodeError

from .. import core
from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.bad_request_error import BadRequestError
from ..errors.not_acceptable_error import NotAcceptableError
from ..errors.not_found_error import NotFoundError
from ..types.application_info import ApplicationInfo
from ..types.error import Error
from .types.get_applications_export_request_format import GetApplicationsExportRequestFormat
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawImportExportClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    @contextlib.contextmanager
    def export_an_application(
        self,
        *,
        organization_id: str,
        app_name: str,
        app_owner: str,
        with_keys: typing.Optional[bool] = None,
        format: typing.Optional[GetApplicationsExportRequestFormat] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[HttpResponse[typing.Iterator[bytes]]]:
        """
        This operation can be used to export the details of a particular application as a zip file.

        Parameters
        ----------
        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        app_name : str
            Application Name

        app_owner : str
            Owner of the Application

        with_keys : typing.Optional[bool]
            Export application keys

        format : typing.Optional[GetApplicationsExportRequestFormat]
            Format of output documents. Can be YAML or JSON.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[HttpResponse[typing.Iterator[bytes]]]
            OK.
            Export Successful.
        """
        with self._client_wrapper.httpx_client.stream(
            "applications/export",
            method="GET",
            params={
                "organizationId": organization_id,
                "appName": app_name,
                "appOwner": app_owner,
                "withKeys": with_keys,
                "format": format,
            },
            request_options=request_options,
        ) as _response:

            def _stream() -> HttpResponse[typing.Iterator[bytes]]:
                try:
                    if 200 <= _response.status_code < 300:
                        _chunk_size = request_options.get("chunk_size", None) if request_options is not None else None
                        return HttpResponse(
                            response=_response, data=(_chunk for _chunk in _response.iter_bytes(chunk_size=_chunk_size))
                        )
                    _response.read()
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
                    if _response.status_code == 406:
                        raise NotAcceptableError(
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
                    raise ApiError(
                        status_code=_response.status_code, headers=dict(_response.headers), body=_response.text
                    )
                except ValidationError as e:
                    raise ParsingError(
                        status_code=_response.status_code,
                        headers=dict(_response.headers),
                        body=_response.json(),
                        cause=e,
                    )
                raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

            yield _stream()

    def import_an_application(
        self,
        *,
        organization_id: str,
        file: core.File,
        preserve_owner: typing.Optional[bool] = None,
        skip_subscriptions: typing.Optional[bool] = None,
        app_owner: typing.Optional[str] = None,
        skip_application_keys: typing.Optional[bool] = None,
        update: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApplicationInfo]:
        """
        This operation can be used to import an application.

        Parameters
        ----------
        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        file : core.File
            See core.File for more documentation

        preserve_owner : typing.Optional[bool]
            Preserve Original Creator of the Application

        skip_subscriptions : typing.Optional[bool]
            Skip importing Subscriptions of the Application

        app_owner : typing.Optional[str]
            Expected Owner of the Application in the Import Environment

        skip_application_keys : typing.Optional[bool]
            Skip importing Keys of the Application

        update : typing.Optional[bool]
            Update if application exists

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApplicationInfo]
            OK.
            Successful response with the updated object information as entity in the body.
        """
        _response = self._client_wrapper.httpx_client.request(
            "applications/import",
            method="POST",
            params={
                "organizationId": organization_id,
                "preserveOwner": preserve_owner,
                "skipSubscriptions": skip_subscriptions,
                "appOwner": app_owner,
                "skipApplicationKeys": skip_application_keys,
                "update": update,
            },
            data={},
            files={
                "file": file,
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApplicationInfo,
                    parse_obj_as(
                        type_=ApplicationInfo,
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
            if _response.status_code == 406:
                raise NotAcceptableError(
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


class AsyncRawImportExportClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    @contextlib.asynccontextmanager
    async def export_an_application(
        self,
        *,
        organization_id: str,
        app_name: str,
        app_owner: str,
        with_keys: typing.Optional[bool] = None,
        format: typing.Optional[GetApplicationsExportRequestFormat] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[bytes]]]:
        """
        This operation can be used to export the details of a particular application as a zip file.

        Parameters
        ----------
        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        app_name : str
            Application Name

        app_owner : str
            Owner of the Application

        with_keys : typing.Optional[bool]
            Export application keys

        format : typing.Optional[GetApplicationsExportRequestFormat]
            Format of output documents. Can be YAML or JSON.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[bytes]]]
            OK.
            Export Successful.
        """
        async with self._client_wrapper.httpx_client.stream(
            "applications/export",
            method="GET",
            params={
                "organizationId": organization_id,
                "appName": app_name,
                "appOwner": app_owner,
                "withKeys": with_keys,
                "format": format,
            },
            request_options=request_options,
        ) as _response:

            async def _stream() -> AsyncHttpResponse[typing.AsyncIterator[bytes]]:
                try:
                    if 200 <= _response.status_code < 300:
                        _chunk_size = request_options.get("chunk_size", None) if request_options is not None else None
                        return AsyncHttpResponse(
                            response=_response,
                            data=(_chunk async for _chunk in _response.aiter_bytes(chunk_size=_chunk_size)),
                        )
                    await _response.aread()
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
                    if _response.status_code == 406:
                        raise NotAcceptableError(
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
                    raise ApiError(
                        status_code=_response.status_code, headers=dict(_response.headers), body=_response.text
                    )
                except ValidationError as e:
                    raise ParsingError(
                        status_code=_response.status_code,
                        headers=dict(_response.headers),
                        body=_response.json(),
                        cause=e,
                    )
                raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

            yield await _stream()

    async def import_an_application(
        self,
        *,
        organization_id: str,
        file: core.File,
        preserve_owner: typing.Optional[bool] = None,
        skip_subscriptions: typing.Optional[bool] = None,
        app_owner: typing.Optional[str] = None,
        skip_application_keys: typing.Optional[bool] = None,
        update: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApplicationInfo]:
        """
        This operation can be used to import an application.

        Parameters
        ----------
        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        file : core.File
            See core.File for more documentation

        preserve_owner : typing.Optional[bool]
            Preserve Original Creator of the Application

        skip_subscriptions : typing.Optional[bool]
            Skip importing Subscriptions of the Application

        app_owner : typing.Optional[str]
            Expected Owner of the Application in the Import Environment

        skip_application_keys : typing.Optional[bool]
            Skip importing Keys of the Application

        update : typing.Optional[bool]
            Update if application exists

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApplicationInfo]
            OK.
            Successful response with the updated object information as entity in the body.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "applications/import",
            method="POST",
            params={
                "organizationId": organization_id,
                "preserveOwner": preserve_owner,
                "skipSubscriptions": skip_subscriptions,
                "appOwner": app_owner,
                "skipApplicationKeys": skip_application_keys,
                "update": update,
            },
            data={},
            files={
                "file": file,
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApplicationInfo,
                    parse_obj_as(
                        type_=ApplicationInfo,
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
            if _response.status_code == 406:
                raise NotAcceptableError(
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

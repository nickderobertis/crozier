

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
from ..errors.internal_server_error import InternalServerError
from ..errors.not_found_error import NotFoundError
from ..types.fast_application_delete_response import FastApplicationDeleteResponse
from ..types.fast_application_list import FastApplicationList
from ..types.fast_application_rendered_response import FastApplicationRenderedResponse
from ..types.fast_application_request import FastApplicationRequest
from ..types.fast_application_response import FastApplicationResponse
from ..types.fast_as3app import FastAs3App
from ..types.fast_response400 import FastResponse400
from ..types.fast_response404 import FastResponse404
from ..types.fast_response500 import FastResponse500
from ..types.parameters_definition import ParametersDefinition
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawApplicationManagementClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_fast_applications(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[FastApplicationList]:
        """
        Responds with a list of Applications that are currently deployed in the system.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[FastApplicationList]
            List of FAST Applications.
        """
        _response = self._client_wrapper.httpx_client.request(
            "applications",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FastApplicationList,
                    parse_obj_as(
                        type_=FastApplicationList,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        FastResponse500,
                        parse_obj_as(
                            type_=FastResponse500,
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

    def post_fast_applications(
        self, *, request: FastApplicationRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[FastApplicationResponse]:
        """
        This is the main method to deploy a templated Application. The parameters posted will be used to render a Template, and that Template will get posted to AS3. The call to AS3 may be async, so this endpoint must also be async. A Task will be returned upon successful parameter submission that can track the progress of the deployment.

        Parameters
        ----------
        request : FastApplicationRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[FastApplicationResponse]
            Template Job Submitted Successfully, check the provided Task ID to get the status of the deployment.
        """
        _response = self._client_wrapper.httpx_client.request(
            "applications",
            method="POST",
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=FastApplicationRequest, direction="write"
            ),
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FastApplicationResponse,
                    parse_obj_as(
                        type_=FastApplicationResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        FastResponse400,
                        parse_obj_as(
                            type_=FastResponse400,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        FastResponse500,
                        parse_obj_as(
                            type_=FastResponse500,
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

    def put_fast_applications(
        self, *, request: FastApplicationRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[FastApplicationResponse]:
        """
        This is method to deploy a templated Application. This will be used to render a Template, and that Template will get posted to AS3. The call to AS3 may be async, so this endpoint must also be async. A Task will be returned upon successful parameter submission that can track the progress of the deployment.

        Parameters
        ----------
        request : FastApplicationRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[FastApplicationResponse]
            Template Job Submitted Successfully, check the provided Task ID to get the status of the deployment.
        """
        _response = self._client_wrapper.httpx_client.request(
            "applications",
            method="PUT",
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=FastApplicationRequest, direction="write"
            ),
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FastApplicationResponse,
                    parse_obj_as(
                        type_=FastApplicationResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        FastResponse400,
                        parse_obj_as(
                            type_=FastResponse400,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        FastResponse500,
                        parse_obj_as(
                            type_=FastResponse500,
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

    def delete_fast_applications(
        self, *, request: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[FastApplicationDeleteResponse]:
        """
        Delete multiple FAST managed Applications (all if no body is provided).

        Parameters
        ----------
        request : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[FastApplicationDeleteResponse]
            Delete job submitted successfully.
        """
        _response = self._client_wrapper.httpx_client.request(
            "applications",
            method="DELETE",
            json=request,
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FastApplicationDeleteResponse,
                    parse_obj_as(
                        type_=FastApplicationDeleteResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        FastResponse404,
                        parse_obj_as(
                            type_=FastResponse404,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        FastResponse500,
                        parse_obj_as(
                            type_=FastResponse500,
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

    def get_fast_application(
        self, tenant_name: str, app_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[FastAs3App]:
        """
        Fetches the AS3 Application class for the given FAST Application.

        Parameters
        ----------
        tenant_name : str
            The tenant the app belongs to.

        app_name : str
            The name of the app to retrieve.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[FastAs3App]
            The specified Application.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"applications/{encode_path_param(tenant_name)}/{encode_path_param(app_name)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FastAs3App,
                    parse_obj_as(
                        type_=FastAs3App,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        FastResponse404,
                        parse_obj_as(
                            type_=FastResponse404,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        FastResponse500,
                        parse_obj_as(
                            type_=FastResponse500,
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

    def delete_fast_application(
        self, tenant_name: str, app_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[FastApplicationDeleteResponse]:
        """
        Delete an individual Application.

        Parameters
        ----------
        tenant_name : str
            The tenant the app belongs to.

        app_name : str
            The name of the app to retrieve.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[FastApplicationDeleteResponse]
            The Application was deleted successfully.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"applications/{encode_path_param(tenant_name)}/{encode_path_param(app_name)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FastApplicationDeleteResponse,
                    parse_obj_as(
                        type_=FastApplicationDeleteResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        FastResponse404,
                        parse_obj_as(
                            type_=FastResponse404,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        FastResponse500,
                        parse_obj_as(
                            type_=FastResponse500,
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

    def update_fast_application(
        self,
        tenant_name: str,
        app_name: str,
        *,
        parameters: ParametersDefinition,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[FastApplicationResponse]:
        """
        Update an existing, deployed FAST Application with the supplied parameters. Existing parameter values from the deployed Application will be used as defaults for any missing parameter values.

        Parameters
        ----------
        tenant_name : str
            The tenant the app belongs to.

        app_name : str
            The name of the app to retrieve.

        parameters : ParametersDefinition

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[FastApplicationResponse]
            Template Job Submitted Successfully, check the provided Task ID to get the status of the deployment.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"applications/{encode_path_param(tenant_name)}/{encode_path_param(app_name)}",
            method="PATCH",
            json={
                "parameters": parameters,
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
                    FastApplicationResponse,
                    parse_obj_as(
                        type_=FastApplicationResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        FastResponse400,
                        parse_obj_as(
                            type_=FastResponse400,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        FastResponse500,
                        parse_obj_as(
                            type_=FastResponse500,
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

    def post_fast_render(
        self, *, request: FastApplicationRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[FastApplicationRenderedResponse]:
        """
        Render Application Templates without posting them to AS3 NOTE - The rendered Template results are not stitched with other AS3 Applications on the box. In other words, posting these results to AS3 directly can result in data loss.

        Parameters
        ----------
        request : FastApplicationRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[FastApplicationRenderedResponse]
            The rendered Templates as an array of JSON objects
        """
        _response = self._client_wrapper.httpx_client.request(
            "render",
            method="POST",
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=FastApplicationRequest, direction="write"
            ),
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FastApplicationRenderedResponse,
                    parse_obj_as(
                        type_=FastApplicationRenderedResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        FastResponse400,
                        parse_obj_as(
                            type_=FastResponse400,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        FastResponse404,
                        parse_obj_as(
                            type_=FastResponse404,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        FastResponse500,
                        parse_obj_as(
                            type_=FastResponse500,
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


class AsyncRawApplicationManagementClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_fast_applications(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[FastApplicationList]:
        """
        Responds with a list of Applications that are currently deployed in the system.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[FastApplicationList]
            List of FAST Applications.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "applications",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FastApplicationList,
                    parse_obj_as(
                        type_=FastApplicationList,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        FastResponse500,
                        parse_obj_as(
                            type_=FastResponse500,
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

    async def post_fast_applications(
        self, *, request: FastApplicationRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[FastApplicationResponse]:
        """
        This is the main method to deploy a templated Application. The parameters posted will be used to render a Template, and that Template will get posted to AS3. The call to AS3 may be async, so this endpoint must also be async. A Task will be returned upon successful parameter submission that can track the progress of the deployment.

        Parameters
        ----------
        request : FastApplicationRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[FastApplicationResponse]
            Template Job Submitted Successfully, check the provided Task ID to get the status of the deployment.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "applications",
            method="POST",
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=FastApplicationRequest, direction="write"
            ),
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FastApplicationResponse,
                    parse_obj_as(
                        type_=FastApplicationResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        FastResponse400,
                        parse_obj_as(
                            type_=FastResponse400,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        FastResponse500,
                        parse_obj_as(
                            type_=FastResponse500,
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

    async def put_fast_applications(
        self, *, request: FastApplicationRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[FastApplicationResponse]:
        """
        This is method to deploy a templated Application. This will be used to render a Template, and that Template will get posted to AS3. The call to AS3 may be async, so this endpoint must also be async. A Task will be returned upon successful parameter submission that can track the progress of the deployment.

        Parameters
        ----------
        request : FastApplicationRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[FastApplicationResponse]
            Template Job Submitted Successfully, check the provided Task ID to get the status of the deployment.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "applications",
            method="PUT",
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=FastApplicationRequest, direction="write"
            ),
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FastApplicationResponse,
                    parse_obj_as(
                        type_=FastApplicationResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        FastResponse400,
                        parse_obj_as(
                            type_=FastResponse400,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        FastResponse500,
                        parse_obj_as(
                            type_=FastResponse500,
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

    async def delete_fast_applications(
        self, *, request: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[FastApplicationDeleteResponse]:
        """
        Delete multiple FAST managed Applications (all if no body is provided).

        Parameters
        ----------
        request : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[FastApplicationDeleteResponse]
            Delete job submitted successfully.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "applications",
            method="DELETE",
            json=request,
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FastApplicationDeleteResponse,
                    parse_obj_as(
                        type_=FastApplicationDeleteResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        FastResponse404,
                        parse_obj_as(
                            type_=FastResponse404,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        FastResponse500,
                        parse_obj_as(
                            type_=FastResponse500,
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

    async def get_fast_application(
        self, tenant_name: str, app_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[FastAs3App]:
        """
        Fetches the AS3 Application class for the given FAST Application.

        Parameters
        ----------
        tenant_name : str
            The tenant the app belongs to.

        app_name : str
            The name of the app to retrieve.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[FastAs3App]
            The specified Application.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"applications/{encode_path_param(tenant_name)}/{encode_path_param(app_name)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FastAs3App,
                    parse_obj_as(
                        type_=FastAs3App,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        FastResponse404,
                        parse_obj_as(
                            type_=FastResponse404,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        FastResponse500,
                        parse_obj_as(
                            type_=FastResponse500,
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

    async def delete_fast_application(
        self, tenant_name: str, app_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[FastApplicationDeleteResponse]:
        """
        Delete an individual Application.

        Parameters
        ----------
        tenant_name : str
            The tenant the app belongs to.

        app_name : str
            The name of the app to retrieve.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[FastApplicationDeleteResponse]
            The Application was deleted successfully.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"applications/{encode_path_param(tenant_name)}/{encode_path_param(app_name)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FastApplicationDeleteResponse,
                    parse_obj_as(
                        type_=FastApplicationDeleteResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        FastResponse404,
                        parse_obj_as(
                            type_=FastResponse404,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        FastResponse500,
                        parse_obj_as(
                            type_=FastResponse500,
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

    async def update_fast_application(
        self,
        tenant_name: str,
        app_name: str,
        *,
        parameters: ParametersDefinition,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[FastApplicationResponse]:
        """
        Update an existing, deployed FAST Application with the supplied parameters. Existing parameter values from the deployed Application will be used as defaults for any missing parameter values.

        Parameters
        ----------
        tenant_name : str
            The tenant the app belongs to.

        app_name : str
            The name of the app to retrieve.

        parameters : ParametersDefinition

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[FastApplicationResponse]
            Template Job Submitted Successfully, check the provided Task ID to get the status of the deployment.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"applications/{encode_path_param(tenant_name)}/{encode_path_param(app_name)}",
            method="PATCH",
            json={
                "parameters": parameters,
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
                    FastApplicationResponse,
                    parse_obj_as(
                        type_=FastApplicationResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        FastResponse400,
                        parse_obj_as(
                            type_=FastResponse400,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        FastResponse500,
                        parse_obj_as(
                            type_=FastResponse500,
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

    async def post_fast_render(
        self, *, request: FastApplicationRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[FastApplicationRenderedResponse]:
        """
        Render Application Templates without posting them to AS3 NOTE - The rendered Template results are not stitched with other AS3 Applications on the box. In other words, posting these results to AS3 directly can result in data loss.

        Parameters
        ----------
        request : FastApplicationRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[FastApplicationRenderedResponse]
            The rendered Templates as an array of JSON objects
        """
        _response = await self._client_wrapper.httpx_client.request(
            "render",
            method="POST",
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=FastApplicationRequest, direction="write"
            ),
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FastApplicationRenderedResponse,
                    parse_obj_as(
                        type_=FastApplicationRenderedResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        FastResponse400,
                        parse_obj_as(
                            type_=FastResponse400,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        FastResponse404,
                        parse_obj_as(
                            type_=FastResponse404,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        FastResponse500,
                        parse_obj_as(
                            type_=FastResponse500,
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

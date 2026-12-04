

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
from ..types.fast_response200 import FastResponse200
from ..types.fast_response400 import FastResponse400
from ..types.fast_response404 import FastResponse404
from ..types.fast_response500 import FastResponse500
from ..types.template import Template
from ..types.template_name_list import TemplateNameList
from ..types.template_set import TemplateSet
from ..types.template_set_list import TemplateSetList
from .types.post_fast_template_sets_request import PostFastTemplateSetsRequest
from .types.put_fast_template_sets_request import PutFastTemplateSetsRequest
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawTemplateManagementClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_fast_templates(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[TemplateNameList]:
        """
        List all installed Templates.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[TemplateNameList]
            An array of Template names.
        """
        _response = self._client_wrapper.httpx_client.request(
            "templates",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TemplateNameList,
                    parse_obj_as(
                        type_=TemplateNameList,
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

    def get_fast_template_by_set_and_template_name(
        self, set_name: str, template_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Template]:
        """
        Get the Template by Template name and Template Set name.

        Parameters
        ----------
        set_name : str
            The name of Template Set the Template belongs to.

        template_name : str
            The name of the Template to retrieve.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Template]
            A Template object.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"templates/{encode_path_param(set_name)}/{encode_path_param(template_name)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Template,
                    parse_obj_as(
                        type_=Template,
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

    def get_fast_template_sets(
        self, *, show_disabled: typing.Optional[bool] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[TemplateSetList]:
        """
        List all installed Template Sets.

        Parameters
        ----------
        show_disabled : typing.Optional[bool]
            Whether to show only disabled Template Sets.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[TemplateSetList]
            A list of installed Template Sets
        """
        _response = self._client_wrapper.httpx_client.request(
            "templatesets",
            method="GET",
            params={
                "showDisabled": show_disabled,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TemplateSetList,
                    parse_obj_as(
                        type_=TemplateSetList,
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

    def post_fast_template_sets(
        self, *, request: PostFastTemplateSetsRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[FastResponse200]:
        """
        Installs a new template set from a variety of sources

        Parameters
        ----------
        request : PostFastTemplateSetsRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[FastResponse200]
            The Template Set installed successfully.
        """
        _response = self._client_wrapper.httpx_client.request(
            "templatesets",
            method="POST",
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=PostFastTemplateSetsRequest, direction="write"
            ),
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FastResponse200,
                    parse_obj_as(
                        type_=FastResponse200,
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

    def put_fast_template_sets(
        self, *, request: PutFastTemplateSetsRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[FastResponse200]:
        """
        Installs a new template set or updates existent templateset from a variety of sources

        Parameters
        ----------
        request : PutFastTemplateSetsRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[FastResponse200]
            The Template Set installed successfully.
        """
        _response = self._client_wrapper.httpx_client.request(
            "templatesets",
            method="PUT",
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=PutFastTemplateSetsRequest, direction="write"
            ),
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FastResponse200,
                    parse_obj_as(
                        type_=FastResponse200,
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

    def delete_fast_template_sets(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[FastResponse200]:
        """
        Delete all installed Template Sets.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[FastResponse200]
            All Template Sets were deleted successfully.
        """
        _response = self._client_wrapper.httpx_client.request(
            "templatesets",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FastResponse200,
                    parse_obj_as(
                        type_=FastResponse200,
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

    def get_fast_template_sets_by_name(
        self, set_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[TemplateSet]:
        """
        Get information of Template Set with {setName}.

        Parameters
        ----------
        set_name : str
            The name of the Template Set.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[TemplateSet]
            A Template Set object.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"templatesets/{encode_path_param(set_name)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TemplateSet,
                    parse_obj_as(
                        type_=TemplateSet,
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

    def delete_fast_template_set_by_name(
        self, set_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[FastResponse200]:
        """
        Deletes an installed Template Set specified by its name.

        Parameters
        ----------
        set_name : str
            The name of the Template Set.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[FastResponse200]
            The specified Template Set was deleted successfully.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"templatesets/{encode_path_param(set_name)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FastResponse200,
                    parse_obj_as(
                        type_=FastResponse200,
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


class AsyncRawTemplateManagementClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_fast_templates(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[TemplateNameList]:
        """
        List all installed Templates.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[TemplateNameList]
            An array of Template names.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "templates",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TemplateNameList,
                    parse_obj_as(
                        type_=TemplateNameList,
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

    async def get_fast_template_by_set_and_template_name(
        self, set_name: str, template_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Template]:
        """
        Get the Template by Template name and Template Set name.

        Parameters
        ----------
        set_name : str
            The name of Template Set the Template belongs to.

        template_name : str
            The name of the Template to retrieve.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Template]
            A Template object.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"templates/{encode_path_param(set_name)}/{encode_path_param(template_name)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Template,
                    parse_obj_as(
                        type_=Template,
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

    async def get_fast_template_sets(
        self, *, show_disabled: typing.Optional[bool] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[TemplateSetList]:
        """
        List all installed Template Sets.

        Parameters
        ----------
        show_disabled : typing.Optional[bool]
            Whether to show only disabled Template Sets.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[TemplateSetList]
            A list of installed Template Sets
        """
        _response = await self._client_wrapper.httpx_client.request(
            "templatesets",
            method="GET",
            params={
                "showDisabled": show_disabled,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TemplateSetList,
                    parse_obj_as(
                        type_=TemplateSetList,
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

    async def post_fast_template_sets(
        self, *, request: PostFastTemplateSetsRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[FastResponse200]:
        """
        Installs a new template set from a variety of sources

        Parameters
        ----------
        request : PostFastTemplateSetsRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[FastResponse200]
            The Template Set installed successfully.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "templatesets",
            method="POST",
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=PostFastTemplateSetsRequest, direction="write"
            ),
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FastResponse200,
                    parse_obj_as(
                        type_=FastResponse200,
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

    async def put_fast_template_sets(
        self, *, request: PutFastTemplateSetsRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[FastResponse200]:
        """
        Installs a new template set or updates existent templateset from a variety of sources

        Parameters
        ----------
        request : PutFastTemplateSetsRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[FastResponse200]
            The Template Set installed successfully.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "templatesets",
            method="PUT",
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=PutFastTemplateSetsRequest, direction="write"
            ),
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FastResponse200,
                    parse_obj_as(
                        type_=FastResponse200,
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

    async def delete_fast_template_sets(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[FastResponse200]:
        """
        Delete all installed Template Sets.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[FastResponse200]
            All Template Sets were deleted successfully.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "templatesets",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FastResponse200,
                    parse_obj_as(
                        type_=FastResponse200,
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

    async def get_fast_template_sets_by_name(
        self, set_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[TemplateSet]:
        """
        Get information of Template Set with {setName}.

        Parameters
        ----------
        set_name : str
            The name of the Template Set.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[TemplateSet]
            A Template Set object.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"templatesets/{encode_path_param(set_name)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TemplateSet,
                    parse_obj_as(
                        type_=TemplateSet,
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

    async def delete_fast_template_set_by_name(
        self, set_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[FastResponse200]:
        """
        Deletes an installed Template Set specified by its name.

        Parameters
        ----------
        set_name : str
            The name of the Template Set.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[FastResponse200]
            The specified Template Set was deleted successfully.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"templatesets/{encode_path_param(set_name)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FastResponse200,
                    parse_obj_as(
                        type_=FastResponse200,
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

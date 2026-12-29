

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
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.page_annotated_union_registered_project_function_job_registered_python_code_function_job_registered_solver_function_job_field_info_annotation_none_type_required_true_discriminator_function_class import (
    PageAnnotatedUnionRegisteredProjectFunctionJobRegisteredPythonCodeFunctionJobRegisteredSolverFunctionJobFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClass,
)
from ..types.page_annotated_union_registered_project_function_registered_python_code_function_registered_solver_function_field_info_annotation_none_type_required_true_discriminator_function_class import (
    PageAnnotatedUnionRegisteredProjectFunctionRegisteredPythonCodeFunctionRegisteredSolverFunctionFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClass,
)
from ..types.registered_function_job_collection import RegisteredFunctionJobCollection
from .types.get_function_inputschema_v0functions_function_id_input_schema_get_response import (
    GetFunctionInputschemaV0FunctionsFunctionIdInputSchemaGetResponse,
)
from .types.get_function_outputschema_v0functions_function_id_output_schema_get_response import (
    GetFunctionOutputschemaV0FunctionsFunctionIdOutputSchemaGetResponse,
)
from .types.get_function_v0functions_function_id_get_response import GetFunctionV0FunctionsFunctionIdGetResponse
from .types.map_function_v0functions_function_id_map_post_request_x_simcore_parent_node_id import (
    MapFunctionV0FunctionsFunctionIdMapPostRequestXSimcoreParentNodeId,
)
from .types.map_function_v0functions_function_id_map_post_request_x_simcore_parent_project_uuid import (
    MapFunctionV0FunctionsFunctionIdMapPostRequestXSimcoreParentProjectUuid,
)
from .types.register_function_v0functions_post_request import RegisterFunctionV0FunctionsPostRequest
from .types.register_function_v0functions_post_response import RegisterFunctionV0FunctionsPostResponse
from .types.run_function_v0functions_function_id_run_post_request_x_simcore_parent_node_id import (
    RunFunctionV0FunctionsFunctionIdRunPostRequestXSimcoreParentNodeId,
)
from .types.run_function_v0functions_function_id_run_post_request_x_simcore_parent_project_uuid import (
    RunFunctionV0FunctionsFunctionIdRunPostRequestXSimcoreParentProjectUuid,
)
from .types.run_function_v0functions_function_id_run_post_response import (
    RunFunctionV0FunctionsFunctionIdRunPostResponse,
)
from .types.update_function_description_v0functions_function_id_description_patch_response import (
    UpdateFunctionDescriptionV0FunctionsFunctionIdDescriptionPatchResponse,
)
from .types.update_function_title_v0functions_function_id_title_patch_response import (
    UpdateFunctionTitleV0FunctionsFunctionIdTitlePatchResponse,
)
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawFunctionsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_functions(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[
        PageAnnotatedUnionRegisteredProjectFunctionRegisteredPythonCodeFunctionRegisteredSolverFunctionFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClass
    ]:
        """
        List functions

        New in *version 0.8.0*

        Added in *version 0.9.0*: add `created_at` field in the registered function-related objects

        Parameters
        ----------
        limit : typing.Optional[int]

        offset : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PageAnnotatedUnionRegisteredProjectFunctionRegisteredPythonCodeFunctionRegisteredSolverFunctionFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClass]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v0/functions",
            method="GET",
            params={
                "limit": limit,
                "offset": offset,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PageAnnotatedUnionRegisteredProjectFunctionRegisteredPythonCodeFunctionRegisteredSolverFunctionFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClass,
                    parse_obj_as(
                        type_=PageAnnotatedUnionRegisteredProjectFunctionRegisteredPythonCodeFunctionRegisteredSolverFunctionFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClass,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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

    def register_function(
        self,
        *,
        request: RegisterFunctionV0FunctionsPostRequest,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[RegisterFunctionV0FunctionsPostResponse]:
        """
        Create function

        New in *version 0.8.0*

        Added in *version 0.9.0*: add `created_at` field in the registered function-related objects

        Parameters
        ----------
        request : RegisterFunctionV0FunctionsPostRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[RegisterFunctionV0FunctionsPostResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v0/functions",
            method="POST",
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=RegisterFunctionV0FunctionsPostRequest, direction="write"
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
                    RegisterFunctionV0FunctionsPostResponse,
                    parse_obj_as(
                        type_=RegisterFunctionV0FunctionsPostResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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

    def get_function(
        self, function_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetFunctionV0FunctionsFunctionIdGetResponse]:
        """
        Get function

        New in *version 0.8.0*

        Added in *version 0.9.0*: add `created_at` field in the registered function-related objects

        Parameters
        ----------
        function_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetFunctionV0FunctionsFunctionIdGetResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v0/functions/{encode_path_param(function_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetFunctionV0FunctionsFunctionIdGetResponse,
                    parse_obj_as(
                        type_=GetFunctionV0FunctionsFunctionIdGetResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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

    def delete_function(
        self, function_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Any]:
        """
        Delete function

        New in *version 0.8.0*

        Parameters
        ----------
        function_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Any]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v0/functions/{encode_path_param(function_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return HttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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

    def list_function_jobs_for_functionid(
        self,
        function_id: str,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[
        PageAnnotatedUnionRegisteredProjectFunctionJobRegisteredPythonCodeFunctionJobRegisteredSolverFunctionJobFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClass
    ]:
        """
        List function jobs for a function

        New in *version 0.8.0*

        Added in *version 0.9.0*: add `created_at` field in the registered function-related objects

        Parameters
        ----------
        function_id : str

        limit : typing.Optional[int]

        offset : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PageAnnotatedUnionRegisteredProjectFunctionJobRegisteredPythonCodeFunctionJobRegisteredSolverFunctionJobFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClass]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v0/functions/{encode_path_param(function_id)}/jobs",
            method="GET",
            params={
                "limit": limit,
                "offset": offset,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PageAnnotatedUnionRegisteredProjectFunctionJobRegisteredPythonCodeFunctionJobRegisteredSolverFunctionJobFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClass,
                    parse_obj_as(
                        type_=PageAnnotatedUnionRegisteredProjectFunctionJobRegisteredPythonCodeFunctionJobRegisteredSolverFunctionJobFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClass,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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

    def update_function_title(
        self, function_id: str, *, title: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[UpdateFunctionTitleV0FunctionsFunctionIdTitlePatchResponse]:
        """
        Update function

        New in *version 0.8.0*

        Added in *version 0.9.0*: add `created_at` field in the registered function-related objects

        Parameters
        ----------
        function_id : str

        title : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UpdateFunctionTitleV0FunctionsFunctionIdTitlePatchResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v0/functions/{encode_path_param(function_id)}/title",
            method="PATCH",
            params={
                "title": title,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UpdateFunctionTitleV0FunctionsFunctionIdTitlePatchResponse,
                    parse_obj_as(
                        type_=UpdateFunctionTitleV0FunctionsFunctionIdTitlePatchResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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

    def update_function_description(
        self, function_id: str, *, description: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[UpdateFunctionDescriptionV0FunctionsFunctionIdDescriptionPatchResponse]:
        """
        Update function

        New in *version 0.8.0*

        Added in *version 0.9.0*: add `created_at` field in the registered function-related objects

        Parameters
        ----------
        function_id : str

        description : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UpdateFunctionDescriptionV0FunctionsFunctionIdDescriptionPatchResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v0/functions/{encode_path_param(function_id)}/description",
            method="PATCH",
            params={
                "description": description,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UpdateFunctionDescriptionV0FunctionsFunctionIdDescriptionPatchResponse,
                    parse_obj_as(
                        type_=UpdateFunctionDescriptionV0FunctionsFunctionIdDescriptionPatchResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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

    def get_function_inputschema(
        self, function_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetFunctionInputschemaV0FunctionsFunctionIdInputSchemaGetResponse]:
        """
        Get function input schema

        New in *version 0.8.0*

        Parameters
        ----------
        function_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetFunctionInputschemaV0FunctionsFunctionIdInputSchemaGetResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v0/functions/{encode_path_param(function_id)}/input_schema",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetFunctionInputschemaV0FunctionsFunctionIdInputSchemaGetResponse,
                    parse_obj_as(
                        type_=GetFunctionInputschemaV0FunctionsFunctionIdInputSchemaGetResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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

    def get_function_outputschema(
        self, function_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetFunctionOutputschemaV0FunctionsFunctionIdOutputSchemaGetResponse]:
        """
        Get function output schema

        New in *version 0.8.0*

        Parameters
        ----------
        function_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetFunctionOutputschemaV0FunctionsFunctionIdOutputSchemaGetResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v0/functions/{encode_path_param(function_id)}/output_schema",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetFunctionOutputschemaV0FunctionsFunctionIdOutputSchemaGetResponse,
                    parse_obj_as(
                        type_=GetFunctionOutputschemaV0FunctionsFunctionIdOutputSchemaGetResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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

    def validate_function_inputs(
        self,
        function_id: str,
        *,
        request: typing.Optional[typing.Dict[str, typing.Any]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[typing.Any]]:
        """
        Validate inputs against the function's input schema

        New in *version 0.8.0*

        Parameters
        ----------
        function_id : str

        request : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[typing.Any]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v0/functions/{encode_path_param(function_id)}:validate_inputs",
            method="POST",
            json=request,
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[typing.Any],
                    parse_obj_as(
                        type_=typing.List[typing.Any],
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
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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

    def run_function(
        self,
        function_id: str,
        *,
        simcore_parent_project_uuid: RunFunctionV0FunctionsFunctionIdRunPostRequestXSimcoreParentProjectUuid,
        simcore_parent_node_id: RunFunctionV0FunctionsFunctionIdRunPostRequestXSimcoreParentNodeId,
        request: typing.Optional[typing.Dict[str, typing.Any]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[RunFunctionV0FunctionsFunctionIdRunPostResponse]:
        """
        Run function

        New in *version 0.8.0*

        Added in *version 0.9.0*: add `created_at` field in the registered function-related objects

        Parameters
        ----------
        function_id : str

        simcore_parent_project_uuid : RunFunctionV0FunctionsFunctionIdRunPostRequestXSimcoreParentProjectUuid

        simcore_parent_node_id : RunFunctionV0FunctionsFunctionIdRunPostRequestXSimcoreParentNodeId

        request : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[RunFunctionV0FunctionsFunctionIdRunPostResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v0/functions/{encode_path_param(function_id)}:run",
            method="POST",
            json=request,
            headers={
                "content-type": "application/json",
                "x-simcore-parent-project-uuid": str(simcore_parent_project_uuid)
                if simcore_parent_project_uuid is not None
                else None,
                "x-simcore-parent-node-id": str(simcore_parent_node_id) if simcore_parent_node_id is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RunFunctionV0FunctionsFunctionIdRunPostResponse,
                    parse_obj_as(
                        type_=RunFunctionV0FunctionsFunctionIdRunPostResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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

    def map_function(
        self,
        function_id: str,
        *,
        simcore_parent_project_uuid: MapFunctionV0FunctionsFunctionIdMapPostRequestXSimcoreParentProjectUuid,
        simcore_parent_node_id: MapFunctionV0FunctionsFunctionIdMapPostRequestXSimcoreParentNodeId,
        request: typing.Sequence[typing.Optional[typing.Dict[str, typing.Any]]],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[RegisteredFunctionJobCollection]:
        """
        Map function over input parameters

        New in *version 0.8.0*

        Added in *version 0.9.0*: add `created_at` field in the registered function-related objects

        Parameters
        ----------
        function_id : str

        simcore_parent_project_uuid : MapFunctionV0FunctionsFunctionIdMapPostRequestXSimcoreParentProjectUuid

        simcore_parent_node_id : MapFunctionV0FunctionsFunctionIdMapPostRequestXSimcoreParentNodeId

        request : typing.Sequence[typing.Optional[typing.Dict[str, typing.Any]]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[RegisteredFunctionJobCollection]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v0/functions/{encode_path_param(function_id)}:map",
            method="POST",
            json=request,
            headers={
                "content-type": "application/json",
                "x-simcore-parent-project-uuid": str(simcore_parent_project_uuid)
                if simcore_parent_project_uuid is not None
                else None,
                "x-simcore-parent-node-id": str(simcore_parent_node_id) if simcore_parent_node_id is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RegisteredFunctionJobCollection,
                    parse_obj_as(
                        type_=RegisteredFunctionJobCollection,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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


class AsyncRawFunctionsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_functions(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[
        PageAnnotatedUnionRegisteredProjectFunctionRegisteredPythonCodeFunctionRegisteredSolverFunctionFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClass
    ]:
        """
        List functions

        New in *version 0.8.0*

        Added in *version 0.9.0*: add `created_at` field in the registered function-related objects

        Parameters
        ----------
        limit : typing.Optional[int]

        offset : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PageAnnotatedUnionRegisteredProjectFunctionRegisteredPythonCodeFunctionRegisteredSolverFunctionFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClass]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v0/functions",
            method="GET",
            params={
                "limit": limit,
                "offset": offset,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PageAnnotatedUnionRegisteredProjectFunctionRegisteredPythonCodeFunctionRegisteredSolverFunctionFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClass,
                    parse_obj_as(
                        type_=PageAnnotatedUnionRegisteredProjectFunctionRegisteredPythonCodeFunctionRegisteredSolverFunctionFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClass,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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

    async def register_function(
        self,
        *,
        request: RegisterFunctionV0FunctionsPostRequest,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[RegisterFunctionV0FunctionsPostResponse]:
        """
        Create function

        New in *version 0.8.0*

        Added in *version 0.9.0*: add `created_at` field in the registered function-related objects

        Parameters
        ----------
        request : RegisterFunctionV0FunctionsPostRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[RegisterFunctionV0FunctionsPostResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v0/functions",
            method="POST",
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=RegisterFunctionV0FunctionsPostRequest, direction="write"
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
                    RegisterFunctionV0FunctionsPostResponse,
                    parse_obj_as(
                        type_=RegisterFunctionV0FunctionsPostResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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

    async def get_function(
        self, function_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetFunctionV0FunctionsFunctionIdGetResponse]:
        """
        Get function

        New in *version 0.8.0*

        Added in *version 0.9.0*: add `created_at` field in the registered function-related objects

        Parameters
        ----------
        function_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetFunctionV0FunctionsFunctionIdGetResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v0/functions/{encode_path_param(function_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetFunctionV0FunctionsFunctionIdGetResponse,
                    parse_obj_as(
                        type_=GetFunctionV0FunctionsFunctionIdGetResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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

    async def delete_function(
        self, function_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Any]:
        """
        Delete function

        New in *version 0.8.0*

        Parameters
        ----------
        function_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Any]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v0/functions/{encode_path_param(function_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return AsyncHttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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

    async def list_function_jobs_for_functionid(
        self,
        function_id: str,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[
        PageAnnotatedUnionRegisteredProjectFunctionJobRegisteredPythonCodeFunctionJobRegisteredSolverFunctionJobFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClass
    ]:
        """
        List function jobs for a function

        New in *version 0.8.0*

        Added in *version 0.9.0*: add `created_at` field in the registered function-related objects

        Parameters
        ----------
        function_id : str

        limit : typing.Optional[int]

        offset : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PageAnnotatedUnionRegisteredProjectFunctionJobRegisteredPythonCodeFunctionJobRegisteredSolverFunctionJobFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClass]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v0/functions/{encode_path_param(function_id)}/jobs",
            method="GET",
            params={
                "limit": limit,
                "offset": offset,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PageAnnotatedUnionRegisteredProjectFunctionJobRegisteredPythonCodeFunctionJobRegisteredSolverFunctionJobFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClass,
                    parse_obj_as(
                        type_=PageAnnotatedUnionRegisteredProjectFunctionJobRegisteredPythonCodeFunctionJobRegisteredSolverFunctionJobFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClass,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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

    async def update_function_title(
        self, function_id: str, *, title: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[UpdateFunctionTitleV0FunctionsFunctionIdTitlePatchResponse]:
        """
        Update function

        New in *version 0.8.0*

        Added in *version 0.9.0*: add `created_at` field in the registered function-related objects

        Parameters
        ----------
        function_id : str

        title : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UpdateFunctionTitleV0FunctionsFunctionIdTitlePatchResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v0/functions/{encode_path_param(function_id)}/title",
            method="PATCH",
            params={
                "title": title,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UpdateFunctionTitleV0FunctionsFunctionIdTitlePatchResponse,
                    parse_obj_as(
                        type_=UpdateFunctionTitleV0FunctionsFunctionIdTitlePatchResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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

    async def update_function_description(
        self, function_id: str, *, description: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[UpdateFunctionDescriptionV0FunctionsFunctionIdDescriptionPatchResponse]:
        """
        Update function

        New in *version 0.8.0*

        Added in *version 0.9.0*: add `created_at` field in the registered function-related objects

        Parameters
        ----------
        function_id : str

        description : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UpdateFunctionDescriptionV0FunctionsFunctionIdDescriptionPatchResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v0/functions/{encode_path_param(function_id)}/description",
            method="PATCH",
            params={
                "description": description,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UpdateFunctionDescriptionV0FunctionsFunctionIdDescriptionPatchResponse,
                    parse_obj_as(
                        type_=UpdateFunctionDescriptionV0FunctionsFunctionIdDescriptionPatchResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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

    async def get_function_inputschema(
        self, function_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetFunctionInputschemaV0FunctionsFunctionIdInputSchemaGetResponse]:
        """
        Get function input schema

        New in *version 0.8.0*

        Parameters
        ----------
        function_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetFunctionInputschemaV0FunctionsFunctionIdInputSchemaGetResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v0/functions/{encode_path_param(function_id)}/input_schema",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetFunctionInputschemaV0FunctionsFunctionIdInputSchemaGetResponse,
                    parse_obj_as(
                        type_=GetFunctionInputschemaV0FunctionsFunctionIdInputSchemaGetResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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

    async def get_function_outputschema(
        self, function_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetFunctionOutputschemaV0FunctionsFunctionIdOutputSchemaGetResponse]:
        """
        Get function output schema

        New in *version 0.8.0*

        Parameters
        ----------
        function_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetFunctionOutputschemaV0FunctionsFunctionIdOutputSchemaGetResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v0/functions/{encode_path_param(function_id)}/output_schema",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetFunctionOutputschemaV0FunctionsFunctionIdOutputSchemaGetResponse,
                    parse_obj_as(
                        type_=GetFunctionOutputschemaV0FunctionsFunctionIdOutputSchemaGetResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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

    async def validate_function_inputs(
        self,
        function_id: str,
        *,
        request: typing.Optional[typing.Dict[str, typing.Any]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[typing.Any]]:
        """
        Validate inputs against the function's input schema

        New in *version 0.8.0*

        Parameters
        ----------
        function_id : str

        request : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[typing.Any]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v0/functions/{encode_path_param(function_id)}:validate_inputs",
            method="POST",
            json=request,
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[typing.Any],
                    parse_obj_as(
                        type_=typing.List[typing.Any],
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
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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

    async def run_function(
        self,
        function_id: str,
        *,
        simcore_parent_project_uuid: RunFunctionV0FunctionsFunctionIdRunPostRequestXSimcoreParentProjectUuid,
        simcore_parent_node_id: RunFunctionV0FunctionsFunctionIdRunPostRequestXSimcoreParentNodeId,
        request: typing.Optional[typing.Dict[str, typing.Any]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[RunFunctionV0FunctionsFunctionIdRunPostResponse]:
        """
        Run function

        New in *version 0.8.0*

        Added in *version 0.9.0*: add `created_at` field in the registered function-related objects

        Parameters
        ----------
        function_id : str

        simcore_parent_project_uuid : RunFunctionV0FunctionsFunctionIdRunPostRequestXSimcoreParentProjectUuid

        simcore_parent_node_id : RunFunctionV0FunctionsFunctionIdRunPostRequestXSimcoreParentNodeId

        request : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[RunFunctionV0FunctionsFunctionIdRunPostResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v0/functions/{encode_path_param(function_id)}:run",
            method="POST",
            json=request,
            headers={
                "content-type": "application/json",
                "x-simcore-parent-project-uuid": str(simcore_parent_project_uuid)
                if simcore_parent_project_uuid is not None
                else None,
                "x-simcore-parent-node-id": str(simcore_parent_node_id) if simcore_parent_node_id is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RunFunctionV0FunctionsFunctionIdRunPostResponse,
                    parse_obj_as(
                        type_=RunFunctionV0FunctionsFunctionIdRunPostResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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

    async def map_function(
        self,
        function_id: str,
        *,
        simcore_parent_project_uuid: MapFunctionV0FunctionsFunctionIdMapPostRequestXSimcoreParentProjectUuid,
        simcore_parent_node_id: MapFunctionV0FunctionsFunctionIdMapPostRequestXSimcoreParentNodeId,
        request: typing.Sequence[typing.Optional[typing.Dict[str, typing.Any]]],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[RegisteredFunctionJobCollection]:
        """
        Map function over input parameters

        New in *version 0.8.0*

        Added in *version 0.9.0*: add `created_at` field in the registered function-related objects

        Parameters
        ----------
        function_id : str

        simcore_parent_project_uuid : MapFunctionV0FunctionsFunctionIdMapPostRequestXSimcoreParentProjectUuid

        simcore_parent_node_id : MapFunctionV0FunctionsFunctionIdMapPostRequestXSimcoreParentNodeId

        request : typing.Sequence[typing.Optional[typing.Dict[str, typing.Any]]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[RegisteredFunctionJobCollection]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v0/functions/{encode_path_param(function_id)}:map",
            method="POST",
            json=request,
            headers={
                "content-type": "application/json",
                "x-simcore-parent-project-uuid": str(simcore_parent_project_uuid)
                if simcore_parent_project_uuid is not None
                else None,
                "x-simcore-parent-node-id": str(simcore_parent_node_id) if simcore_parent_node_id is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RegisteredFunctionJobCollection,
                    parse_obj_as(
                        type_=RegisteredFunctionJobCollection,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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

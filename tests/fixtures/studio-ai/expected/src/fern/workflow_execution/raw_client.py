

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
from ..errors.internal_server_error import InternalServerError
from ..errors.not_found_error import NotFoundError
from .types.post_api_invoke_request_workflow import PostApiInvokeRequestWorkflow
from .types.post_api_invoke_response import PostApiInvokeResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawWorkflowExecutionClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def execute_workflow_with_multi_agent_orchestration(
        self,
        *,
        workflow: PostApiInvokeRequestWorkflow,
        thread_id: typing.Optional[str] = OMIT,
        project_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PostApiInvokeResponse]:
        """
        Execute single-agent or multi-agent workflows with dependencies, parallel execution, and real-time monitoring.

        Parameters
        ----------
        workflow : PostApiInvokeRequestWorkflow

        thread_id : typing.Optional[str]
            Resume existing workflow

        project_id : typing.Optional[str]
            Project context

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PostApiInvokeResponse]
            Workflow execution result
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/invoke/",
            method="POST",
            json={
                "workflow": convert_and_respect_annotation_metadata(
                    object_=workflow, annotation=PostApiInvokeRequestWorkflow, direction="write"
                ),
                "threadId": thread_id,
                "projectId": project_id,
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
                    PostApiInvokeResponse,
                    parse_obj_as(
                        type_=PostApiInvokeResponse,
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
            if _response.status_code == 500:
                raise InternalServerError(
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


class AsyncRawWorkflowExecutionClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def execute_workflow_with_multi_agent_orchestration(
        self,
        *,
        workflow: PostApiInvokeRequestWorkflow,
        thread_id: typing.Optional[str] = OMIT,
        project_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PostApiInvokeResponse]:
        """
        Execute single-agent or multi-agent workflows with dependencies, parallel execution, and real-time monitoring.

        Parameters
        ----------
        workflow : PostApiInvokeRequestWorkflow

        thread_id : typing.Optional[str]
            Resume existing workflow

        project_id : typing.Optional[str]
            Project context

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PostApiInvokeResponse]
            Workflow execution result
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/invoke/",
            method="POST",
            json={
                "workflow": convert_and_respect_annotation_metadata(
                    object_=workflow, annotation=PostApiInvokeRequestWorkflow, direction="write"
                ),
                "threadId": thread_id,
                "projectId": project_id,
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
                    PostApiInvokeResponse,
                    parse_obj_as(
                        type_=PostApiInvokeResponse,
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
            if _response.status_code == 500:
                raise InternalServerError(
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

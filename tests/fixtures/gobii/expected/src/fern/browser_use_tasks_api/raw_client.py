

import datetime as dt
import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.bad_request_error import BadRequestError
from ..errors.conflict_error import ConflictError
from ..errors.payment_required_error import PaymentRequiredError
from ..types.agent_detail import AgentDetail
from ..types.cancel_task_conflict_response import CancelTaskConflictResponse
from ..types.cancel_task_response import CancelTaskResponse
from ..types.insufficient_credits_response import InsufficientCreditsResponse
from ..types.paginated_agent_list_list import PaginatedAgentListList
from ..types.paginated_task_list_list import PaginatedTaskListList
from ..types.status_enum import StatusEnum
from ..types.task_detail import TaskDetail
from ..types.task_list import TaskList
from ..types.validation_error_response import ValidationErrorResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawBrowserUseTasksApiClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_agents(
        self,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PaginatedAgentListList]:
        """
        List Legacy Browser-Use Agents with the Gobii REST API endpoint GET /agents/browser-use/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        page : typing.Optional[int]
            A page number within the paginated result set.

        page_size : typing.Optional[int]
            Number of results to return per page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PaginatedAgentListList]

        """
        _response = self._client_wrapper.httpx_client.request(
            "agents/browser-use/",
            method="GET",
            params={
                "page": page,
                "page_size": page_size,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PaginatedAgentListList,
                    parse_obj_as(
                        type_=PaginatedAgentListList,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def create_agent(
        self,
        *,
        name: str,
        id: typing.Optional[str] = OMIT,
        user_email: typing.Optional[str] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        listing_description: typing.Optional[str] = OMIT,
        mini_description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[AgentDetail]:
        """
        Create Legacy Browser-Use Agent with the Gobii REST API endpoint POST /agents/browser-use/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        name : str

        id : typing.Optional[str]

        user_email : typing.Optional[str]

        created_at : typing.Optional[dt.datetime]

        updated_at : typing.Optional[dt.datetime]

        listing_description : typing.Optional[str]
            Human-readable description of what the agent does.

        mini_description : typing.Optional[str]
            Human-readable brief description of what the agent does.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AgentDetail]

        """
        _response = self._client_wrapper.httpx_client.request(
            "agents/browser-use/",
            method="POST",
            json={
                "id": id,
                "user_email": user_email,
                "name": name,
                "created_at": created_at,
                "updated_at": updated_at,
                "listing_description": listing_description,
                "mini_description": mini_description,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AgentDetail,
                    parse_obj_as(
                        type_=AgentDetail,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def list_tasks(
        self,
        agent_id: str,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PaginatedTaskListList]:
        """
        List Legacy Agent Tasks with the Gobii REST API endpoint GET /agents/browser-use/{agentId}/tasks/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        agent_id : str

        page : typing.Optional[int]
            A page number within the paginated result set.

        page_size : typing.Optional[int]
            Number of results to return per page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PaginatedTaskListList]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"agents/browser-use/{encode_path_param(agent_id)}/tasks/",
            method="GET",
            params={
                "page": page,
                "page_size": page_size,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PaginatedTaskListList,
                    parse_obj_as(
                        type_=PaginatedTaskListList,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def assign_task(
        self,
        agent_id_: str,
        *,
        id: typing.Optional[str] = OMIT,
        agent: typing.Optional[str] = OMIT,
        agent_id: typing.Optional[str] = OMIT,
        organization_id: typing.Optional[str] = OMIT,
        prompt: typing.Optional[str] = OMIT,
        output_schema: typing.Optional[typing.Any] = OMIT,
        status: typing.Optional[StatusEnum] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        error_message: typing.Optional[str] = OMIT,
        wait: typing.Optional[int] = OMIT,
        secrets: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        credits_cost: typing.Optional[str] = OMIT,
        webhook: typing.Optional[str] = OMIT,
        webhook_last_called_at: typing.Optional[dt.datetime] = OMIT,
        webhook_last_status_code: typing.Optional[int] = OMIT,
        webhook_last_error: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[TaskDetail]:
        """
        Create Legacy Agent Task with the Gobii REST API endpoint POST /agents/browser-use/{agentId}/tasks/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        agent_id_ : str

        id : typing.Optional[str]

        agent : typing.Optional[str]

        agent_id : typing.Optional[str]
            ID of the browser-use agent to use for this task. If not specified, the task will be created for the authenticated user's agent.

        organization_id : typing.Optional[str]
            ID of the organization that owns the agent, if any.

        prompt : typing.Optional[str]

        output_schema : typing.Optional[typing.Any]
            Optional JSON schema to define structured output from the agent

        status : typing.Optional[StatusEnum]

        created_at : typing.Optional[dt.datetime]

        updated_at : typing.Optional[dt.datetime]

        error_message : typing.Optional[str]

        wait : typing.Optional[int]
            Number of seconds to wait for the task to complete before returning. Defaults to 0 (no wait). Providing a value will run the task synchronously.

        secrets : typing.Optional[typing.Dict[str, typing.Any]]
            Domain-specific secrets for the task. REQUIRED FORMAT: {'https://example.com': {'x_api_key': 'value', 'x_username': 'user'}}. Each domain can have multiple secrets. Secret keys will be available as placeholders in the prompt for the specified domains.

        credits_cost : typing.Optional[str]
            Number of task credits used during execution.

        webhook : typing.Optional[str]
            HTTP or HTTPS URL invoked when the task finishes.

        webhook_last_called_at : typing.Optional[dt.datetime]
            Timestamp of the last webhook invocation, if any.

        webhook_last_status_code : typing.Optional[int]
            HTTP status code of the last webhook invocation, if any.

        webhook_last_error : typing.Optional[str]
            Error message of the last webhook invocation, if any.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[TaskDetail]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"agents/browser-use/{encode_path_param(agent_id_)}/tasks/",
            method="POST",
            json={
                "id": id,
                "agent": agent,
                "agent_id": agent_id,
                "organization_id": organization_id,
                "prompt": prompt,
                "output_schema": output_schema,
                "status": status,
                "created_at": created_at,
                "updated_at": updated_at,
                "error_message": error_message,
                "wait": wait,
                "secrets": secrets,
                "credits_cost": credits_cost,
                "webhook": webhook,
                "webhook_last_called_at": webhook_last_called_at,
                "webhook_last_status_code": webhook_last_status_code,
                "webhook_last_error": webhook_last_error,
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
                    TaskDetail,
                    parse_obj_as(
                        type_=TaskDetail,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ValidationErrorResponse,
                        parse_obj_as(
                            type_=ValidationErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 402:
                raise PaymentRequiredError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InsufficientCreditsResponse,
                        parse_obj_as(
                            type_=InsufficientCreditsResponse,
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

    def get_task(
        self, agent_id: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[TaskDetail]:
        """
        Get Legacy Agent Task with the Gobii REST API endpoint GET /agents/browser-use/{agentId}/tasks/{id}/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        agent_id : str

        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[TaskDetail]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"agents/browser-use/{encode_path_param(agent_id)}/tasks/{encode_path_param(id)}/",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TaskDetail,
                    parse_obj_as(
                        type_=TaskDetail,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def update_task(
        self,
        agent_id_: str,
        id_: str,
        *,
        id: typing.Optional[str] = OMIT,
        agent: typing.Optional[str] = OMIT,
        agent_id: typing.Optional[str] = OMIT,
        organization_id: typing.Optional[str] = OMIT,
        prompt: typing.Optional[str] = OMIT,
        output_schema: typing.Optional[typing.Any] = OMIT,
        status: typing.Optional[StatusEnum] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        error_message: typing.Optional[str] = OMIT,
        wait: typing.Optional[int] = OMIT,
        secrets: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        credits_cost: typing.Optional[str] = OMIT,
        webhook: typing.Optional[str] = OMIT,
        webhook_last_called_at: typing.Optional[dt.datetime] = OMIT,
        webhook_last_status_code: typing.Optional[int] = OMIT,
        webhook_last_error: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[TaskDetail]:
        """
        Replace Legacy Agent Task with the Gobii REST API endpoint PUT /agents/browser-use/{agentId}/tasks/{id}/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        agent_id_ : str

        id_ : str

        id : typing.Optional[str]

        agent : typing.Optional[str]

        agent_id : typing.Optional[str]
            ID of the browser-use agent to use for this task. If not specified, the task will be created for the authenticated user's agent.

        organization_id : typing.Optional[str]
            ID of the organization that owns the agent, if any.

        prompt : typing.Optional[str]

        output_schema : typing.Optional[typing.Any]
            Optional JSON schema to define structured output from the agent

        status : typing.Optional[StatusEnum]

        created_at : typing.Optional[dt.datetime]

        updated_at : typing.Optional[dt.datetime]

        error_message : typing.Optional[str]

        wait : typing.Optional[int]
            Number of seconds to wait for the task to complete before returning. Defaults to 0 (no wait). Providing a value will run the task synchronously.

        secrets : typing.Optional[typing.Dict[str, typing.Any]]
            Domain-specific secrets for the task. REQUIRED FORMAT: {'https://example.com': {'x_api_key': 'value', 'x_username': 'user'}}. Each domain can have multiple secrets. Secret keys will be available as placeholders in the prompt for the specified domains.

        credits_cost : typing.Optional[str]
            Number of task credits used during execution.

        webhook : typing.Optional[str]
            HTTP or HTTPS URL invoked when the task finishes.

        webhook_last_called_at : typing.Optional[dt.datetime]
            Timestamp of the last webhook invocation, if any.

        webhook_last_status_code : typing.Optional[int]
            HTTP status code of the last webhook invocation, if any.

        webhook_last_error : typing.Optional[str]
            Error message of the last webhook invocation, if any.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[TaskDetail]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"agents/browser-use/{encode_path_param(agent_id_)}/tasks/{encode_path_param(id_)}/",
            method="PUT",
            json={
                "id": id,
                "agent": agent,
                "agent_id": agent_id,
                "organization_id": organization_id,
                "prompt": prompt,
                "output_schema": output_schema,
                "status": status,
                "created_at": created_at,
                "updated_at": updated_at,
                "error_message": error_message,
                "wait": wait,
                "secrets": secrets,
                "credits_cost": credits_cost,
                "webhook": webhook,
                "webhook_last_called_at": webhook_last_called_at,
                "webhook_last_status_code": webhook_last_status_code,
                "webhook_last_error": webhook_last_error,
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
                    TaskDetail,
                    parse_obj_as(
                        type_=TaskDetail,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def delete_task(
        self, agent_id: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Delete Legacy Agent Task with the Gobii REST API endpoint DELETE /agents/browser-use/{agentId}/tasks/{id}/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        agent_id : str

        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"agents/browser-use/{encode_path_param(agent_id)}/tasks/{encode_path_param(id)}/",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def update_task_status_partial(
        self,
        agent_id_: str,
        id_: str,
        *,
        id: typing.Optional[str] = OMIT,
        agent: typing.Optional[str] = OMIT,
        agent_id: typing.Optional[str] = OMIT,
        organization_id: typing.Optional[str] = OMIT,
        prompt: typing.Optional[str] = OMIT,
        output_schema: typing.Optional[typing.Any] = OMIT,
        status: typing.Optional[StatusEnum] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        error_message: typing.Optional[str] = OMIT,
        wait: typing.Optional[int] = OMIT,
        secrets: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        credits_cost: typing.Optional[str] = OMIT,
        webhook: typing.Optional[str] = OMIT,
        webhook_last_called_at: typing.Optional[dt.datetime] = OMIT,
        webhook_last_status_code: typing.Optional[int] = OMIT,
        webhook_last_error: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[TaskDetail]:
        """
        Patch Legacy Agent Task with the Gobii REST API endpoint PATCH /agents/browser-use/{agentId}/tasks/{id}/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        agent_id_ : str

        id_ : str

        id : typing.Optional[str]

        agent : typing.Optional[str]

        agent_id : typing.Optional[str]
            ID of the browser-use agent to use for this task. If not specified, the task will be created for the authenticated user's agent.

        organization_id : typing.Optional[str]
            ID of the organization that owns the agent, if any.

        prompt : typing.Optional[str]

        output_schema : typing.Optional[typing.Any]
            Optional JSON schema to define structured output from the agent

        status : typing.Optional[StatusEnum]

        created_at : typing.Optional[dt.datetime]

        updated_at : typing.Optional[dt.datetime]

        error_message : typing.Optional[str]

        wait : typing.Optional[int]
            Number of seconds to wait for the task to complete before returning. Defaults to 0 (no wait). Providing a value will run the task synchronously.

        secrets : typing.Optional[typing.Dict[str, typing.Any]]
            Domain-specific secrets for the task. REQUIRED FORMAT: {'https://example.com': {'x_api_key': 'value', 'x_username': 'user'}}. Each domain can have multiple secrets. Secret keys will be available as placeholders in the prompt for the specified domains.

        credits_cost : typing.Optional[str]
            Number of task credits used during execution.

        webhook : typing.Optional[str]
            HTTP or HTTPS URL invoked when the task finishes.

        webhook_last_called_at : typing.Optional[dt.datetime]
            Timestamp of the last webhook invocation, if any.

        webhook_last_status_code : typing.Optional[int]
            HTTP status code of the last webhook invocation, if any.

        webhook_last_error : typing.Optional[str]
            Error message of the last webhook invocation, if any.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[TaskDetail]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"agents/browser-use/{encode_path_param(agent_id_)}/tasks/{encode_path_param(id_)}/",
            method="PATCH",
            json={
                "id": id,
                "agent": agent,
                "agent_id": agent_id,
                "organization_id": organization_id,
                "prompt": prompt,
                "output_schema": output_schema,
                "status": status,
                "created_at": created_at,
                "updated_at": updated_at,
                "error_message": error_message,
                "wait": wait,
                "secrets": secrets,
                "credits_cost": credits_cost,
                "webhook": webhook,
                "webhook_last_called_at": webhook_last_called_at,
                "webhook_last_status_code": webhook_last_status_code,
                "webhook_last_error": webhook_last_error,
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
                    TaskDetail,
                    parse_obj_as(
                        type_=TaskDetail,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def cancel_task(
        self, agent_id: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[CancelTaskResponse]:
        """
        Cancel Legacy Agent Task with the Gobii REST API endpoint POST /agents/browser-use/{agentId}/tasks/{id}/cancel/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        agent_id : str

        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CancelTaskResponse]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"agents/browser-use/{encode_path_param(agent_id)}/tasks/{encode_path_param(id)}/cancel/",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CancelTaskResponse,
                    parse_obj_as(
                        type_=CancelTaskResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        CancelTaskConflictResponse,
                        parse_obj_as(
                            type_=CancelTaskConflictResponse,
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

    def get_task_result(
        self, agent_id: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[TaskDetail]:
        """
        Get Legacy Agent Task Result with the Gobii REST API endpoint GET /agents/browser-use/{agentId}/tasks/{id}/result/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        agent_id : str

        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[TaskDetail]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"agents/browser-use/{encode_path_param(agent_id)}/tasks/{encode_path_param(id)}/result/",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TaskDetail,
                    parse_obj_as(
                        type_=TaskDetail,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_agent(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[AgentDetail]:
        """
        Get Legacy Browser-Use Agent with the Gobii REST API endpoint GET /agents/browser-use/{id}/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        id : str
            A UUID string identifying this browser use agent.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AgentDetail]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"agents/browser-use/{encode_path_param(id)}/",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AgentDetail,
                    parse_obj_as(
                        type_=AgentDetail,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def update_agent(
        self,
        id_: str,
        *,
        name: str,
        id: typing.Optional[str] = OMIT,
        user_email: typing.Optional[str] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        listing_description: typing.Optional[str] = OMIT,
        mini_description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[AgentDetail]:
        """
        Replace Legacy Browser-Use Agent with the Gobii REST API endpoint PUT /agents/browser-use/{id}/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        id_ : str
            A UUID string identifying this browser use agent.

        name : str

        id : typing.Optional[str]

        user_email : typing.Optional[str]

        created_at : typing.Optional[dt.datetime]

        updated_at : typing.Optional[dt.datetime]

        listing_description : typing.Optional[str]
            Human-readable description of what the agent does.

        mini_description : typing.Optional[str]
            Human-readable brief description of what the agent does.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AgentDetail]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"agents/browser-use/{encode_path_param(id_)}/",
            method="PUT",
            json={
                "id": id,
                "user_email": user_email,
                "name": name,
                "created_at": created_at,
                "updated_at": updated_at,
                "listing_description": listing_description,
                "mini_description": mini_description,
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
                    AgentDetail,
                    parse_obj_as(
                        type_=AgentDetail,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def delete_agent(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[None]:
        """
        Delete Legacy Browser-Use Agent with the Gobii REST API endpoint DELETE /agents/browser-use/{id}/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        id : str
            A UUID string identifying this browser use agent.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"agents/browser-use/{encode_path_param(id)}/",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def update_agent_status_partial(
        self,
        id_path_param: str,
        *,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[AgentDetail]:
        """
        Patch Legacy Browser-Use Agent with the Gobii REST API endpoint PATCH /agents/browser-use/{id}/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        id_path_param : str
            A UUID string identifying this browser use agent.

        name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AgentDetail]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"agents/browser-use/{encode_path_param(id_path_param)}/",
            method="PATCH",
            json={
                "name": name,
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
                    AgentDetail,
                    parse_obj_as(
                        type_=AgentDetail,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def list_all_tasks(self, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[TaskList]:
        """
        List Standalone Legacy Tasks with the Gobii REST API endpoint GET /tasks/browser-use/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[TaskList]

        """
        _response = self._client_wrapper.httpx_client.request(
            "tasks/browser-use/",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TaskList,
                    parse_obj_as(
                        type_=TaskList,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def assign_task2(
        self,
        *,
        id: typing.Optional[str] = OMIT,
        agent: typing.Optional[str] = OMIT,
        agent_id: typing.Optional[str] = OMIT,
        organization_id: typing.Optional[str] = OMIT,
        prompt: typing.Optional[str] = OMIT,
        output_schema: typing.Optional[typing.Any] = OMIT,
        status: typing.Optional[StatusEnum] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        error_message: typing.Optional[str] = OMIT,
        wait: typing.Optional[int] = OMIT,
        secrets: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        credits_cost: typing.Optional[str] = OMIT,
        webhook: typing.Optional[str] = OMIT,
        webhook_last_called_at: typing.Optional[dt.datetime] = OMIT,
        webhook_last_status_code: typing.Optional[int] = OMIT,
        webhook_last_error: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[TaskDetail]:
        """
        Create Standalone Legacy Task with the Gobii REST API endpoint POST /tasks/browser-use/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        id : typing.Optional[str]

        agent : typing.Optional[str]

        agent_id : typing.Optional[str]
            ID of the browser-use agent to use for this task. If not specified, the task will be created for the authenticated user's agent.

        organization_id : typing.Optional[str]
            ID of the organization that owns the agent, if any.

        prompt : typing.Optional[str]

        output_schema : typing.Optional[typing.Any]
            Optional JSON schema to define structured output from the agent

        status : typing.Optional[StatusEnum]

        created_at : typing.Optional[dt.datetime]

        updated_at : typing.Optional[dt.datetime]

        error_message : typing.Optional[str]

        wait : typing.Optional[int]
            Number of seconds to wait for the task to complete before returning. Defaults to 0 (no wait). Providing a value will run the task synchronously.

        secrets : typing.Optional[typing.Dict[str, typing.Any]]
            Domain-specific secrets for the task. REQUIRED FORMAT: {'https://example.com': {'x_api_key': 'value', 'x_username': 'user'}}. Each domain can have multiple secrets. Secret keys will be available as placeholders in the prompt for the specified domains.

        credits_cost : typing.Optional[str]
            Number of task credits used during execution.

        webhook : typing.Optional[str]
            HTTP or HTTPS URL invoked when the task finishes.

        webhook_last_called_at : typing.Optional[dt.datetime]
            Timestamp of the last webhook invocation, if any.

        webhook_last_status_code : typing.Optional[int]
            HTTP status code of the last webhook invocation, if any.

        webhook_last_error : typing.Optional[str]
            Error message of the last webhook invocation, if any.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[TaskDetail]

        """
        _response = self._client_wrapper.httpx_client.request(
            "tasks/browser-use/",
            method="POST",
            json={
                "id": id,
                "agent": agent,
                "agent_id": agent_id,
                "organization_id": organization_id,
                "prompt": prompt,
                "output_schema": output_schema,
                "status": status,
                "created_at": created_at,
                "updated_at": updated_at,
                "error_message": error_message,
                "wait": wait,
                "secrets": secrets,
                "credits_cost": credits_cost,
                "webhook": webhook,
                "webhook_last_called_at": webhook_last_called_at,
                "webhook_last_status_code": webhook_last_status_code,
                "webhook_last_error": webhook_last_error,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TaskDetail,
                    parse_obj_as(
                        type_=TaskDetail,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ValidationErrorResponse,
                        parse_obj_as(
                            type_=ValidationErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 402:
                raise PaymentRequiredError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InsufficientCreditsResponse,
                        parse_obj_as(
                            type_=InsufficientCreditsResponse,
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

    def get_task2(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[TaskDetail]:
        """
        Get Standalone Legacy Task with the Gobii REST API endpoint GET /tasks/browser-use/{id}/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[TaskDetail]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"tasks/browser-use/{encode_path_param(id)}/",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TaskDetail,
                    parse_obj_as(
                        type_=TaskDetail,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def update_task2(
        self,
        id_: str,
        *,
        id: typing.Optional[str] = OMIT,
        agent: typing.Optional[str] = OMIT,
        agent_id: typing.Optional[str] = OMIT,
        organization_id: typing.Optional[str] = OMIT,
        prompt: typing.Optional[str] = OMIT,
        output_schema: typing.Optional[typing.Any] = OMIT,
        status: typing.Optional[StatusEnum] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        error_message: typing.Optional[str] = OMIT,
        wait: typing.Optional[int] = OMIT,
        secrets: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        credits_cost: typing.Optional[str] = OMIT,
        webhook: typing.Optional[str] = OMIT,
        webhook_last_called_at: typing.Optional[dt.datetime] = OMIT,
        webhook_last_status_code: typing.Optional[int] = OMIT,
        webhook_last_error: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[TaskDetail]:
        """
        Replace Standalone Legacy Task with the Gobii REST API endpoint PUT /tasks/browser-use/{id}/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        id_ : str

        id : typing.Optional[str]

        agent : typing.Optional[str]

        agent_id : typing.Optional[str]
            ID of the browser-use agent to use for this task. If not specified, the task will be created for the authenticated user's agent.

        organization_id : typing.Optional[str]
            ID of the organization that owns the agent, if any.

        prompt : typing.Optional[str]

        output_schema : typing.Optional[typing.Any]
            Optional JSON schema to define structured output from the agent

        status : typing.Optional[StatusEnum]

        created_at : typing.Optional[dt.datetime]

        updated_at : typing.Optional[dt.datetime]

        error_message : typing.Optional[str]

        wait : typing.Optional[int]
            Number of seconds to wait for the task to complete before returning. Defaults to 0 (no wait). Providing a value will run the task synchronously.

        secrets : typing.Optional[typing.Dict[str, typing.Any]]
            Domain-specific secrets for the task. REQUIRED FORMAT: {'https://example.com': {'x_api_key': 'value', 'x_username': 'user'}}. Each domain can have multiple secrets. Secret keys will be available as placeholders in the prompt for the specified domains.

        credits_cost : typing.Optional[str]
            Number of task credits used during execution.

        webhook : typing.Optional[str]
            HTTP or HTTPS URL invoked when the task finishes.

        webhook_last_called_at : typing.Optional[dt.datetime]
            Timestamp of the last webhook invocation, if any.

        webhook_last_status_code : typing.Optional[int]
            HTTP status code of the last webhook invocation, if any.

        webhook_last_error : typing.Optional[str]
            Error message of the last webhook invocation, if any.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[TaskDetail]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"tasks/browser-use/{encode_path_param(id_)}/",
            method="PUT",
            json={
                "id": id,
                "agent": agent,
                "agent_id": agent_id,
                "organization_id": organization_id,
                "prompt": prompt,
                "output_schema": output_schema,
                "status": status,
                "created_at": created_at,
                "updated_at": updated_at,
                "error_message": error_message,
                "wait": wait,
                "secrets": secrets,
                "credits_cost": credits_cost,
                "webhook": webhook,
                "webhook_last_called_at": webhook_last_called_at,
                "webhook_last_status_code": webhook_last_status_code,
                "webhook_last_error": webhook_last_error,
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
                    TaskDetail,
                    parse_obj_as(
                        type_=TaskDetail,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def delete_task2(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[None]:
        """
        Delete Standalone Legacy Task with the Gobii REST API endpoint DELETE /tasks/browser-use/{id}/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"tasks/browser-use/{encode_path_param(id)}/",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def update_task_status_partial2(
        self,
        id_: str,
        *,
        id: typing.Optional[str] = OMIT,
        agent: typing.Optional[str] = OMIT,
        agent_id: typing.Optional[str] = OMIT,
        organization_id: typing.Optional[str] = OMIT,
        prompt: typing.Optional[str] = OMIT,
        output_schema: typing.Optional[typing.Any] = OMIT,
        status: typing.Optional[StatusEnum] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        error_message: typing.Optional[str] = OMIT,
        wait: typing.Optional[int] = OMIT,
        secrets: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        credits_cost: typing.Optional[str] = OMIT,
        webhook: typing.Optional[str] = OMIT,
        webhook_last_called_at: typing.Optional[dt.datetime] = OMIT,
        webhook_last_status_code: typing.Optional[int] = OMIT,
        webhook_last_error: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[TaskDetail]:
        """
        Patch Standalone Legacy Task with the Gobii REST API endpoint PATCH /tasks/browser-use/{id}/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        id_ : str

        id : typing.Optional[str]

        agent : typing.Optional[str]

        agent_id : typing.Optional[str]
            ID of the browser-use agent to use for this task. If not specified, the task will be created for the authenticated user's agent.

        organization_id : typing.Optional[str]
            ID of the organization that owns the agent, if any.

        prompt : typing.Optional[str]

        output_schema : typing.Optional[typing.Any]
            Optional JSON schema to define structured output from the agent

        status : typing.Optional[StatusEnum]

        created_at : typing.Optional[dt.datetime]

        updated_at : typing.Optional[dt.datetime]

        error_message : typing.Optional[str]

        wait : typing.Optional[int]
            Number of seconds to wait for the task to complete before returning. Defaults to 0 (no wait). Providing a value will run the task synchronously.

        secrets : typing.Optional[typing.Dict[str, typing.Any]]
            Domain-specific secrets for the task. REQUIRED FORMAT: {'https://example.com': {'x_api_key': 'value', 'x_username': 'user'}}. Each domain can have multiple secrets. Secret keys will be available as placeholders in the prompt for the specified domains.

        credits_cost : typing.Optional[str]
            Number of task credits used during execution.

        webhook : typing.Optional[str]
            HTTP or HTTPS URL invoked when the task finishes.

        webhook_last_called_at : typing.Optional[dt.datetime]
            Timestamp of the last webhook invocation, if any.

        webhook_last_status_code : typing.Optional[int]
            HTTP status code of the last webhook invocation, if any.

        webhook_last_error : typing.Optional[str]
            Error message of the last webhook invocation, if any.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[TaskDetail]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"tasks/browser-use/{encode_path_param(id_)}/",
            method="PATCH",
            json={
                "id": id,
                "agent": agent,
                "agent_id": agent_id,
                "organization_id": organization_id,
                "prompt": prompt,
                "output_schema": output_schema,
                "status": status,
                "created_at": created_at,
                "updated_at": updated_at,
                "error_message": error_message,
                "wait": wait,
                "secrets": secrets,
                "credits_cost": credits_cost,
                "webhook": webhook,
                "webhook_last_called_at": webhook_last_called_at,
                "webhook_last_status_code": webhook_last_status_code,
                "webhook_last_error": webhook_last_error,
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
                    TaskDetail,
                    parse_obj_as(
                        type_=TaskDetail,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def cancel_task2(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[CancelTaskResponse]:
        """
        Cancel Standalone Legacy Task with the Gobii REST API endpoint POST /tasks/browser-use/{id}/cancel/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CancelTaskResponse]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"tasks/browser-use/{encode_path_param(id)}/cancel/",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CancelTaskResponse,
                    parse_obj_as(
                        type_=CancelTaskResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        CancelTaskConflictResponse,
                        parse_obj_as(
                            type_=CancelTaskConflictResponse,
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

    def get_task_result2(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[TaskDetail]:
        """
        Get Standalone Legacy Task Result with the Gobii REST API endpoint GET /tasks/browser-use/{id}/result/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[TaskDetail]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"tasks/browser-use/{encode_path_param(id)}/result/",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TaskDetail,
                    parse_obj_as(
                        type_=TaskDetail,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawBrowserUseTasksApiClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_agents(
        self,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PaginatedAgentListList]:
        """
        List Legacy Browser-Use Agents with the Gobii REST API endpoint GET /agents/browser-use/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        page : typing.Optional[int]
            A page number within the paginated result set.

        page_size : typing.Optional[int]
            Number of results to return per page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PaginatedAgentListList]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "agents/browser-use/",
            method="GET",
            params={
                "page": page,
                "page_size": page_size,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PaginatedAgentListList,
                    parse_obj_as(
                        type_=PaginatedAgentListList,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def create_agent(
        self,
        *,
        name: str,
        id: typing.Optional[str] = OMIT,
        user_email: typing.Optional[str] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        listing_description: typing.Optional[str] = OMIT,
        mini_description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[AgentDetail]:
        """
        Create Legacy Browser-Use Agent with the Gobii REST API endpoint POST /agents/browser-use/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        name : str

        id : typing.Optional[str]

        user_email : typing.Optional[str]

        created_at : typing.Optional[dt.datetime]

        updated_at : typing.Optional[dt.datetime]

        listing_description : typing.Optional[str]
            Human-readable description of what the agent does.

        mini_description : typing.Optional[str]
            Human-readable brief description of what the agent does.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AgentDetail]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "agents/browser-use/",
            method="POST",
            json={
                "id": id,
                "user_email": user_email,
                "name": name,
                "created_at": created_at,
                "updated_at": updated_at,
                "listing_description": listing_description,
                "mini_description": mini_description,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AgentDetail,
                    parse_obj_as(
                        type_=AgentDetail,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def list_tasks(
        self,
        agent_id: str,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PaginatedTaskListList]:
        """
        List Legacy Agent Tasks with the Gobii REST API endpoint GET /agents/browser-use/{agentId}/tasks/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        agent_id : str

        page : typing.Optional[int]
            A page number within the paginated result set.

        page_size : typing.Optional[int]
            Number of results to return per page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PaginatedTaskListList]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"agents/browser-use/{encode_path_param(agent_id)}/tasks/",
            method="GET",
            params={
                "page": page,
                "page_size": page_size,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PaginatedTaskListList,
                    parse_obj_as(
                        type_=PaginatedTaskListList,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def assign_task(
        self,
        agent_id_: str,
        *,
        id: typing.Optional[str] = OMIT,
        agent: typing.Optional[str] = OMIT,
        agent_id: typing.Optional[str] = OMIT,
        organization_id: typing.Optional[str] = OMIT,
        prompt: typing.Optional[str] = OMIT,
        output_schema: typing.Optional[typing.Any] = OMIT,
        status: typing.Optional[StatusEnum] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        error_message: typing.Optional[str] = OMIT,
        wait: typing.Optional[int] = OMIT,
        secrets: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        credits_cost: typing.Optional[str] = OMIT,
        webhook: typing.Optional[str] = OMIT,
        webhook_last_called_at: typing.Optional[dt.datetime] = OMIT,
        webhook_last_status_code: typing.Optional[int] = OMIT,
        webhook_last_error: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[TaskDetail]:
        """
        Create Legacy Agent Task with the Gobii REST API endpoint POST /agents/browser-use/{agentId}/tasks/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        agent_id_ : str

        id : typing.Optional[str]

        agent : typing.Optional[str]

        agent_id : typing.Optional[str]
            ID of the browser-use agent to use for this task. If not specified, the task will be created for the authenticated user's agent.

        organization_id : typing.Optional[str]
            ID of the organization that owns the agent, if any.

        prompt : typing.Optional[str]

        output_schema : typing.Optional[typing.Any]
            Optional JSON schema to define structured output from the agent

        status : typing.Optional[StatusEnum]

        created_at : typing.Optional[dt.datetime]

        updated_at : typing.Optional[dt.datetime]

        error_message : typing.Optional[str]

        wait : typing.Optional[int]
            Number of seconds to wait for the task to complete before returning. Defaults to 0 (no wait). Providing a value will run the task synchronously.

        secrets : typing.Optional[typing.Dict[str, typing.Any]]
            Domain-specific secrets for the task. REQUIRED FORMAT: {'https://example.com': {'x_api_key': 'value', 'x_username': 'user'}}. Each domain can have multiple secrets. Secret keys will be available as placeholders in the prompt for the specified domains.

        credits_cost : typing.Optional[str]
            Number of task credits used during execution.

        webhook : typing.Optional[str]
            HTTP or HTTPS URL invoked when the task finishes.

        webhook_last_called_at : typing.Optional[dt.datetime]
            Timestamp of the last webhook invocation, if any.

        webhook_last_status_code : typing.Optional[int]
            HTTP status code of the last webhook invocation, if any.

        webhook_last_error : typing.Optional[str]
            Error message of the last webhook invocation, if any.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[TaskDetail]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"agents/browser-use/{encode_path_param(agent_id_)}/tasks/",
            method="POST",
            json={
                "id": id,
                "agent": agent,
                "agent_id": agent_id,
                "organization_id": organization_id,
                "prompt": prompt,
                "output_schema": output_schema,
                "status": status,
                "created_at": created_at,
                "updated_at": updated_at,
                "error_message": error_message,
                "wait": wait,
                "secrets": secrets,
                "credits_cost": credits_cost,
                "webhook": webhook,
                "webhook_last_called_at": webhook_last_called_at,
                "webhook_last_status_code": webhook_last_status_code,
                "webhook_last_error": webhook_last_error,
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
                    TaskDetail,
                    parse_obj_as(
                        type_=TaskDetail,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ValidationErrorResponse,
                        parse_obj_as(
                            type_=ValidationErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 402:
                raise PaymentRequiredError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InsufficientCreditsResponse,
                        parse_obj_as(
                            type_=InsufficientCreditsResponse,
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

    async def get_task(
        self, agent_id: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[TaskDetail]:
        """
        Get Legacy Agent Task with the Gobii REST API endpoint GET /agents/browser-use/{agentId}/tasks/{id}/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        agent_id : str

        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[TaskDetail]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"agents/browser-use/{encode_path_param(agent_id)}/tasks/{encode_path_param(id)}/",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TaskDetail,
                    parse_obj_as(
                        type_=TaskDetail,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def update_task(
        self,
        agent_id_: str,
        id_: str,
        *,
        id: typing.Optional[str] = OMIT,
        agent: typing.Optional[str] = OMIT,
        agent_id: typing.Optional[str] = OMIT,
        organization_id: typing.Optional[str] = OMIT,
        prompt: typing.Optional[str] = OMIT,
        output_schema: typing.Optional[typing.Any] = OMIT,
        status: typing.Optional[StatusEnum] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        error_message: typing.Optional[str] = OMIT,
        wait: typing.Optional[int] = OMIT,
        secrets: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        credits_cost: typing.Optional[str] = OMIT,
        webhook: typing.Optional[str] = OMIT,
        webhook_last_called_at: typing.Optional[dt.datetime] = OMIT,
        webhook_last_status_code: typing.Optional[int] = OMIT,
        webhook_last_error: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[TaskDetail]:
        """
        Replace Legacy Agent Task with the Gobii REST API endpoint PUT /agents/browser-use/{agentId}/tasks/{id}/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        agent_id_ : str

        id_ : str

        id : typing.Optional[str]

        agent : typing.Optional[str]

        agent_id : typing.Optional[str]
            ID of the browser-use agent to use for this task. If not specified, the task will be created for the authenticated user's agent.

        organization_id : typing.Optional[str]
            ID of the organization that owns the agent, if any.

        prompt : typing.Optional[str]

        output_schema : typing.Optional[typing.Any]
            Optional JSON schema to define structured output from the agent

        status : typing.Optional[StatusEnum]

        created_at : typing.Optional[dt.datetime]

        updated_at : typing.Optional[dt.datetime]

        error_message : typing.Optional[str]

        wait : typing.Optional[int]
            Number of seconds to wait for the task to complete before returning. Defaults to 0 (no wait). Providing a value will run the task synchronously.

        secrets : typing.Optional[typing.Dict[str, typing.Any]]
            Domain-specific secrets for the task. REQUIRED FORMAT: {'https://example.com': {'x_api_key': 'value', 'x_username': 'user'}}. Each domain can have multiple secrets. Secret keys will be available as placeholders in the prompt for the specified domains.

        credits_cost : typing.Optional[str]
            Number of task credits used during execution.

        webhook : typing.Optional[str]
            HTTP or HTTPS URL invoked when the task finishes.

        webhook_last_called_at : typing.Optional[dt.datetime]
            Timestamp of the last webhook invocation, if any.

        webhook_last_status_code : typing.Optional[int]
            HTTP status code of the last webhook invocation, if any.

        webhook_last_error : typing.Optional[str]
            Error message of the last webhook invocation, if any.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[TaskDetail]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"agents/browser-use/{encode_path_param(agent_id_)}/tasks/{encode_path_param(id_)}/",
            method="PUT",
            json={
                "id": id,
                "agent": agent,
                "agent_id": agent_id,
                "organization_id": organization_id,
                "prompt": prompt,
                "output_schema": output_schema,
                "status": status,
                "created_at": created_at,
                "updated_at": updated_at,
                "error_message": error_message,
                "wait": wait,
                "secrets": secrets,
                "credits_cost": credits_cost,
                "webhook": webhook,
                "webhook_last_called_at": webhook_last_called_at,
                "webhook_last_status_code": webhook_last_status_code,
                "webhook_last_error": webhook_last_error,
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
                    TaskDetail,
                    parse_obj_as(
                        type_=TaskDetail,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def delete_task(
        self, agent_id: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Delete Legacy Agent Task with the Gobii REST API endpoint DELETE /agents/browser-use/{agentId}/tasks/{id}/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        agent_id : str

        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"agents/browser-use/{encode_path_param(agent_id)}/tasks/{encode_path_param(id)}/",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def update_task_status_partial(
        self,
        agent_id_: str,
        id_: str,
        *,
        id: typing.Optional[str] = OMIT,
        agent: typing.Optional[str] = OMIT,
        agent_id: typing.Optional[str] = OMIT,
        organization_id: typing.Optional[str] = OMIT,
        prompt: typing.Optional[str] = OMIT,
        output_schema: typing.Optional[typing.Any] = OMIT,
        status: typing.Optional[StatusEnum] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        error_message: typing.Optional[str] = OMIT,
        wait: typing.Optional[int] = OMIT,
        secrets: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        credits_cost: typing.Optional[str] = OMIT,
        webhook: typing.Optional[str] = OMIT,
        webhook_last_called_at: typing.Optional[dt.datetime] = OMIT,
        webhook_last_status_code: typing.Optional[int] = OMIT,
        webhook_last_error: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[TaskDetail]:
        """
        Patch Legacy Agent Task with the Gobii REST API endpoint PATCH /agents/browser-use/{agentId}/tasks/{id}/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        agent_id_ : str

        id_ : str

        id : typing.Optional[str]

        agent : typing.Optional[str]

        agent_id : typing.Optional[str]
            ID of the browser-use agent to use for this task. If not specified, the task will be created for the authenticated user's agent.

        organization_id : typing.Optional[str]
            ID of the organization that owns the agent, if any.

        prompt : typing.Optional[str]

        output_schema : typing.Optional[typing.Any]
            Optional JSON schema to define structured output from the agent

        status : typing.Optional[StatusEnum]

        created_at : typing.Optional[dt.datetime]

        updated_at : typing.Optional[dt.datetime]

        error_message : typing.Optional[str]

        wait : typing.Optional[int]
            Number of seconds to wait for the task to complete before returning. Defaults to 0 (no wait). Providing a value will run the task synchronously.

        secrets : typing.Optional[typing.Dict[str, typing.Any]]
            Domain-specific secrets for the task. REQUIRED FORMAT: {'https://example.com': {'x_api_key': 'value', 'x_username': 'user'}}. Each domain can have multiple secrets. Secret keys will be available as placeholders in the prompt for the specified domains.

        credits_cost : typing.Optional[str]
            Number of task credits used during execution.

        webhook : typing.Optional[str]
            HTTP or HTTPS URL invoked when the task finishes.

        webhook_last_called_at : typing.Optional[dt.datetime]
            Timestamp of the last webhook invocation, if any.

        webhook_last_status_code : typing.Optional[int]
            HTTP status code of the last webhook invocation, if any.

        webhook_last_error : typing.Optional[str]
            Error message of the last webhook invocation, if any.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[TaskDetail]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"agents/browser-use/{encode_path_param(agent_id_)}/tasks/{encode_path_param(id_)}/",
            method="PATCH",
            json={
                "id": id,
                "agent": agent,
                "agent_id": agent_id,
                "organization_id": organization_id,
                "prompt": prompt,
                "output_schema": output_schema,
                "status": status,
                "created_at": created_at,
                "updated_at": updated_at,
                "error_message": error_message,
                "wait": wait,
                "secrets": secrets,
                "credits_cost": credits_cost,
                "webhook": webhook,
                "webhook_last_called_at": webhook_last_called_at,
                "webhook_last_status_code": webhook_last_status_code,
                "webhook_last_error": webhook_last_error,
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
                    TaskDetail,
                    parse_obj_as(
                        type_=TaskDetail,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def cancel_task(
        self, agent_id: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[CancelTaskResponse]:
        """
        Cancel Legacy Agent Task with the Gobii REST API endpoint POST /agents/browser-use/{agentId}/tasks/{id}/cancel/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        agent_id : str

        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CancelTaskResponse]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"agents/browser-use/{encode_path_param(agent_id)}/tasks/{encode_path_param(id)}/cancel/",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CancelTaskResponse,
                    parse_obj_as(
                        type_=CancelTaskResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        CancelTaskConflictResponse,
                        parse_obj_as(
                            type_=CancelTaskConflictResponse,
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

    async def get_task_result(
        self, agent_id: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[TaskDetail]:
        """
        Get Legacy Agent Task Result with the Gobii REST API endpoint GET /agents/browser-use/{agentId}/tasks/{id}/result/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        agent_id : str

        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[TaskDetail]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"agents/browser-use/{encode_path_param(agent_id)}/tasks/{encode_path_param(id)}/result/",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TaskDetail,
                    parse_obj_as(
                        type_=TaskDetail,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_agent(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[AgentDetail]:
        """
        Get Legacy Browser-Use Agent with the Gobii REST API endpoint GET /agents/browser-use/{id}/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        id : str
            A UUID string identifying this browser use agent.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AgentDetail]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"agents/browser-use/{encode_path_param(id)}/",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AgentDetail,
                    parse_obj_as(
                        type_=AgentDetail,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def update_agent(
        self,
        id_: str,
        *,
        name: str,
        id: typing.Optional[str] = OMIT,
        user_email: typing.Optional[str] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        listing_description: typing.Optional[str] = OMIT,
        mini_description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[AgentDetail]:
        """
        Replace Legacy Browser-Use Agent with the Gobii REST API endpoint PUT /agents/browser-use/{id}/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        id_ : str
            A UUID string identifying this browser use agent.

        name : str

        id : typing.Optional[str]

        user_email : typing.Optional[str]

        created_at : typing.Optional[dt.datetime]

        updated_at : typing.Optional[dt.datetime]

        listing_description : typing.Optional[str]
            Human-readable description of what the agent does.

        mini_description : typing.Optional[str]
            Human-readable brief description of what the agent does.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AgentDetail]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"agents/browser-use/{encode_path_param(id_)}/",
            method="PUT",
            json={
                "id": id,
                "user_email": user_email,
                "name": name,
                "created_at": created_at,
                "updated_at": updated_at,
                "listing_description": listing_description,
                "mini_description": mini_description,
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
                    AgentDetail,
                    parse_obj_as(
                        type_=AgentDetail,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def delete_agent(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Delete Legacy Browser-Use Agent with the Gobii REST API endpoint DELETE /agents/browser-use/{id}/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        id : str
            A UUID string identifying this browser use agent.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"agents/browser-use/{encode_path_param(id)}/",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def update_agent_status_partial(
        self,
        id_path_param: str,
        *,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[AgentDetail]:
        """
        Patch Legacy Browser-Use Agent with the Gobii REST API endpoint PATCH /agents/browser-use/{id}/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        id_path_param : str
            A UUID string identifying this browser use agent.

        name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AgentDetail]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"agents/browser-use/{encode_path_param(id_path_param)}/",
            method="PATCH",
            json={
                "name": name,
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
                    AgentDetail,
                    parse_obj_as(
                        type_=AgentDetail,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def list_all_tasks(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[TaskList]:
        """
        List Standalone Legacy Tasks with the Gobii REST API endpoint GET /tasks/browser-use/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[TaskList]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "tasks/browser-use/",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TaskList,
                    parse_obj_as(
                        type_=TaskList,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def assign_task2(
        self,
        *,
        id: typing.Optional[str] = OMIT,
        agent: typing.Optional[str] = OMIT,
        agent_id: typing.Optional[str] = OMIT,
        organization_id: typing.Optional[str] = OMIT,
        prompt: typing.Optional[str] = OMIT,
        output_schema: typing.Optional[typing.Any] = OMIT,
        status: typing.Optional[StatusEnum] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        error_message: typing.Optional[str] = OMIT,
        wait: typing.Optional[int] = OMIT,
        secrets: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        credits_cost: typing.Optional[str] = OMIT,
        webhook: typing.Optional[str] = OMIT,
        webhook_last_called_at: typing.Optional[dt.datetime] = OMIT,
        webhook_last_status_code: typing.Optional[int] = OMIT,
        webhook_last_error: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[TaskDetail]:
        """
        Create Standalone Legacy Task with the Gobii REST API endpoint POST /tasks/browser-use/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        id : typing.Optional[str]

        agent : typing.Optional[str]

        agent_id : typing.Optional[str]
            ID of the browser-use agent to use for this task. If not specified, the task will be created for the authenticated user's agent.

        organization_id : typing.Optional[str]
            ID of the organization that owns the agent, if any.

        prompt : typing.Optional[str]

        output_schema : typing.Optional[typing.Any]
            Optional JSON schema to define structured output from the agent

        status : typing.Optional[StatusEnum]

        created_at : typing.Optional[dt.datetime]

        updated_at : typing.Optional[dt.datetime]

        error_message : typing.Optional[str]

        wait : typing.Optional[int]
            Number of seconds to wait for the task to complete before returning. Defaults to 0 (no wait). Providing a value will run the task synchronously.

        secrets : typing.Optional[typing.Dict[str, typing.Any]]
            Domain-specific secrets for the task. REQUIRED FORMAT: {'https://example.com': {'x_api_key': 'value', 'x_username': 'user'}}. Each domain can have multiple secrets. Secret keys will be available as placeholders in the prompt for the specified domains.

        credits_cost : typing.Optional[str]
            Number of task credits used during execution.

        webhook : typing.Optional[str]
            HTTP or HTTPS URL invoked when the task finishes.

        webhook_last_called_at : typing.Optional[dt.datetime]
            Timestamp of the last webhook invocation, if any.

        webhook_last_status_code : typing.Optional[int]
            HTTP status code of the last webhook invocation, if any.

        webhook_last_error : typing.Optional[str]
            Error message of the last webhook invocation, if any.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[TaskDetail]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "tasks/browser-use/",
            method="POST",
            json={
                "id": id,
                "agent": agent,
                "agent_id": agent_id,
                "organization_id": organization_id,
                "prompt": prompt,
                "output_schema": output_schema,
                "status": status,
                "created_at": created_at,
                "updated_at": updated_at,
                "error_message": error_message,
                "wait": wait,
                "secrets": secrets,
                "credits_cost": credits_cost,
                "webhook": webhook,
                "webhook_last_called_at": webhook_last_called_at,
                "webhook_last_status_code": webhook_last_status_code,
                "webhook_last_error": webhook_last_error,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TaskDetail,
                    parse_obj_as(
                        type_=TaskDetail,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ValidationErrorResponse,
                        parse_obj_as(
                            type_=ValidationErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 402:
                raise PaymentRequiredError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InsufficientCreditsResponse,
                        parse_obj_as(
                            type_=InsufficientCreditsResponse,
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

    async def get_task2(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[TaskDetail]:
        """
        Get Standalone Legacy Task with the Gobii REST API endpoint GET /tasks/browser-use/{id}/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[TaskDetail]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"tasks/browser-use/{encode_path_param(id)}/",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TaskDetail,
                    parse_obj_as(
                        type_=TaskDetail,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def update_task2(
        self,
        id_: str,
        *,
        id: typing.Optional[str] = OMIT,
        agent: typing.Optional[str] = OMIT,
        agent_id: typing.Optional[str] = OMIT,
        organization_id: typing.Optional[str] = OMIT,
        prompt: typing.Optional[str] = OMIT,
        output_schema: typing.Optional[typing.Any] = OMIT,
        status: typing.Optional[StatusEnum] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        error_message: typing.Optional[str] = OMIT,
        wait: typing.Optional[int] = OMIT,
        secrets: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        credits_cost: typing.Optional[str] = OMIT,
        webhook: typing.Optional[str] = OMIT,
        webhook_last_called_at: typing.Optional[dt.datetime] = OMIT,
        webhook_last_status_code: typing.Optional[int] = OMIT,
        webhook_last_error: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[TaskDetail]:
        """
        Replace Standalone Legacy Task with the Gobii REST API endpoint PUT /tasks/browser-use/{id}/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        id_ : str

        id : typing.Optional[str]

        agent : typing.Optional[str]

        agent_id : typing.Optional[str]
            ID of the browser-use agent to use for this task. If not specified, the task will be created for the authenticated user's agent.

        organization_id : typing.Optional[str]
            ID of the organization that owns the agent, if any.

        prompt : typing.Optional[str]

        output_schema : typing.Optional[typing.Any]
            Optional JSON schema to define structured output from the agent

        status : typing.Optional[StatusEnum]

        created_at : typing.Optional[dt.datetime]

        updated_at : typing.Optional[dt.datetime]

        error_message : typing.Optional[str]

        wait : typing.Optional[int]
            Number of seconds to wait for the task to complete before returning. Defaults to 0 (no wait). Providing a value will run the task synchronously.

        secrets : typing.Optional[typing.Dict[str, typing.Any]]
            Domain-specific secrets for the task. REQUIRED FORMAT: {'https://example.com': {'x_api_key': 'value', 'x_username': 'user'}}. Each domain can have multiple secrets. Secret keys will be available as placeholders in the prompt for the specified domains.

        credits_cost : typing.Optional[str]
            Number of task credits used during execution.

        webhook : typing.Optional[str]
            HTTP or HTTPS URL invoked when the task finishes.

        webhook_last_called_at : typing.Optional[dt.datetime]
            Timestamp of the last webhook invocation, if any.

        webhook_last_status_code : typing.Optional[int]
            HTTP status code of the last webhook invocation, if any.

        webhook_last_error : typing.Optional[str]
            Error message of the last webhook invocation, if any.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[TaskDetail]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"tasks/browser-use/{encode_path_param(id_)}/",
            method="PUT",
            json={
                "id": id,
                "agent": agent,
                "agent_id": agent_id,
                "organization_id": organization_id,
                "prompt": prompt,
                "output_schema": output_schema,
                "status": status,
                "created_at": created_at,
                "updated_at": updated_at,
                "error_message": error_message,
                "wait": wait,
                "secrets": secrets,
                "credits_cost": credits_cost,
                "webhook": webhook,
                "webhook_last_called_at": webhook_last_called_at,
                "webhook_last_status_code": webhook_last_status_code,
                "webhook_last_error": webhook_last_error,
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
                    TaskDetail,
                    parse_obj_as(
                        type_=TaskDetail,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def delete_task2(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Delete Standalone Legacy Task with the Gobii REST API endpoint DELETE /tasks/browser-use/{id}/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"tasks/browser-use/{encode_path_param(id)}/",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def update_task_status_partial2(
        self,
        id_: str,
        *,
        id: typing.Optional[str] = OMIT,
        agent: typing.Optional[str] = OMIT,
        agent_id: typing.Optional[str] = OMIT,
        organization_id: typing.Optional[str] = OMIT,
        prompt: typing.Optional[str] = OMIT,
        output_schema: typing.Optional[typing.Any] = OMIT,
        status: typing.Optional[StatusEnum] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        error_message: typing.Optional[str] = OMIT,
        wait: typing.Optional[int] = OMIT,
        secrets: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        credits_cost: typing.Optional[str] = OMIT,
        webhook: typing.Optional[str] = OMIT,
        webhook_last_called_at: typing.Optional[dt.datetime] = OMIT,
        webhook_last_status_code: typing.Optional[int] = OMIT,
        webhook_last_error: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[TaskDetail]:
        """
        Patch Standalone Legacy Task with the Gobii REST API endpoint PATCH /tasks/browser-use/{id}/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        id_ : str

        id : typing.Optional[str]

        agent : typing.Optional[str]

        agent_id : typing.Optional[str]
            ID of the browser-use agent to use for this task. If not specified, the task will be created for the authenticated user's agent.

        organization_id : typing.Optional[str]
            ID of the organization that owns the agent, if any.

        prompt : typing.Optional[str]

        output_schema : typing.Optional[typing.Any]
            Optional JSON schema to define structured output from the agent

        status : typing.Optional[StatusEnum]

        created_at : typing.Optional[dt.datetime]

        updated_at : typing.Optional[dt.datetime]

        error_message : typing.Optional[str]

        wait : typing.Optional[int]
            Number of seconds to wait for the task to complete before returning. Defaults to 0 (no wait). Providing a value will run the task synchronously.

        secrets : typing.Optional[typing.Dict[str, typing.Any]]
            Domain-specific secrets for the task. REQUIRED FORMAT: {'https://example.com': {'x_api_key': 'value', 'x_username': 'user'}}. Each domain can have multiple secrets. Secret keys will be available as placeholders in the prompt for the specified domains.

        credits_cost : typing.Optional[str]
            Number of task credits used during execution.

        webhook : typing.Optional[str]
            HTTP or HTTPS URL invoked when the task finishes.

        webhook_last_called_at : typing.Optional[dt.datetime]
            Timestamp of the last webhook invocation, if any.

        webhook_last_status_code : typing.Optional[int]
            HTTP status code of the last webhook invocation, if any.

        webhook_last_error : typing.Optional[str]
            Error message of the last webhook invocation, if any.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[TaskDetail]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"tasks/browser-use/{encode_path_param(id_)}/",
            method="PATCH",
            json={
                "id": id,
                "agent": agent,
                "agent_id": agent_id,
                "organization_id": organization_id,
                "prompt": prompt,
                "output_schema": output_schema,
                "status": status,
                "created_at": created_at,
                "updated_at": updated_at,
                "error_message": error_message,
                "wait": wait,
                "secrets": secrets,
                "credits_cost": credits_cost,
                "webhook": webhook,
                "webhook_last_called_at": webhook_last_called_at,
                "webhook_last_status_code": webhook_last_status_code,
                "webhook_last_error": webhook_last_error,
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
                    TaskDetail,
                    parse_obj_as(
                        type_=TaskDetail,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def cancel_task2(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[CancelTaskResponse]:
        """
        Cancel Standalone Legacy Task with the Gobii REST API endpoint POST /tasks/browser-use/{id}/cancel/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CancelTaskResponse]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"tasks/browser-use/{encode_path_param(id)}/cancel/",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CancelTaskResponse,
                    parse_obj_as(
                        type_=CancelTaskResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        CancelTaskConflictResponse,
                        parse_obj_as(
                            type_=CancelTaskConflictResponse,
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

    async def get_task_result2(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[TaskDetail]:
        """
        Get Standalone Legacy Task Result with the Gobii REST API endpoint GET /tasks/browser-use/{id}/result/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[TaskDetail]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"tasks/browser-use/{encode_path_param(id)}/result/",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TaskDetail,
                    parse_obj_as(
                        type_=TaskDetail,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

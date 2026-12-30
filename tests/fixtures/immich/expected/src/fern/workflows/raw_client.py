

import datetime as dt
import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.datetime_utils import serialize_datetime
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..types.workflow_log_entry_dto import WorkflowLogEntryDto
from ..types.workflow_response_dto import WorkflowResponseDto
from ..types.workflow_result import WorkflowResult
from ..types.workflow_share_response_dto import WorkflowShareResponseDto
from ..types.workflow_step_dto import WorkflowStepDto
from ..types.workflow_trigger import WorkflowTrigger
from ..types.workflow_trigger_response_dto import WorkflowTriggerResponseDto
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawWorkflowsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def search_workflows(
        self,
        *,
        description: typing.Optional[str] = None,
        enabled: typing.Optional[bool] = None,
        id: typing.Optional[str] = None,
        logging: typing.Optional[bool] = None,
        name: typing.Optional[str] = None,
        trigger: typing.Optional[WorkflowTrigger] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[WorkflowResponseDto]]:
        """
        Retrieve a list of workflows available to the authenticated user.

        Parameters
        ----------
        description : typing.Optional[str]
            Workflow description

        enabled : typing.Optional[bool]
            Workflow enabled

        id : typing.Optional[str]
            Workflow ID

        logging : typing.Optional[bool]
            Workflow logs run results

        name : typing.Optional[str]
            Workflow name

        trigger : typing.Optional[WorkflowTrigger]
            Workflow trigger type

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[WorkflowResponseDto]]

        """
        _response = self._client_wrapper.httpx_client.request(
            "workflows",
            method="GET",
            params={
                "description": description,
                "enabled": enabled,
                "id": id,
                "logging": logging,
                "name": name,
                "trigger": trigger,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[WorkflowResponseDto],
                    parse_obj_as(
                        type_=typing.List[WorkflowResponseDto],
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

    def create_workflow(
        self,
        *,
        trigger: WorkflowTrigger,
        description: typing.Optional[str] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        logging: typing.Optional[bool] = OMIT,
        name: typing.Optional[str] = OMIT,
        steps: typing.Optional[typing.Sequence[WorkflowStepDto]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[WorkflowResponseDto]:
        """
        Create a new workflow, the workflow can also be created with empty filters and actions.

        Parameters
        ----------
        trigger : WorkflowTrigger
            Workflow trigger type

        description : typing.Optional[str]
            Workflow description

        enabled : typing.Optional[bool]
            Workflow enabled

        logging : typing.Optional[bool]
            Workflow logs run results

        name : typing.Optional[str]
            Workflow name

        steps : typing.Optional[typing.Sequence[WorkflowStepDto]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[WorkflowResponseDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            "workflows",
            method="POST",
            json={
                "description": description,
                "enabled": enabled,
                "logging": logging,
                "name": name,
                "steps": convert_and_respect_annotation_metadata(
                    object_=steps, annotation=typing.Sequence[WorkflowStepDto], direction="write"
                ),
                "trigger": trigger,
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
                    WorkflowResponseDto,
                    parse_obj_as(
                        type_=WorkflowResponseDto,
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

    def get_workflow_triggers(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[WorkflowTriggerResponseDto]]:
        """
        Retrieve a list of all available workflow triggers.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[WorkflowTriggerResponseDto]]

        """
        _response = self._client_wrapper.httpx_client.request(
            "workflows/triggers",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[WorkflowTriggerResponseDto],
                    parse_obj_as(
                        type_=typing.List[WorkflowTriggerResponseDto],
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

    def get_workflow(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[WorkflowResponseDto]:
        """
        Retrieve information about a specific workflow by its ID.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[WorkflowResponseDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"workflows/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    WorkflowResponseDto,
                    parse_obj_as(
                        type_=WorkflowResponseDto,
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

    def update_workflow(
        self,
        id: str,
        *,
        description: typing.Optional[str] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        logging: typing.Optional[bool] = OMIT,
        name: typing.Optional[str] = OMIT,
        steps: typing.Optional[typing.Sequence[WorkflowStepDto]] = OMIT,
        trigger: typing.Optional[WorkflowTrigger] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[WorkflowResponseDto]:
        """
        Update the information of a specific workflow by its ID. This endpoint can be used to update the workflow name, description, trigger type, filters and actions order, etc.

        Parameters
        ----------
        id : str

        description : typing.Optional[str]
            Workflow description

        enabled : typing.Optional[bool]
            Workflow enabled

        logging : typing.Optional[bool]
            Workflow logs run results

        name : typing.Optional[str]
            Workflow name

        steps : typing.Optional[typing.Sequence[WorkflowStepDto]]

        trigger : typing.Optional[WorkflowTrigger]
            Workflow trigger type

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[WorkflowResponseDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"workflows/{encode_path_param(id)}",
            method="PUT",
            json={
                "description": description,
                "enabled": enabled,
                "logging": logging,
                "name": name,
                "steps": convert_and_respect_annotation_metadata(
                    object_=steps, annotation=typing.Sequence[WorkflowStepDto], direction="write"
                ),
                "trigger": trigger,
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
                    WorkflowResponseDto,
                    parse_obj_as(
                        type_=WorkflowResponseDto,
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

    def delete_workflow(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Delete a workflow by its ID.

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
            f"workflows/{encode_path_param(id)}",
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

    def get_workflow_logs(
        self,
        id: str,
        *,
        before: typing.Optional[dt.datetime] = None,
        limit: typing.Optional[int] = None,
        result: typing.Optional[WorkflowResult] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[WorkflowLogEntryDto]]:
        """
        Retrieve logs of a workflows runs by ID

        Parameters
        ----------
        id : str

        before : typing.Optional[dt.datetime]
            Filter by runs before a date/time

        limit : typing.Optional[int]
            Maximum number of logs

        result : typing.Optional[WorkflowResult]
            Filter by run result

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[WorkflowLogEntryDto]]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"workflows/{encode_path_param(id)}/logs",
            method="GET",
            params={
                "before": serialize_datetime(before) if before is not None else None,
                "limit": limit,
                "result": result,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[WorkflowLogEntryDto],
                    parse_obj_as(
                        type_=typing.List[WorkflowLogEntryDto],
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

    def get_workflow_for_share(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[WorkflowShareResponseDto]:
        """
        Retrieve a workflow details without ids, default values, etc.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[WorkflowShareResponseDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"workflows/{encode_path_param(id)}/share",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    WorkflowShareResponseDto,
                    parse_obj_as(
                        type_=WorkflowShareResponseDto,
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


class AsyncRawWorkflowsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def search_workflows(
        self,
        *,
        description: typing.Optional[str] = None,
        enabled: typing.Optional[bool] = None,
        id: typing.Optional[str] = None,
        logging: typing.Optional[bool] = None,
        name: typing.Optional[str] = None,
        trigger: typing.Optional[WorkflowTrigger] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[WorkflowResponseDto]]:
        """
        Retrieve a list of workflows available to the authenticated user.

        Parameters
        ----------
        description : typing.Optional[str]
            Workflow description

        enabled : typing.Optional[bool]
            Workflow enabled

        id : typing.Optional[str]
            Workflow ID

        logging : typing.Optional[bool]
            Workflow logs run results

        name : typing.Optional[str]
            Workflow name

        trigger : typing.Optional[WorkflowTrigger]
            Workflow trigger type

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[WorkflowResponseDto]]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "workflows",
            method="GET",
            params={
                "description": description,
                "enabled": enabled,
                "id": id,
                "logging": logging,
                "name": name,
                "trigger": trigger,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[WorkflowResponseDto],
                    parse_obj_as(
                        type_=typing.List[WorkflowResponseDto],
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

    async def create_workflow(
        self,
        *,
        trigger: WorkflowTrigger,
        description: typing.Optional[str] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        logging: typing.Optional[bool] = OMIT,
        name: typing.Optional[str] = OMIT,
        steps: typing.Optional[typing.Sequence[WorkflowStepDto]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[WorkflowResponseDto]:
        """
        Create a new workflow, the workflow can also be created with empty filters and actions.

        Parameters
        ----------
        trigger : WorkflowTrigger
            Workflow trigger type

        description : typing.Optional[str]
            Workflow description

        enabled : typing.Optional[bool]
            Workflow enabled

        logging : typing.Optional[bool]
            Workflow logs run results

        name : typing.Optional[str]
            Workflow name

        steps : typing.Optional[typing.Sequence[WorkflowStepDto]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[WorkflowResponseDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "workflows",
            method="POST",
            json={
                "description": description,
                "enabled": enabled,
                "logging": logging,
                "name": name,
                "steps": convert_and_respect_annotation_metadata(
                    object_=steps, annotation=typing.Sequence[WorkflowStepDto], direction="write"
                ),
                "trigger": trigger,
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
                    WorkflowResponseDto,
                    parse_obj_as(
                        type_=WorkflowResponseDto,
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

    async def get_workflow_triggers(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[WorkflowTriggerResponseDto]]:
        """
        Retrieve a list of all available workflow triggers.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[WorkflowTriggerResponseDto]]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "workflows/triggers",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[WorkflowTriggerResponseDto],
                    parse_obj_as(
                        type_=typing.List[WorkflowTriggerResponseDto],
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

    async def get_workflow(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[WorkflowResponseDto]:
        """
        Retrieve information about a specific workflow by its ID.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[WorkflowResponseDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"workflows/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    WorkflowResponseDto,
                    parse_obj_as(
                        type_=WorkflowResponseDto,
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

    async def update_workflow(
        self,
        id: str,
        *,
        description: typing.Optional[str] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        logging: typing.Optional[bool] = OMIT,
        name: typing.Optional[str] = OMIT,
        steps: typing.Optional[typing.Sequence[WorkflowStepDto]] = OMIT,
        trigger: typing.Optional[WorkflowTrigger] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[WorkflowResponseDto]:
        """
        Update the information of a specific workflow by its ID. This endpoint can be used to update the workflow name, description, trigger type, filters and actions order, etc.

        Parameters
        ----------
        id : str

        description : typing.Optional[str]
            Workflow description

        enabled : typing.Optional[bool]
            Workflow enabled

        logging : typing.Optional[bool]
            Workflow logs run results

        name : typing.Optional[str]
            Workflow name

        steps : typing.Optional[typing.Sequence[WorkflowStepDto]]

        trigger : typing.Optional[WorkflowTrigger]
            Workflow trigger type

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[WorkflowResponseDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"workflows/{encode_path_param(id)}",
            method="PUT",
            json={
                "description": description,
                "enabled": enabled,
                "logging": logging,
                "name": name,
                "steps": convert_and_respect_annotation_metadata(
                    object_=steps, annotation=typing.Sequence[WorkflowStepDto], direction="write"
                ),
                "trigger": trigger,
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
                    WorkflowResponseDto,
                    parse_obj_as(
                        type_=WorkflowResponseDto,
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

    async def delete_workflow(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Delete a workflow by its ID.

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
            f"workflows/{encode_path_param(id)}",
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

    async def get_workflow_logs(
        self,
        id: str,
        *,
        before: typing.Optional[dt.datetime] = None,
        limit: typing.Optional[int] = None,
        result: typing.Optional[WorkflowResult] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[WorkflowLogEntryDto]]:
        """
        Retrieve logs of a workflows runs by ID

        Parameters
        ----------
        id : str

        before : typing.Optional[dt.datetime]
            Filter by runs before a date/time

        limit : typing.Optional[int]
            Maximum number of logs

        result : typing.Optional[WorkflowResult]
            Filter by run result

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[WorkflowLogEntryDto]]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"workflows/{encode_path_param(id)}/logs",
            method="GET",
            params={
                "before": serialize_datetime(before) if before is not None else None,
                "limit": limit,
                "result": result,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[WorkflowLogEntryDto],
                    parse_obj_as(
                        type_=typing.List[WorkflowLogEntryDto],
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

    async def get_workflow_for_share(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[WorkflowShareResponseDto]:
        """
        Retrieve a workflow details without ids, default values, etc.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[WorkflowShareResponseDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"workflows/{encode_path_param(id)}/share",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    WorkflowShareResponseDto,
                    parse_obj_as(
                        type_=WorkflowShareResponseDto,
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

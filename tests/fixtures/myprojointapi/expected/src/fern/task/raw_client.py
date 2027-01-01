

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
from ..errors.not_found_error import NotFoundError
from ..types.task import Task
from ..types.task_full import TaskFull
from ..types.task_status import TaskStatus
from ..types.task_tag import TaskTag
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawTaskClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def _754a62fd09fd0494c83c627d805f21ed(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[TaskFull]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[TaskFull]]
            List of tasks
        """
        _response = self._client_wrapper.httpx_client.request(
            "tasks",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[TaskFull],
                    parse_obj_as(
                        type_=typing.List[TaskFull],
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

    def eb95f995c9c045d5cacccbc59501c8c5(
        self,
        *,
        id: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        user_id: typing.Optional[int] = OMIT,
        executor_id: typing.Optional[int] = OMIT,
        responde_id: typing.Optional[int] = OMIT,
        status_id: typing.Optional[int] = OMIT,
        priority: typing.Optional[int] = OMIT,
        startline: typing.Optional[dt.datetime] = OMIT,
        deadline: typing.Optional[dt.datetime] = OMIT,
        labor_hours: typing.Optional[int] = OMIT,
        labor_hours_spent: typing.Optional[int] = OMIT,
        tags: typing.Optional[typing.Sequence[int]] = OMIT,
        prev_tasks: typing.Optional[typing.Sequence[int]] = OMIT,
        next_tasks: typing.Optional[typing.Sequence[int]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Task]:
        """
        Parameters
        ----------
        id : typing.Optional[int]

        name : typing.Optional[str]

        description : typing.Optional[str]

        user_id : typing.Optional[int]

        executor_id : typing.Optional[int]

        responde_id : typing.Optional[int]

        status_id : typing.Optional[int]

        priority : typing.Optional[int]

        startline : typing.Optional[dt.datetime]

        deadline : typing.Optional[dt.datetime]

        labor_hours : typing.Optional[int]

        labor_hours_spent : typing.Optional[int]

        tags : typing.Optional[typing.Sequence[int]]

        prev_tasks : typing.Optional[typing.Sequence[int]]

        next_tasks : typing.Optional[typing.Sequence[int]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Task]
            Task created successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            "tasks",
            method="POST",
            json={
                "id": id,
                "name": name,
                "description": description,
                "user_id": user_id,
                "executor_id": executor_id,
                "responde_id": responde_id,
                "status_id": status_id,
                "priority": priority,
                "startline": startline,
                "deadline": deadline,
                "labor_hours": labor_hours,
                "labor_hours_spent": labor_hours_spent,
                "tags": tags,
                "prev_tasks": prev_tasks,
                "next_tasks": next_tasks,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Task,
                    parse_obj_as(
                        type_=Task,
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

    def _0f816bf4f8eb89e28558c084116eb198(
        self,
        id_: int,
        *,
        id: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        user_id: typing.Optional[int] = OMIT,
        executor_id: typing.Optional[int] = OMIT,
        responde_id: typing.Optional[int] = OMIT,
        status_id: typing.Optional[int] = OMIT,
        priority: typing.Optional[int] = OMIT,
        startline: typing.Optional[dt.datetime] = OMIT,
        deadline: typing.Optional[dt.datetime] = OMIT,
        labor_hours: typing.Optional[int] = OMIT,
        labor_hours_spent: typing.Optional[int] = OMIT,
        tags: typing.Optional[typing.Sequence[int]] = OMIT,
        prev_tasks: typing.Optional[typing.Sequence[int]] = OMIT,
        next_tasks: typing.Optional[typing.Sequence[int]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Task]:
        """
        Parameters
        ----------
        id_ : int
            ID of the task to be updated

        id : typing.Optional[int]

        name : typing.Optional[str]

        description : typing.Optional[str]

        user_id : typing.Optional[int]

        executor_id : typing.Optional[int]

        responde_id : typing.Optional[int]

        status_id : typing.Optional[int]

        priority : typing.Optional[int]

        startline : typing.Optional[dt.datetime]

        deadline : typing.Optional[dt.datetime]

        labor_hours : typing.Optional[int]

        labor_hours_spent : typing.Optional[int]

        tags : typing.Optional[typing.Sequence[int]]

        prev_tasks : typing.Optional[typing.Sequence[int]]

        next_tasks : typing.Optional[typing.Sequence[int]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Task]
            Task updated successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            f"tasks/{encode_path_param(id_)}",
            method="PUT",
            json={
                "id": id,
                "name": name,
                "description": description,
                "user_id": user_id,
                "executor_id": executor_id,
                "responde_id": responde_id,
                "status_id": status_id,
                "priority": priority,
                "startline": startline,
                "deadline": deadline,
                "labor_hours": labor_hours,
                "labor_hours_spent": labor_hours_spent,
                "tags": tags,
                "prev_tasks": prev_tasks,
                "next_tasks": next_tasks,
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
                    Task,
                    parse_obj_as(
                        type_=Task,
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

    def _7eaddaf190b996a82ddaf2a749ca8411(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        id : int
            ID of the task to be deleted

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"tasks/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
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

    def _90387240b759c3a6274ba85b4c448f2a(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[TaskStatus]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[TaskStatus]]
            List of task statuses
        """
        _response = self._client_wrapper.httpx_client.request(
            "task-statuses",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[TaskStatus],
                    parse_obj_as(
                        type_=typing.List[TaskStatus],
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

    def _5aaf79f3e80f9c0ca300e2a2278a102a(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[TaskTag]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[TaskTag]]
            List of task tags
        """
        _response = self._client_wrapper.httpx_client.request(
            "task-tags",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[TaskTag],
                    parse_obj_as(
                        type_=typing.List[TaskTag],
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

    def _22ad5df5aaded73ed14012aabbcf5d6e(
        self,
        *,
        id: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        color: typing.Optional[str] = OMIT,
        user_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[TaskTag]:
        """
        Parameters
        ----------
        id : typing.Optional[int]

        name : typing.Optional[str]

        color : typing.Optional[str]

        user_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[TaskTag]
            Task tag created successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            "task-tags",
            method="POST",
            json={
                "id": id,
                "name": name,
                "color": color,
                "user_id": user_id,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TaskTag,
                    parse_obj_as(
                        type_=TaskTag,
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

    def d5a930f33976483a08a7bbb3d49f918c(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        id : int
            ID of the task tag to be deleted

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"task-tags/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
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


class AsyncRawTaskClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def _754a62fd09fd0494c83c627d805f21ed(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[TaskFull]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[TaskFull]]
            List of tasks
        """
        _response = await self._client_wrapper.httpx_client.request(
            "tasks",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[TaskFull],
                    parse_obj_as(
                        type_=typing.List[TaskFull],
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

    async def eb95f995c9c045d5cacccbc59501c8c5(
        self,
        *,
        id: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        user_id: typing.Optional[int] = OMIT,
        executor_id: typing.Optional[int] = OMIT,
        responde_id: typing.Optional[int] = OMIT,
        status_id: typing.Optional[int] = OMIT,
        priority: typing.Optional[int] = OMIT,
        startline: typing.Optional[dt.datetime] = OMIT,
        deadline: typing.Optional[dt.datetime] = OMIT,
        labor_hours: typing.Optional[int] = OMIT,
        labor_hours_spent: typing.Optional[int] = OMIT,
        tags: typing.Optional[typing.Sequence[int]] = OMIT,
        prev_tasks: typing.Optional[typing.Sequence[int]] = OMIT,
        next_tasks: typing.Optional[typing.Sequence[int]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Task]:
        """
        Parameters
        ----------
        id : typing.Optional[int]

        name : typing.Optional[str]

        description : typing.Optional[str]

        user_id : typing.Optional[int]

        executor_id : typing.Optional[int]

        responde_id : typing.Optional[int]

        status_id : typing.Optional[int]

        priority : typing.Optional[int]

        startline : typing.Optional[dt.datetime]

        deadline : typing.Optional[dt.datetime]

        labor_hours : typing.Optional[int]

        labor_hours_spent : typing.Optional[int]

        tags : typing.Optional[typing.Sequence[int]]

        prev_tasks : typing.Optional[typing.Sequence[int]]

        next_tasks : typing.Optional[typing.Sequence[int]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Task]
            Task created successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            "tasks",
            method="POST",
            json={
                "id": id,
                "name": name,
                "description": description,
                "user_id": user_id,
                "executor_id": executor_id,
                "responde_id": responde_id,
                "status_id": status_id,
                "priority": priority,
                "startline": startline,
                "deadline": deadline,
                "labor_hours": labor_hours,
                "labor_hours_spent": labor_hours_spent,
                "tags": tags,
                "prev_tasks": prev_tasks,
                "next_tasks": next_tasks,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Task,
                    parse_obj_as(
                        type_=Task,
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

    async def _0f816bf4f8eb89e28558c084116eb198(
        self,
        id_: int,
        *,
        id: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        user_id: typing.Optional[int] = OMIT,
        executor_id: typing.Optional[int] = OMIT,
        responde_id: typing.Optional[int] = OMIT,
        status_id: typing.Optional[int] = OMIT,
        priority: typing.Optional[int] = OMIT,
        startline: typing.Optional[dt.datetime] = OMIT,
        deadline: typing.Optional[dt.datetime] = OMIT,
        labor_hours: typing.Optional[int] = OMIT,
        labor_hours_spent: typing.Optional[int] = OMIT,
        tags: typing.Optional[typing.Sequence[int]] = OMIT,
        prev_tasks: typing.Optional[typing.Sequence[int]] = OMIT,
        next_tasks: typing.Optional[typing.Sequence[int]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Task]:
        """
        Parameters
        ----------
        id_ : int
            ID of the task to be updated

        id : typing.Optional[int]

        name : typing.Optional[str]

        description : typing.Optional[str]

        user_id : typing.Optional[int]

        executor_id : typing.Optional[int]

        responde_id : typing.Optional[int]

        status_id : typing.Optional[int]

        priority : typing.Optional[int]

        startline : typing.Optional[dt.datetime]

        deadline : typing.Optional[dt.datetime]

        labor_hours : typing.Optional[int]

        labor_hours_spent : typing.Optional[int]

        tags : typing.Optional[typing.Sequence[int]]

        prev_tasks : typing.Optional[typing.Sequence[int]]

        next_tasks : typing.Optional[typing.Sequence[int]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Task]
            Task updated successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"tasks/{encode_path_param(id_)}",
            method="PUT",
            json={
                "id": id,
                "name": name,
                "description": description,
                "user_id": user_id,
                "executor_id": executor_id,
                "responde_id": responde_id,
                "status_id": status_id,
                "priority": priority,
                "startline": startline,
                "deadline": deadline,
                "labor_hours": labor_hours,
                "labor_hours_spent": labor_hours_spent,
                "tags": tags,
                "prev_tasks": prev_tasks,
                "next_tasks": next_tasks,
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
                    Task,
                    parse_obj_as(
                        type_=Task,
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

    async def _7eaddaf190b996a82ddaf2a749ca8411(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        id : int
            ID of the task to be deleted

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"tasks/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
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

    async def _90387240b759c3a6274ba85b4c448f2a(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[TaskStatus]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[TaskStatus]]
            List of task statuses
        """
        _response = await self._client_wrapper.httpx_client.request(
            "task-statuses",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[TaskStatus],
                    parse_obj_as(
                        type_=typing.List[TaskStatus],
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

    async def _5aaf79f3e80f9c0ca300e2a2278a102a(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[TaskTag]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[TaskTag]]
            List of task tags
        """
        _response = await self._client_wrapper.httpx_client.request(
            "task-tags",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[TaskTag],
                    parse_obj_as(
                        type_=typing.List[TaskTag],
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

    async def _22ad5df5aaded73ed14012aabbcf5d6e(
        self,
        *,
        id: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        color: typing.Optional[str] = OMIT,
        user_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[TaskTag]:
        """
        Parameters
        ----------
        id : typing.Optional[int]

        name : typing.Optional[str]

        color : typing.Optional[str]

        user_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[TaskTag]
            Task tag created successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            "task-tags",
            method="POST",
            json={
                "id": id,
                "name": name,
                "color": color,
                "user_id": user_id,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TaskTag,
                    parse_obj_as(
                        type_=TaskTag,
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

    async def d5a930f33976483a08a7bbb3d49f918c(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        id : int
            ID of the task tag to be deleted

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"task-tags/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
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

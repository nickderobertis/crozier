

import contextlib
import typing
from json.decoder import JSONDecodeError
from logging import error, warning

from .core.api_error import ApiError
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.http_response import AsyncHttpResponse, HttpResponse
from .core.http_sse._api import EventSource
from .core.jsonable_encoder import encode_path_param
from .core.parse_error import ParsingError
from .core.pydantic_utilities import parse_obj_as, parse_sse_obj
from .core.request_options import RequestOptions
from .core.serialization import convert_and_respect_annotation_metadata
from .errors.bad_request_error import BadRequestError
from .errors.not_found_error import NotFoundError
from .types.app_log_request_level import AppLogRequestLevel
from .types.app_permission_modes_response_item import AppPermissionModesResponseItem
from .types.assistant_message import AssistantMessage
from .types.auth import Auth
from .types.bad_request_error_body import BadRequestErrorBody
from .types.command import Command
from .types.completion_list import CompletionList
from .types.config import Config
from .types.config_agent import ConfigAgent
from .types.config_autoupdate import ConfigAutoupdate
from .types.config_command_value import ConfigCommandValue
from .types.config_compaction import ConfigCompaction
from .types.config_enterprise import ConfigEnterprise
from .types.config_experimental import ConfigExperimental
from .types.config_formatter import ConfigFormatter
from .types.config_lsp import ConfigLsp
from .types.config_mcp_value import ConfigMcpValue
from .types.config_mode import ConfigMode
from .types.config_models_response import ConfigModelsResponse
from .types.config_providers_response import ConfigProvidersResponse
from .types.config_share import ConfigShare
from .types.config_tui import ConfigTui
from .types.config_watcher import ConfigWatcher
from .types.event import Event
from .types.file import File
from .types.file_content import FileContent
from .types.file_diff import FileDiff
from .types.file_node import FileNode
from .types.file_write_response import FileWriteResponse
from .types.find_files_request_dirs import FindFilesRequestDirs
from .types.find_files_request_type import FindFilesRequestType
from .types.find_text_response_item import FindTextResponseItem
from .types.formatter_status import FormatterStatus
from .types.git_commit import GitCommit
from .types.git_commit_result import GitCommitResult
from .types.git_delete_untracked_response import GitDeleteUntrackedResponse
from .types.git_diff_response import GitDiffResponse
from .types.git_discard_response import GitDiscardResponse
from .types.git_show_response import GitShowResponse
from .types.git_stage_all_response import GitStageAllResponse
from .types.git_stage_response import GitStageResponse
from .types.git_status import GitStatus
from .types.git_unstage_all_response import GitUnstageAllResponse
from .types.git_unstage_response import GitUnstageResponse
from .types.global_event import GlobalEvent
from .types.global_health_response import GlobalHealthResponse
from .types.keybinds_config import KeybindsConfig
from .types.layout_config import LayoutConfig
from .types.log_level import LogLevel
from .types.lsp_document_change_response import LspDocumentChangeResponse
from .types.lsp_document_close_response import LspDocumentCloseResponse
from .types.lsp_document_open_response import LspDocumentOpenResponse
from .types.lsp_document_save_response import LspDocumentSaveResponse
from .types.lsp_status import LspStatus
from .types.mcp_add_request_config import McpAddRequestConfig
from .types.mcp_auth_remove_response import McpAuthRemoveResponse
from .types.mcp_auth_start_response import McpAuthStartResponse
from .types.mcp_resource import McpResource
from .types.mcp_status import McpStatus
from .types.model import Model
from .types.not_found_error_body import NotFoundErrorBody
from .types.part import Part
from .types.path import Path
from .types.permission_config import PermissionConfig
from .types.permission_reply_request_reply import PermissionReplyRequestReply
from .types.permission_request import PermissionRequest
from .types.permission_respond_request_response import PermissionRespondRequestResponse
from .types.permission_ruleset import PermissionRuleset
from .types.plan_approve_request_permission_mode import PlanApproveRequestPermissionMode
from .types.plan_request import PlanRequest
from .types.project import Project
from .types.project_update_request_icon import ProjectUpdateRequestIcon
from .types.provider_auth_response_value_item import ProviderAuthResponseValueItem
from .types.provider_config import ProviderConfig
from .types.provider_list_response import ProviderListResponse
from .types.pty import Pty
from .types.pty_update_request_size import PtyUpdateRequestSize
from .types.question_answer import QuestionAnswer
from .types.question_request import QuestionRequest
from .types.server_config import ServerConfig
from .types.session import Session
from .types.session_command_request_permission_mode import SessionCommandRequestPermissionMode
from .types.session_command_response import SessionCommandResponse
from .types.session_message_response import SessionMessageResponse
from .types.session_messages_response_item import SessionMessagesResponseItem
from .types.session_prompt_async_request_model import SessionPromptAsyncRequestModel
from .types.session_prompt_async_request_parts_item import SessionPromptAsyncRequestPartsItem
from .types.session_prompt_async_request_permission_mode import SessionPromptAsyncRequestPermissionMode
from .types.session_prompt_request_model import SessionPromptRequestModel
from .types.session_prompt_request_parts_item import SessionPromptRequestPartsItem
from .types.session_prompt_request_permission_mode import SessionPromptRequestPermissionMode
from .types.session_prompt_response import SessionPromptResponse
from .types.session_shell_request_model import SessionShellRequestModel
from .types.session_shell_request_permission_mode import SessionShellRequestPermissionMode
from .types.session_status import SessionStatus
from .types.session_update_request_time import SessionUpdateRequestTime
from .types.symbol import Symbol
from .types.todo import Todo
from .types.vcs_info import VcsInfo
from .types.worktree import Worktree
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawFernApi:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def global_health(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GlobalHealthResponse]:
        """
        Get health information about the OpenCode server.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GlobalHealthResponse]
            Health information
        """
        _response = self._client_wrapper.httpx_client.request(
            "global/health",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GlobalHealthResponse,
                    parse_obj_as(
                        type_=GlobalHealthResponse,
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

    @contextlib.contextmanager
    def global_event(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[HttpResponse[typing.Iterator[GlobalEvent]]]:
        """
        Subscribe to global events from the OpenCode system using server-sent events.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.Iterator[HttpResponse[typing.Iterator[GlobalEvent]]]
            Event stream
        """
        with self._client_wrapper.httpx_client.stream(
            "global/event",
            method="GET",
            request_options=request_options,
        ) as _response:

            def _stream() -> HttpResponse[typing.Iterator[GlobalEvent]]:
                try:
                    if 200 <= _response.status_code < 300:

                        def _iter():
                            _event_source = EventSource(_response)
                            for _sse in _event_source.iter_sse():
                                if _sse.data == None:
                                    return
                                if len(_sse.data) == 0:
                                    continue
                                try:
                                    yield typing.cast(
                                        GlobalEvent,
                                        parse_sse_obj(
                                            sse=_sse,
                                            type_=GlobalEvent,
                                        ),
                                    )
                                except JSONDecodeError as e:
                                    warning(f"Skipping SSE event with invalid JSON: {e}, sse: {_sse!r}")
                                except (TypeError, ValueError, KeyError, AttributeError) as e:
                                    warning(
                                        f"Skipping SSE event due to model construction error: {type(e).__name__}: {e}, sse: {_sse!r}"
                                    )
                                except Exception as e:
                                    error(
                                        f"Unexpected error processing SSE event: {type(e).__name__}: {e}, sse: {_sse!r}"
                                    )
                            return

                        return HttpResponse(response=_response, data=_iter())
                    _response.read()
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

    def global_dispose(self, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[bool]:
        """
        Clean up and dispose all OpenCode instances, releasing all resources.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[bool]
            Global disposed
        """
        _response = self._client_wrapper.httpx_client.request(
            "global/dispose",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    bool,
                    parse_obj_as(
                        type_=bool,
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

    def project_list(
        self, *, directory: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[Project]]:
        """
        Get a list of projects that have been opened with OpenCode.

        Parameters
        ----------
        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[Project]]
            List of projects
        """
        _response = self._client_wrapper.httpx_client.request(
            "project",
            method="GET",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Project],
                    parse_obj_as(
                        type_=typing.List[Project],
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

    def project_current(
        self, *, directory: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Project]:
        """
        Retrieve the currently active project that OpenCode is working with.

        Parameters
        ----------
        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Project]
            Current project information
        """
        _response = self._client_wrapper.httpx_client.request(
            "project/current",
            method="GET",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Project,
                    parse_obj_as(
                        type_=Project,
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

    def project_update(
        self,
        project_id: str,
        *,
        directory: typing.Optional[str] = None,
        name: typing.Optional[str] = OMIT,
        icon: typing.Optional[ProjectUpdateRequestIcon] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Project]:
        """
        Update project properties such as name, icon and color.

        Parameters
        ----------
        project_id : str

        directory : typing.Optional[str]

        name : typing.Optional[str]

        icon : typing.Optional[ProjectUpdateRequestIcon]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Project]
            Updated project information
        """
        _response = self._client_wrapper.httpx_client.request(
            f"project/{encode_path_param(project_id)}",
            method="PATCH",
            params={
                "directory": directory,
            },
            json={
                "name": name,
                "icon": convert_and_respect_annotation_metadata(
                    object_=icon, annotation=ProjectUpdateRequestIcon, direction="write"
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
                    Project,
                    parse_obj_as(
                        type_=Project,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    def pty_list(
        self, *, directory: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[Pty]]:
        """
        Get a list of all active pseudo-terminal (PTY) sessions managed by OpenCode.

        Parameters
        ----------
        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[Pty]]
            List of sessions
        """
        _response = self._client_wrapper.httpx_client.request(
            "pty",
            method="GET",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Pty],
                    parse_obj_as(
                        type_=typing.List[Pty],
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

    def pty_create(
        self,
        *,
        directory: typing.Optional[str] = None,
        command: typing.Optional[str] = OMIT,
        args: typing.Optional[typing.Sequence[str]] = OMIT,
        cwd: typing.Optional[str] = OMIT,
        title: typing.Optional[str] = OMIT,
        env: typing.Optional[typing.Dict[str, str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Pty]:
        """
        Create a new pseudo-terminal (PTY) session for running shell commands and processes.

        Parameters
        ----------
        directory : typing.Optional[str]

        command : typing.Optional[str]

        args : typing.Optional[typing.Sequence[str]]

        cwd : typing.Optional[str]

        title : typing.Optional[str]

        env : typing.Optional[typing.Dict[str, str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Pty]
            Created session
        """
        _response = self._client_wrapper.httpx_client.request(
            "pty",
            method="POST",
            params={
                "directory": directory,
            },
            json={
                "command": command,
                "args": args,
                "cwd": cwd,
                "title": title,
                "env": env,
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
                    Pty,
                    parse_obj_as(
                        type_=Pty,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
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

    def pty_get(
        self,
        pty_id: str,
        *,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Pty]:
        """
        Retrieve detailed information about a specific pseudo-terminal (PTY) session.

        Parameters
        ----------
        pty_id : str

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Pty]
            Session info
        """
        _response = self._client_wrapper.httpx_client.request(
            f"pty/{encode_path_param(pty_id)}",
            method="GET",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Pty,
                    parse_obj_as(
                        type_=Pty,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    def pty_update(
        self,
        pty_id: str,
        *,
        directory: typing.Optional[str] = None,
        title: typing.Optional[str] = OMIT,
        size: typing.Optional[PtyUpdateRequestSize] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Pty]:
        """
        Update properties of an existing pseudo-terminal (PTY) session.

        Parameters
        ----------
        pty_id : str

        directory : typing.Optional[str]

        title : typing.Optional[str]

        size : typing.Optional[PtyUpdateRequestSize]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Pty]
            Updated session
        """
        _response = self._client_wrapper.httpx_client.request(
            f"pty/{encode_path_param(pty_id)}",
            method="PUT",
            params={
                "directory": directory,
            },
            json={
                "title": title,
                "size": convert_and_respect_annotation_metadata(
                    object_=size, annotation=PtyUpdateRequestSize, direction="write"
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
                    Pty,
                    parse_obj_as(
                        type_=Pty,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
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

    def pty_remove(
        self,
        pty_id: str,
        *,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[bool]:
        """
        Remove and terminate a specific pseudo-terminal (PTY) session.

        Parameters
        ----------
        pty_id : str

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[bool]
            Session removed
        """
        _response = self._client_wrapper.httpx_client.request(
            f"pty/{encode_path_param(pty_id)}",
            method="DELETE",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    bool,
                    parse_obj_as(
                        type_=bool,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    def pty_connect(
        self,
        pty_id: str,
        *,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[bool]:
        """
        Establish a WebSocket connection to interact with a pseudo-terminal (PTY) session in real-time.

        Parameters
        ----------
        pty_id : str

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[bool]
            Connected session
        """
        _response = self._client_wrapper.httpx_client.request(
            f"pty/{encode_path_param(pty_id)}/connect",
            method="GET",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    bool,
                    parse_obj_as(
                        type_=bool,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    def config_get(
        self, *, directory: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Config]:
        """
        Retrieve the current OpenCode configuration settings and preferences.

        Parameters
        ----------
        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Config]
            Get config info
        """
        _response = self._client_wrapper.httpx_client.request(
            "config",
            method="GET",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Config,
                    parse_obj_as(
                        type_=Config,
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

    def config_update(
        self,
        *,
        directory: typing.Optional[str] = None,
        schema: typing.Optional[str] = OMIT,
        theme: typing.Optional[str] = OMIT,
        keybinds: typing.Optional[KeybindsConfig] = OMIT,
        log_level: typing.Optional[LogLevel] = OMIT,
        tui: typing.Optional[ConfigTui] = OMIT,
        server: typing.Optional[ServerConfig] = OMIT,
        command: typing.Optional[typing.Dict[str, ConfigCommandValue]] = OMIT,
        watcher: typing.Optional[ConfigWatcher] = OMIT,
        plugin: typing.Optional[typing.Sequence[str]] = OMIT,
        snapshot: typing.Optional[bool] = OMIT,
        share: typing.Optional[ConfigShare] = OMIT,
        autoshare: typing.Optional[bool] = OMIT,
        autoupdate: typing.Optional[ConfigAutoupdate] = OMIT,
        disabled_providers: typing.Optional[typing.Sequence[str]] = OMIT,
        enabled_providers: typing.Optional[typing.Sequence[str]] = OMIT,
        model: typing.Optional[str] = OMIT,
        small_model: typing.Optional[str] = OMIT,
        default_agent: typing.Optional[str] = OMIT,
        username: typing.Optional[str] = OMIT,
        mode: typing.Optional[ConfigMode] = OMIT,
        agent: typing.Optional[ConfigAgent] = OMIT,
        provider: typing.Optional[typing.Dict[str, ProviderConfig]] = OMIT,
        mcp: typing.Optional[typing.Dict[str, ConfigMcpValue]] = OMIT,
        formatter: typing.Optional[ConfigFormatter] = OMIT,
        lsp: typing.Optional[ConfigLsp] = OMIT,
        instructions: typing.Optional[typing.Sequence[str]] = OMIT,
        layout: typing.Optional[LayoutConfig] = OMIT,
        permission: typing.Optional[PermissionConfig] = OMIT,
        tools: typing.Optional[typing.Dict[str, bool]] = OMIT,
        enterprise: typing.Optional[ConfigEnterprise] = OMIT,
        compaction: typing.Optional[ConfigCompaction] = OMIT,
        experimental: typing.Optional[ConfigExperimental] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Config]:
        """
        Update OpenCode configuration settings and preferences.

        Parameters
        ----------
        directory : typing.Optional[str]

        schema : typing.Optional[str]
            JSON schema reference for configuration validation

        theme : typing.Optional[str]
            Theme name to use for the interface

        keybinds : typing.Optional[KeybindsConfig]

        log_level : typing.Optional[LogLevel]

        tui : typing.Optional[ConfigTui]
            TUI specific settings

        server : typing.Optional[ServerConfig]

        command : typing.Optional[typing.Dict[str, ConfigCommandValue]]
            Command configuration, see https://claudius.to/docs/commands

        watcher : typing.Optional[ConfigWatcher]

        plugin : typing.Optional[typing.Sequence[str]]

        snapshot : typing.Optional[bool]

        share : typing.Optional[ConfigShare]
            Control sharing behavior:'manual' allows manual sharing via commands, 'auto' enables automatic sharing, 'disabled' disables all sharing

        autoshare : typing.Optional[bool]
            @deprecated Use 'share' field instead. Share newly created sessions automatically

        autoupdate : typing.Optional[ConfigAutoupdate]
            Automatically update to the latest version. Set to true to auto-update, false to disable, or 'notify' to show update notifications

        disabled_providers : typing.Optional[typing.Sequence[str]]
            Disable providers that are loaded automatically

        enabled_providers : typing.Optional[typing.Sequence[str]]
            When set, ONLY these providers will be enabled. All other providers will be ignored

        model : typing.Optional[str]
            Model to use in the format of provider/model, eg anthropic/claude-2

        small_model : typing.Optional[str]
            Small model to use for tasks like title generation in the format of provider/model

        default_agent : typing.Optional[str]
            Default agent to use when none is specified. Must be a primary agent. Falls back to 'build' if not set or if the specified agent is invalid.

        username : typing.Optional[str]
            Custom username to display in conversations instead of system username

        mode : typing.Optional[ConfigMode]
            @deprecated Use `agent` field instead.

        agent : typing.Optional[ConfigAgent]
            Agent configuration, see https://claudius.to/docs/agent

        provider : typing.Optional[typing.Dict[str, ProviderConfig]]
            Custom provider configurations and model overrides

        mcp : typing.Optional[typing.Dict[str, ConfigMcpValue]]
            MCP (Model Context Protocol) server configurations

        formatter : typing.Optional[ConfigFormatter]

        lsp : typing.Optional[ConfigLsp]

        instructions : typing.Optional[typing.Sequence[str]]
            Additional instruction files or patterns to include

        layout : typing.Optional[LayoutConfig]

        permission : typing.Optional[PermissionConfig]

        tools : typing.Optional[typing.Dict[str, bool]]

        enterprise : typing.Optional[ConfigEnterprise]

        compaction : typing.Optional[ConfigCompaction]

        experimental : typing.Optional[ConfigExperimental]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Config]
            Successfully updated config
        """
        _response = self._client_wrapper.httpx_client.request(
            "config",
            method="PATCH",
            params={
                "directory": directory,
            },
            json={
                "$schema": schema,
                "theme": theme,
                "keybinds": convert_and_respect_annotation_metadata(
                    object_=keybinds, annotation=KeybindsConfig, direction="write"
                ),
                "logLevel": log_level,
                "tui": convert_and_respect_annotation_metadata(object_=tui, annotation=ConfigTui, direction="write"),
                "server": convert_and_respect_annotation_metadata(
                    object_=server, annotation=ServerConfig, direction="write"
                ),
                "command": convert_and_respect_annotation_metadata(
                    object_=command, annotation=typing.Dict[str, ConfigCommandValue], direction="write"
                ),
                "watcher": convert_and_respect_annotation_metadata(
                    object_=watcher, annotation=ConfigWatcher, direction="write"
                ),
                "plugin": plugin,
                "snapshot": snapshot,
                "share": share,
                "autoshare": autoshare,
                "autoupdate": convert_and_respect_annotation_metadata(
                    object_=autoupdate, annotation=ConfigAutoupdate, direction="write"
                ),
                "disabled_providers": disabled_providers,
                "enabled_providers": enabled_providers,
                "model": model,
                "small_model": small_model,
                "default_agent": default_agent,
                "username": username,
                "mode": convert_and_respect_annotation_metadata(object_=mode, annotation=ConfigMode, direction="write"),
                "agent": convert_and_respect_annotation_metadata(
                    object_=agent, annotation=ConfigAgent, direction="write"
                ),
                "provider": convert_and_respect_annotation_metadata(
                    object_=provider, annotation=typing.Dict[str, ProviderConfig], direction="write"
                ),
                "mcp": convert_and_respect_annotation_metadata(
                    object_=mcp, annotation=typing.Dict[str, ConfigMcpValue], direction="write"
                ),
                "formatter": convert_and_respect_annotation_metadata(
                    object_=formatter, annotation=ConfigFormatter, direction="write"
                ),
                "lsp": convert_and_respect_annotation_metadata(object_=lsp, annotation=ConfigLsp, direction="write"),
                "instructions": instructions,
                "layout": layout,
                "permission": convert_and_respect_annotation_metadata(
                    object_=permission, annotation=PermissionConfig, direction="write"
                ),
                "tools": tools,
                "enterprise": convert_and_respect_annotation_metadata(
                    object_=enterprise, annotation=ConfigEnterprise, direction="write"
                ),
                "compaction": convert_and_respect_annotation_metadata(
                    object_=compaction, annotation=ConfigCompaction, direction="write"
                ),
                "experimental": convert_and_respect_annotation_metadata(
                    object_=experimental, annotation=ConfigExperimental, direction="write"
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
                    Config,
                    parse_obj_as(
                        type_=Config,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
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

    def instance_dispose(
        self, *, directory: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[bool]:
        """
        Clean up and dispose the current OpenCode instance, releasing all resources.

        Parameters
        ----------
        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[bool]
            Instance disposed
        """
        _response = self._client_wrapper.httpx_client.request(
            "instance/dispose",
            method="POST",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    bool,
                    parse_obj_as(
                        type_=bool,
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

    def path_get(
        self, *, directory: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Path]:
        """
        Retrieve the current working directory and related path information for the OpenCode instance.

        Parameters
        ----------
        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Path]
            Path
        """
        _response = self._client_wrapper.httpx_client.request(
            "path",
            method="GET",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Path,
                    parse_obj_as(
                        type_=Path,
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

    def worktree_list(
        self, *, directory: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[str]]:
        """
        List all sandbox worktrees for the current project.

        Parameters
        ----------
        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[str]]
            List of worktree directories
        """
        _response = self._client_wrapper.httpx_client.request(
            "experimental/worktree",
            method="GET",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[str],
                    parse_obj_as(
                        type_=typing.List[str],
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

    def worktree_create(
        self,
        *,
        directory: typing.Optional[str] = None,
        name: typing.Optional[str] = OMIT,
        start_command: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Worktree]:
        """
        Create a new git worktree for the current project.

        Parameters
        ----------
        directory : typing.Optional[str]

        name : typing.Optional[str]

        start_command : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Worktree]
            Worktree created
        """
        _response = self._client_wrapper.httpx_client.request(
            "experimental/worktree",
            method="POST",
            params={
                "directory": directory,
            },
            json={
                "name": name,
                "startCommand": start_command,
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
                    Worktree,
                    parse_obj_as(
                        type_=Worktree,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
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

    def worktree_remove(
        self,
        *,
        worktree_remove_input_directory: str,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[bool]:
        """
        Remove a git worktree and delete its branch.

        Parameters
        ----------
        worktree_remove_input_directory : str

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[bool]
            Worktree removed
        """
        _response = self._client_wrapper.httpx_client.request(
            "experimental/worktree",
            method="DELETE",
            params={
                "directory": directory,
            },
            json={
                "directory": worktree_remove_input_directory,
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
                    bool,
                    parse_obj_as(
                        type_=bool,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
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

    def worktree_reset(
        self,
        *,
        worktree_reset_input_directory: str,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[bool]:
        """
        Reset a worktree branch to the primary default branch.

        Parameters
        ----------
        worktree_reset_input_directory : str

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[bool]
            Worktree reset
        """
        _response = self._client_wrapper.httpx_client.request(
            "experimental/worktree/reset",
            method="POST",
            params={
                "directory": directory,
            },
            json={
                "directory": worktree_reset_input_directory,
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
                    bool,
                    parse_obj_as(
                        type_=bool,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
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

    def vcs_get(
        self, *, directory: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[VcsInfo]:
        """
        Retrieve version control system (VCS) information for the current project, such as git branch.

        Parameters
        ----------
        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[VcsInfo]
            VCS info
        """
        _response = self._client_wrapper.httpx_client.request(
            "vcs",
            method="GET",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    VcsInfo,
                    parse_obj_as(
                        type_=VcsInfo,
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

    def session_list(
        self,
        *,
        directory: typing.Optional[str] = None,
        start: typing.Optional[float] = None,
        search: typing.Optional[str] = None,
        limit: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[Session]]:
        """
        Get a list of all OpenCode sessions, sorted by most recently updated.

        Parameters
        ----------
        directory : typing.Optional[str]

        start : typing.Optional[float]
            Filter sessions updated on or after this timestamp (milliseconds since epoch)

        search : typing.Optional[str]
            Filter sessions by title (case-insensitive)

        limit : typing.Optional[float]
            Maximum number of sessions to return

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[Session]]
            List of sessions
        """
        _response = self._client_wrapper.httpx_client.request(
            "session",
            method="GET",
            params={
                "directory": directory,
                "start": start,
                "search": search,
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Session],
                    parse_obj_as(
                        type_=typing.List[Session],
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

    def session_create(
        self,
        *,
        directory: typing.Optional[str] = None,
        parent_id: typing.Optional[str] = OMIT,
        title: typing.Optional[str] = OMIT,
        permission: typing.Optional[PermissionRuleset] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Session]:
        """
        Create a new OpenCode session for interacting with AI assistants and managing conversations.

        Parameters
        ----------
        directory : typing.Optional[str]

        parent_id : typing.Optional[str]

        title : typing.Optional[str]

        permission : typing.Optional[PermissionRuleset]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Session]
            Successfully created session
        """
        _response = self._client_wrapper.httpx_client.request(
            "session",
            method="POST",
            params={
                "directory": directory,
            },
            json={
                "parentID": parent_id,
                "title": title,
                "permission": convert_and_respect_annotation_metadata(
                    object_=permission, annotation=PermissionRuleset, direction="write"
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
                    Session,
                    parse_obj_as(
                        type_=Session,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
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

    def session_status(
        self, *, directory: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Dict[str, SessionStatus]]:
        """
        Retrieve the current status of all sessions, including active, idle, and completed states.

        Parameters
        ----------
        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Dict[str, SessionStatus]]
            Get session status
        """
        _response = self._client_wrapper.httpx_client.request(
            "session/status",
            method="GET",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Dict[str, SessionStatus],
                    parse_obj_as(
                        type_=typing.Dict[str, SessionStatus],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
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

    def session_delete(
        self,
        session_id: str,
        *,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[bool]:
        """
        Delete a session and permanently remove all associated data, including messages and history.

        Parameters
        ----------
        session_id : str

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[bool]
            Successfully deleted session
        """
        _response = self._client_wrapper.httpx_client.request(
            f"session/{encode_path_param(session_id)}",
            method="DELETE",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    bool,
                    parse_obj_as(
                        type_=bool,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    def session_update(
        self,
        session_id: str,
        *,
        directory: typing.Optional[str] = None,
        title: typing.Optional[str] = OMIT,
        time: typing.Optional[SessionUpdateRequestTime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Session]:
        """
        Update properties of an existing session, such as title or other metadata.

        Parameters
        ----------
        session_id : str

        directory : typing.Optional[str]

        title : typing.Optional[str]

        time : typing.Optional[SessionUpdateRequestTime]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Session]
            Successfully updated session
        """
        _response = self._client_wrapper.httpx_client.request(
            f"session/{encode_path_param(session_id)}",
            method="PATCH",
            params={
                "directory": directory,
            },
            json={
                "title": title,
                "time": convert_and_respect_annotation_metadata(
                    object_=time, annotation=SessionUpdateRequestTime, direction="write"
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
                    Session,
                    parse_obj_as(
                        type_=Session,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    def session_todo(
        self,
        session_id: str,
        *,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[Todo]]:
        """
        Retrieve the todo list associated with a specific session, showing tasks and action items.

        Parameters
        ----------
        session_id : str
            Session ID

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[Todo]]
            Todo list
        """
        _response = self._client_wrapper.httpx_client.request(
            f"session/{encode_path_param(session_id)}/todo",
            method="GET",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Todo],
                    parse_obj_as(
                        type_=typing.List[Todo],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    def session_init(
        self,
        session_id: str,
        *,
        model_id: str,
        provider_id: str,
        message_id: str,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[bool]:
        """
        Analyze the current application and create an AGENTS.md file with project-specific agent configurations.

        Parameters
        ----------
        session_id : str
            Session ID

        model_id : str

        provider_id : str

        message_id : str

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[bool]
            200
        """
        _response = self._client_wrapper.httpx_client.request(
            f"session/{encode_path_param(session_id)}/init",
            method="POST",
            params={
                "directory": directory,
            },
            json={
                "modelID": model_id,
                "providerID": provider_id,
                "messageID": message_id,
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
                    bool,
                    parse_obj_as(
                        type_=bool,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    def session_fork(
        self,
        session_id: str,
        *,
        message_id: str,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Session]:
        """
        Create a new session by forking an existing session at a specific message point.

        Parameters
        ----------
        session_id : str

        message_id : str

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Session]
            200
        """
        _response = self._client_wrapper.httpx_client.request(
            f"session/{encode_path_param(session_id)}/fork",
            method="POST",
            params={
                "directory": directory,
            },
            json={
                "messageID": message_id,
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
                    Session,
                    parse_obj_as(
                        type_=Session,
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

    def session_abort(
        self,
        session_id: str,
        *,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[bool]:
        """
        Abort an active session and stop any ongoing AI processing or command execution.

        Parameters
        ----------
        session_id : str

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[bool]
            Aborted session
        """
        _response = self._client_wrapper.httpx_client.request(
            f"session/{encode_path_param(session_id)}/abort",
            method="POST",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    bool,
                    parse_obj_as(
                        type_=bool,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    def session_share(
        self,
        session_id: str,
        *,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Session]:
        """
        Create a shareable link for a session, allowing others to view the conversation.

        Parameters
        ----------
        session_id : str

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Session]
            Successfully shared session
        """
        _response = self._client_wrapper.httpx_client.request(
            f"session/{encode_path_param(session_id)}/share",
            method="POST",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Session,
                    parse_obj_as(
                        type_=Session,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    def session_unshare(
        self,
        session_id: str,
        *,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Session]:
        """
        Remove the shareable link for a session, making it private again.

        Parameters
        ----------
        session_id : str

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Session]
            Successfully unshared session
        """
        _response = self._client_wrapper.httpx_client.request(
            f"session/{encode_path_param(session_id)}/share",
            method="DELETE",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Session,
                    parse_obj_as(
                        type_=Session,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    def session_diff(
        self,
        session_id: str,
        *,
        directory: typing.Optional[str] = None,
        message_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[FileDiff]]:
        """
        Get all file changes (diffs) made during this session.

        Parameters
        ----------
        session_id : str
            Session ID

        directory : typing.Optional[str]

        message_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[FileDiff]]
            List of diffs
        """
        _response = self._client_wrapper.httpx_client.request(
            f"session/{encode_path_param(session_id)}/diff",
            method="GET",
            params={
                "directory": directory,
                "messageID": message_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[FileDiff],
                    parse_obj_as(
                        type_=typing.List[FileDiff],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    def session_summarize(
        self,
        session_id: str,
        *,
        provider_id: str,
        model_id: str,
        directory: typing.Optional[str] = None,
        auto: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[bool]:
        """
        Generate a concise summary of the session using AI compaction to preserve key information.

        Parameters
        ----------
        session_id : str
            Session ID

        provider_id : str

        model_id : str

        directory : typing.Optional[str]

        auto : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[bool]
            Summarized session
        """
        _response = self._client_wrapper.httpx_client.request(
            f"session/{encode_path_param(session_id)}/summarize",
            method="POST",
            params={
                "directory": directory,
            },
            json={
                "providerID": provider_id,
                "modelID": model_id,
                "auto": auto,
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
                    bool,
                    parse_obj_as(
                        type_=bool,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    def session_messages(
        self,
        session_id: str,
        *,
        directory: typing.Optional[str] = None,
        limit: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[SessionMessagesResponseItem]]:
        """
        Retrieve all messages in a session, including user prompts and AI responses.

        Parameters
        ----------
        session_id : str
            Session ID

        directory : typing.Optional[str]

        limit : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[SessionMessagesResponseItem]]
            List of messages
        """
        _response = self._client_wrapper.httpx_client.request(
            f"session/{encode_path_param(session_id)}/message",
            method="GET",
            params={
                "directory": directory,
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[SessionMessagesResponseItem],
                    parse_obj_as(
                        type_=typing.List[SessionMessagesResponseItem],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    def session_prompt(
        self,
        session_id: str,
        *,
        parts: typing.Sequence[SessionPromptRequestPartsItem],
        directory: typing.Optional[str] = None,
        message_id: typing.Optional[str] = OMIT,
        model: typing.Optional[SessionPromptRequestModel] = OMIT,
        permission_mode: typing.Optional[SessionPromptRequestPermissionMode] = OMIT,
        variant: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SessionPromptResponse]:
        """
        Create and send a new message to a session, streaming the AI response.

        Parameters
        ----------
        session_id : str
            Session ID

        parts : typing.Sequence[SessionPromptRequestPartsItem]

        directory : typing.Optional[str]

        message_id : typing.Optional[str]

        model : typing.Optional[SessionPromptRequestModel]

        permission_mode : typing.Optional[SessionPromptRequestPermissionMode]

        variant : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SessionPromptResponse]
            Created message
        """
        _response = self._client_wrapper.httpx_client.request(
            f"session/{encode_path_param(session_id)}/message",
            method="POST",
            params={
                "directory": directory,
            },
            json={
                "messageID": message_id,
                "model": convert_and_respect_annotation_metadata(
                    object_=model, annotation=SessionPromptRequestModel, direction="write"
                ),
                "permissionMode": permission_mode,
                "variant": variant,
                "parts": convert_and_respect_annotation_metadata(
                    object_=parts, annotation=typing.Sequence[SessionPromptRequestPartsItem], direction="write"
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
                    SessionPromptResponse,
                    parse_obj_as(
                        type_=SessionPromptResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    def session_message(
        self,
        session_id: str,
        message_id: str,
        *,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SessionMessageResponse]:
        """
        Retrieve a specific message from a session by its message ID.

        Parameters
        ----------
        session_id : str
            Session ID

        message_id : str
            Message ID

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SessionMessageResponse]
            Message
        """
        _response = self._client_wrapper.httpx_client.request(
            f"session/{encode_path_param(session_id)}/message/{encode_path_param(message_id)}",
            method="GET",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SessionMessageResponse,
                    parse_obj_as(
                        type_=SessionMessageResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    def part_delete(
        self,
        session_id: str,
        message_id: str,
        part_id: str,
        *,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[bool]:
        """
        Delete a part from a message

        Parameters
        ----------
        session_id : str
            Session ID

        message_id : str
            Message ID

        part_id : str
            Part ID

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[bool]
            Successfully deleted part
        """
        _response = self._client_wrapper.httpx_client.request(
            f"session/{encode_path_param(session_id)}/message/{encode_path_param(message_id)}/part/{encode_path_param(part_id)}",
            method="DELETE",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    bool,
                    parse_obj_as(
                        type_=bool,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    def part_update(
        self,
        session_id: str,
        message_id: str,
        part_id: str,
        *,
        request: Part,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Part]:
        """
        Update a part in a message

        Parameters
        ----------
        session_id : str
            Session ID

        message_id : str
            Message ID

        part_id : str
            Part ID

        request : Part

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Part]
            Successfully updated part
        """
        _response = self._client_wrapper.httpx_client.request(
            f"session/{encode_path_param(session_id)}/message/{encode_path_param(message_id)}/part/{encode_path_param(part_id)}",
            method="PATCH",
            params={
                "directory": directory,
            },
            json=convert_and_respect_annotation_metadata(object_=request, annotation=Part, direction="write"),
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Part,
                    parse_obj_as(
                        type_=Part,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    def session_prompt_async(
        self,
        session_id: str,
        *,
        parts: typing.Sequence[SessionPromptAsyncRequestPartsItem],
        directory: typing.Optional[str] = None,
        message_id: typing.Optional[str] = OMIT,
        model: typing.Optional[SessionPromptAsyncRequestModel] = OMIT,
        permission_mode: typing.Optional[SessionPromptAsyncRequestPermissionMode] = OMIT,
        variant: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Create and send a new message to a session asynchronously, starting the session if needed and returning immediately.

        Parameters
        ----------
        session_id : str
            Session ID

        parts : typing.Sequence[SessionPromptAsyncRequestPartsItem]

        directory : typing.Optional[str]

        message_id : typing.Optional[str]

        model : typing.Optional[SessionPromptAsyncRequestModel]

        permission_mode : typing.Optional[SessionPromptAsyncRequestPermissionMode]

        variant : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"session/{encode_path_param(session_id)}/prompt_async",
            method="POST",
            params={
                "directory": directory,
            },
            json={
                "messageID": message_id,
                "model": convert_and_respect_annotation_metadata(
                    object_=model, annotation=SessionPromptAsyncRequestModel, direction="write"
                ),
                "permissionMode": permission_mode,
                "variant": variant,
                "parts": convert_and_respect_annotation_metadata(
                    object_=parts, annotation=typing.Sequence[SessionPromptAsyncRequestPartsItem], direction="write"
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
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    def session_command(
        self,
        session_id: str,
        *,
        arguments: str,
        command: str,
        directory: typing.Optional[str] = None,
        message_id: typing.Optional[str] = OMIT,
        permission_mode: typing.Optional[SessionCommandRequestPermissionMode] = OMIT,
        model: typing.Optional[str] = OMIT,
        variant: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SessionCommandResponse]:
        """
        Send a new command to a session for execution by the AI assistant.

        Parameters
        ----------
        session_id : str
            Session ID

        arguments : str

        command : str

        directory : typing.Optional[str]

        message_id : typing.Optional[str]

        permission_mode : typing.Optional[SessionCommandRequestPermissionMode]

        model : typing.Optional[str]

        variant : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SessionCommandResponse]
            Created message
        """
        _response = self._client_wrapper.httpx_client.request(
            f"session/{encode_path_param(session_id)}/command",
            method="POST",
            params={
                "directory": directory,
            },
            json={
                "messageID": message_id,
                "permissionMode": permission_mode,
                "model": model,
                "arguments": arguments,
                "command": command,
                "variant": variant,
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
                    SessionCommandResponse,
                    parse_obj_as(
                        type_=SessionCommandResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    def session_shell(
        self,
        session_id: str,
        *,
        command: str,
        directory: typing.Optional[str] = None,
        permission_mode: typing.Optional[SessionShellRequestPermissionMode] = OMIT,
        model: typing.Optional[SessionShellRequestModel] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[AssistantMessage]:
        """
        Execute a shell command within the session context and return the AI's response.

        Parameters
        ----------
        session_id : str
            Session ID

        command : str

        directory : typing.Optional[str]

        permission_mode : typing.Optional[SessionShellRequestPermissionMode]

        model : typing.Optional[SessionShellRequestModel]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AssistantMessage]
            Created message
        """
        _response = self._client_wrapper.httpx_client.request(
            f"session/{encode_path_param(session_id)}/shell",
            method="POST",
            params={
                "directory": directory,
            },
            json={
                "permissionMode": permission_mode,
                "model": convert_and_respect_annotation_metadata(
                    object_=model, annotation=SessionShellRequestModel, direction="write"
                ),
                "command": command,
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
                    AssistantMessage,
                    parse_obj_as(
                        type_=AssistantMessage,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    def session_revert(
        self,
        session_id: str,
        *,
        message_id: str,
        directory: typing.Optional[str] = None,
        part_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Session]:
        """
        Revert a specific message in a session, undoing its effects and restoring the previous state.

        Parameters
        ----------
        session_id : str

        message_id : str

        directory : typing.Optional[str]

        part_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Session]
            Updated session
        """
        _response = self._client_wrapper.httpx_client.request(
            f"session/{encode_path_param(session_id)}/revert",
            method="POST",
            params={
                "directory": directory,
            },
            json={
                "messageID": message_id,
                "partID": part_id,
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
                    Session,
                    parse_obj_as(
                        type_=Session,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    def session_unrevert(
        self,
        session_id: str,
        *,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Session]:
        """
        Restore all previously reverted messages in a session.

        Parameters
        ----------
        session_id : str

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Session]
            Updated session
        """
        _response = self._client_wrapper.httpx_client.request(
            f"session/{encode_path_param(session_id)}/unrevert",
            method="POST",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Session,
                    parse_obj_as(
                        type_=Session,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    def permission_respond(
        self,
        session_id: str,
        permission_id: str,
        *,
        response: PermissionRespondRequestResponse,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[bool]:
        """
        Approve or deny a permission request from the AI assistant.

        Parameters
        ----------
        session_id : str

        permission_id : str

        response : PermissionRespondRequestResponse

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[bool]
            Permission processed successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            f"session/{encode_path_param(session_id)}/permissions/{encode_path_param(permission_id)}",
            method="POST",
            params={
                "directory": directory,
            },
            json={
                "response": response,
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
                    bool,
                    parse_obj_as(
                        type_=bool,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    def permission_reply(
        self,
        request_id: str,
        *,
        reply: PermissionReplyRequestReply,
        directory: typing.Optional[str] = None,
        message: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[bool]:
        """
        Approve or deny a permission request from the AI assistant.

        Parameters
        ----------
        request_id : str

        reply : PermissionReplyRequestReply

        directory : typing.Optional[str]

        message : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[bool]
            Permission processed successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            f"permission/{encode_path_param(request_id)}/reply",
            method="POST",
            params={
                "directory": directory,
            },
            json={
                "reply": reply,
                "message": message,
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
                    bool,
                    parse_obj_as(
                        type_=bool,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    def permission_list(
        self, *, directory: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[PermissionRequest]]:
        """
        Get all pending permission requests across all sessions.

        Parameters
        ----------
        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[PermissionRequest]]
            List of pending permissions
        """
        _response = self._client_wrapper.httpx_client.request(
            "permission",
            method="GET",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[PermissionRequest],
                    parse_obj_as(
                        type_=typing.List[PermissionRequest],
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

    def question_list(
        self, *, directory: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[QuestionRequest]]:
        """
        Get all pending question requests across all sessions.

        Parameters
        ----------
        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[QuestionRequest]]
            List of pending questions
        """
        _response = self._client_wrapper.httpx_client.request(
            "question",
            method="GET",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[QuestionRequest],
                    parse_obj_as(
                        type_=typing.List[QuestionRequest],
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

    def question_reply(
        self,
        request_id: str,
        *,
        answers: typing.Sequence[QuestionAnswer],
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[bool]:
        """
        Provide answers to a question request from the AI assistant.

        Parameters
        ----------
        request_id : str

        answers : typing.Sequence[QuestionAnswer]
            User answers in order of questions (each answer is an array of selected labels)

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[bool]
            Question answered successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            f"question/{encode_path_param(request_id)}/reply",
            method="POST",
            params={
                "directory": directory,
            },
            json={
                "answers": answers,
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
                    bool,
                    parse_obj_as(
                        type_=bool,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    def question_reject(
        self,
        request_id: str,
        *,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[bool]:
        """
        Reject a question request from the AI assistant.

        Parameters
        ----------
        request_id : str

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[bool]
            Question rejected successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            f"question/{encode_path_param(request_id)}/reject",
            method="POST",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    bool,
                    parse_obj_as(
                        type_=bool,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    def plan_list(
        self, *, directory: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[PlanRequest]]:
        """
        Get all pending plan approval requests across all sessions.

        Parameters
        ----------
        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[PlanRequest]]
            List of pending plan approvals
        """
        _response = self._client_wrapper.httpx_client.request(
            "plan",
            method="GET",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[PlanRequest],
                    parse_obj_as(
                        type_=typing.List[PlanRequest],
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

    def plan_approve(
        self,
        request_id: str,
        *,
        directory: typing.Optional[str] = None,
        permission_mode: typing.Optional[PlanApproveRequestPermissionMode] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[bool]:
        """
        Approve a plan from the AI assistant.

        Parameters
        ----------
        request_id : str

        directory : typing.Optional[str]

        permission_mode : typing.Optional[PlanApproveRequestPermissionMode]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[bool]
            Plan approved successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            f"plan/{encode_path_param(request_id)}/approve",
            method="POST",
            params={
                "directory": directory,
            },
            json={
                "permissionMode": permission_mode,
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
                    bool,
                    parse_obj_as(
                        type_=bool,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    def plan_reject(
        self,
        request_id: str,
        *,
        directory: typing.Optional[str] = None,
        message: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[bool]:
        """
        Reject a plan from the AI assistant.

        Parameters
        ----------
        request_id : str

        directory : typing.Optional[str]

        message : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[bool]
            Plan rejected successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            f"plan/{encode_path_param(request_id)}/reject",
            method="POST",
            params={
                "directory": directory,
            },
            json={
                "message": message,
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
                    bool,
                    parse_obj_as(
                        type_=bool,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    def command_list(
        self, *, directory: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[Command]]:
        """
        Get a list of all available commands in the OpenCode system.

        Parameters
        ----------
        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[Command]]
            List of commands
        """
        _response = self._client_wrapper.httpx_client.request(
            "command",
            method="GET",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Command],
                    parse_obj_as(
                        type_=typing.List[Command],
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

    def config_providers(
        self, *, directory: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ConfigProvidersResponse]:
        """
        Get a list of all configured AI providers and their models.

        Parameters
        ----------
        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ConfigProvidersResponse]
            List of providers
        """
        _response = self._client_wrapper.httpx_client.request(
            "config/providers",
            method="GET",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ConfigProvidersResponse,
                    parse_obj_as(
                        type_=ConfigProvidersResponse,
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

    def config_models(
        self, *, directory: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ConfigModelsResponse]:
        """
        Get available models and the default model.

        Parameters
        ----------
        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ConfigModelsResponse]
            List of models
        """
        _response = self._client_wrapper.httpx_client.request(
            "config/models",
            method="GET",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ConfigModelsResponse,
                    parse_obj_as(
                        type_=ConfigModelsResponse,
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

    def models_list(
        self, *, directory: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[Model]]:
        """
        Get available Claude models

        Parameters
        ----------
        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[Model]]
            List of models
        """
        _response = self._client_wrapper.httpx_client.request(
            "models",
            method="GET",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Model],
                    parse_obj_as(
                        type_=typing.List[Model],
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

    def provider_list(
        self, *, directory: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ProviderListResponse]:
        """
        Get available AI providers (Anthropic only for Claude SDK)

        Parameters
        ----------
        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ProviderListResponse]
            List of providers
        """
        _response = self._client_wrapper.httpx_client.request(
            "provider",
            method="GET",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ProviderListResponse,
                    parse_obj_as(
                        type_=ProviderListResponse,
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

    def provider_auth(
        self, *, directory: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Dict[str, typing.List[ProviderAuthResponseValueItem]]]:
        """
        Get available authentication methods for providers

        Parameters
        ----------
        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Dict[str, typing.List[ProviderAuthResponseValueItem]]]
            Auth methods by provider
        """
        _response = self._client_wrapper.httpx_client.request(
            "provider/auth",
            method="GET",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Dict[str, typing.List[ProviderAuthResponseValueItem]],
                    parse_obj_as(
                        type_=typing.Dict[str, typing.List[ProviderAuthResponseValueItem]],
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

    def find_text(
        self,
        *,
        pattern: str,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[FindTextResponseItem]]:
        """
        Search for text patterns across files in the project using ripgrep.

        Parameters
        ----------
        pattern : str

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[FindTextResponseItem]]
            Matches
        """
        _response = self._client_wrapper.httpx_client.request(
            "find",
            method="GET",
            params={
                "directory": directory,
                "pattern": pattern,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[FindTextResponseItem],
                    parse_obj_as(
                        type_=typing.List[FindTextResponseItem],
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

    def find_files(
        self,
        *,
        query: str,
        directory: typing.Optional[str] = None,
        dirs: typing.Optional[FindFilesRequestDirs] = None,
        type: typing.Optional[FindFilesRequestType] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[str]]:
        """
        Search for files or directories by name or pattern in the project directory.

        Parameters
        ----------
        query : str

        directory : typing.Optional[str]

        dirs : typing.Optional[FindFilesRequestDirs]

        type : typing.Optional[FindFilesRequestType]

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[str]]
            File paths
        """
        _response = self._client_wrapper.httpx_client.request(
            "find/file",
            method="GET",
            params={
                "directory": directory,
                "query": query,
                "dirs": dirs,
                "type": type,
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[str],
                    parse_obj_as(
                        type_=typing.List[str],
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

    def find_symbols(
        self,
        *,
        query: str,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[Symbol]]:
        """
        Search for workspace symbols like functions, classes, and variables using LSP.

        Parameters
        ----------
        query : str

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[Symbol]]
            Symbols
        """
        _response = self._client_wrapper.httpx_client.request(
            "find/symbol",
            method="GET",
            params={
                "directory": directory,
                "query": query,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Symbol],
                    parse_obj_as(
                        type_=typing.List[Symbol],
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

    def file_list(
        self,
        *,
        path: str,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[FileNode]]:
        """
        List files and directories in a specified path.

        Parameters
        ----------
        path : str

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[FileNode]]
            Files and directories
        """
        _response = self._client_wrapper.httpx_client.request(
            "file",
            method="GET",
            params={
                "directory": directory,
                "path": path,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[FileNode],
                    parse_obj_as(
                        type_=typing.List[FileNode],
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

    def file_read(
        self,
        *,
        path: str,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[FileContent]:
        """
        Read the content of a specified file.

        Parameters
        ----------
        path : str

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[FileContent]
            File content
        """
        _response = self._client_wrapper.httpx_client.request(
            "file/content",
            method="GET",
            params={
                "directory": directory,
                "path": path,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FileContent,
                    parse_obj_as(
                        type_=FileContent,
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

    def file_write(
        self,
        *,
        path: str,
        content: str,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[FileWriteResponse]:
        """
        Write content to a specified file.

        Parameters
        ----------
        path : str
            Path to the file

        content : str
            Content to write

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[FileWriteResponse]
            File written successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            "file/write",
            method="POST",
            params={
                "directory": directory,
            },
            json={
                "path": path,
                "content": content,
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
                    FileWriteResponse,
                    parse_obj_as(
                        type_=FileWriteResponse,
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

    def file_status(
        self, *, directory: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[File]]:
        """
        Get the git status of all files in the project.

        Parameters
        ----------
        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[File]]
            File status
        """
        _response = self._client_wrapper.httpx_client.request(
            "file/status",
            method="GET",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[File],
                    parse_obj_as(
                        type_=typing.List[File],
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

    def git_status(
        self, *, directory: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GitStatus]:
        """
        Get full git status including staged, unstaged, and untracked files.

        Parameters
        ----------
        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GitStatus]
            Git status
        """
        _response = self._client_wrapper.httpx_client.request(
            "git/status",
            method="GET",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GitStatus,
                    parse_obj_as(
                        type_=GitStatus,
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

    def git_log(
        self,
        *,
        directory: typing.Optional[str] = None,
        limit: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[GitCommit]]:
        """
        Get recent commit history.

        Parameters
        ----------
        directory : typing.Optional[str]

        limit : typing.Optional[float]
            Maximum number of commits to return

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[GitCommit]]
            Commit history
        """
        _response = self._client_wrapper.httpx_client.request(
            "git/log",
            method="GET",
            params={
                "directory": directory,
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[GitCommit],
                    parse_obj_as(
                        type_=typing.List[GitCommit],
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

    def git_stage(
        self,
        *,
        files: typing.Sequence[str],
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GitStageResponse]:
        """
        Add files to the git staging area.

        Parameters
        ----------
        files : typing.Sequence[str]
            Array of file paths to stage

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GitStageResponse]
            Files staged successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            "git/stage",
            method="POST",
            params={
                "directory": directory,
            },
            json={
                "files": files,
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
                    GitStageResponse,
                    parse_obj_as(
                        type_=GitStageResponse,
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

    def git_unstage(
        self,
        *,
        files: typing.Sequence[str],
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GitUnstageResponse]:
        """
        Remove files from the git staging area.

        Parameters
        ----------
        files : typing.Sequence[str]
            Array of file paths to unstage

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GitUnstageResponse]
            Files unstaged successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            "git/unstage",
            method="POST",
            params={
                "directory": directory,
            },
            json={
                "files": files,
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
                    GitUnstageResponse,
                    parse_obj_as(
                        type_=GitUnstageResponse,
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

    def git_stage_all(
        self, *, directory: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GitStageAllResponse]:
        """
        Stage all modified, added, and deleted files.

        Parameters
        ----------
        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GitStageAllResponse]
            All changes staged successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            "git/stage-all",
            method="POST",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GitStageAllResponse,
                    parse_obj_as(
                        type_=GitStageAllResponse,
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

    def git_unstage_all(
        self, *, directory: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GitUnstageAllResponse]:
        """
        Remove all files from the staging area.

        Parameters
        ----------
        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GitUnstageAllResponse]
            All changes unstaged successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            "git/unstage-all",
            method="POST",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GitUnstageAllResponse,
                    parse_obj_as(
                        type_=GitUnstageAllResponse,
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

    def git_discard(
        self,
        *,
        files: typing.Sequence[str],
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GitDiscardResponse]:
        """
        Discard changes to files and revert to HEAD.

        Parameters
        ----------
        files : typing.Sequence[str]
            Array of file paths to discard

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GitDiscardResponse]
            Changes discarded successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            "git/discard",
            method="POST",
            params={
                "directory": directory,
            },
            json={
                "files": files,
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
                    GitDiscardResponse,
                    parse_obj_as(
                        type_=GitDiscardResponse,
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

    def git_delete_untracked(
        self,
        *,
        files: typing.Sequence[str],
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GitDeleteUntrackedResponse]:
        """
        Delete untracked files from the working directory.

        Parameters
        ----------
        files : typing.Sequence[str]
            Array of untracked file paths to delete

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GitDeleteUntrackedResponse]
            Files deleted successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            "git/delete-untracked",
            method="POST",
            params={
                "directory": directory,
            },
            json={
                "files": files,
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
                    GitDeleteUntrackedResponse,
                    parse_obj_as(
                        type_=GitDeleteUntrackedResponse,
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

    def git_commit(
        self,
        *,
        message: str,
        directory: typing.Optional[str] = None,
        amend: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GitCommitResult]:
        """
        Create a new commit with staged changes.

        Parameters
        ----------
        message : str
            Commit message

        directory : typing.Optional[str]

        amend : typing.Optional[bool]
            Whether to amend the last commit

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GitCommitResult]
            Commit created successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            "git/commit",
            method="POST",
            params={
                "directory": directory,
            },
            json={
                "message": message,
                "amend": amend,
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
                    GitCommitResult,
                    parse_obj_as(
                        type_=GitCommitResult,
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

    def git_diff(
        self,
        *,
        file: str,
        directory: typing.Optional[str] = None,
        staged: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GitDiffResponse]:
        """
        Get the diff for a specific file.

        Parameters
        ----------
        file : str
            Path to the file

        directory : typing.Optional[str]

        staged : typing.Optional[bool]
            Whether to show staged changes

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GitDiffResponse]
            File diff
        """
        _response = self._client_wrapper.httpx_client.request(
            "git/diff",
            method="GET",
            params={
                "directory": directory,
                "file": file,
                "staged": staged,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GitDiffResponse,
                    parse_obj_as(
                        type_=GitDiffResponse,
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

    def git_show(
        self,
        *,
        file: str,
        directory: typing.Optional[str] = None,
        ref: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GitShowResponse]:
        """
        Get file content from a specific git ref (HEAD, index, or commit).

        Parameters
        ----------
        file : str
            Path to the file

        directory : typing.Optional[str]

        ref : typing.Optional[str]
            Git ref: HEAD, : (for staged), or commit hash

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GitShowResponse]
            File content
        """
        _response = self._client_wrapper.httpx_client.request(
            "git/show",
            method="GET",
            params={
                "directory": directory,
                "file": file,
                "ref": ref,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GitShowResponse,
                    parse_obj_as(
                        type_=GitShowResponse,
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

    def app_log(
        self,
        *,
        service: str,
        level: AppLogRequestLevel,
        message: str,
        directory: typing.Optional[str] = None,
        extra: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[bool]:
        """
        Write a log entry to the server logs with specified level and metadata.

        Parameters
        ----------
        service : str
            Service name for the log entry

        level : AppLogRequestLevel
            Log level

        message : str
            Log message

        directory : typing.Optional[str]

        extra : typing.Optional[typing.Dict[str, typing.Any]]
            Additional metadata for the log entry

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[bool]
            Log entry written successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            "log",
            method="POST",
            params={
                "directory": directory,
            },
            json={
                "service": service,
                "level": level,
                "message": message,
                "extra": extra,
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
                    bool,
                    parse_obj_as(
                        type_=bool,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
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

    def app_permission_modes(
        self, *, directory: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[AppPermissionModesResponseItem]]:
        """
        Get a list of available permission modes (build, plan, auto-accept, bypass).

        Parameters
        ----------
        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[AppPermissionModesResponseItem]]
            List of permission modes
        """
        _response = self._client_wrapper.httpx_client.request(
            "permission-modes",
            method="GET",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[AppPermissionModesResponseItem],
                    parse_obj_as(
                        type_=typing.List[AppPermissionModesResponseItem],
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

    def mcp_status(
        self, *, directory: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Dict[str, McpStatus]]:
        """
        Get the status of all Model Context Protocol (MCP) servers.

        Parameters
        ----------
        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Dict[str, McpStatus]]
            MCP server status
        """
        _response = self._client_wrapper.httpx_client.request(
            "mcp",
            method="GET",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Dict[str, McpStatus],
                    parse_obj_as(
                        type_=typing.Dict[str, McpStatus],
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

    def mcp_add(
        self,
        *,
        name: str,
        config: McpAddRequestConfig,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.Dict[str, McpStatus]]:
        """
        Dynamically add a new Model Context Protocol (MCP) server to the system.

        Parameters
        ----------
        name : str

        config : McpAddRequestConfig

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Dict[str, McpStatus]]
            MCP server added successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            "mcp",
            method="POST",
            params={
                "directory": directory,
            },
            json={
                "name": name,
                "config": convert_and_respect_annotation_metadata(
                    object_=config, annotation=McpAddRequestConfig, direction="write"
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
                    typing.Dict[str, McpStatus],
                    parse_obj_as(
                        type_=typing.Dict[str, McpStatus],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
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

    def mcp_auth_start(
        self,
        name: str,
        *,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[McpAuthStartResponse]:
        """
        Start OAuth authentication flow for a Model Context Protocol (MCP) server.

        Parameters
        ----------
        name : str

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[McpAuthStartResponse]
            OAuth flow started
        """
        _response = self._client_wrapper.httpx_client.request(
            f"mcp/{encode_path_param(name)}/auth",
            method="POST",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    McpAuthStartResponse,
                    parse_obj_as(
                        type_=McpAuthStartResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    def mcp_auth_remove(
        self,
        name: str,
        *,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[McpAuthRemoveResponse]:
        """
        Remove OAuth credentials for an MCP server

        Parameters
        ----------
        name : str

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[McpAuthRemoveResponse]
            OAuth credentials removed
        """
        _response = self._client_wrapper.httpx_client.request(
            f"mcp/{encode_path_param(name)}/auth",
            method="DELETE",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    McpAuthRemoveResponse,
                    parse_obj_as(
                        type_=McpAuthRemoveResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    def mcp_auth_callback(
        self,
        name: str,
        *,
        code: str,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[McpStatus]:
        """
        Complete OAuth authentication for a Model Context Protocol (MCP) server using the authorization code.

        Parameters
        ----------
        name : str

        code : str
            Authorization code from OAuth callback

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[McpStatus]
            OAuth authentication completed
        """
        _response = self._client_wrapper.httpx_client.request(
            f"mcp/{encode_path_param(name)}/auth/callback",
            method="POST",
            params={
                "directory": directory,
            },
            json={
                "code": code,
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
                    McpStatus,
                    parse_obj_as(
                        type_=McpStatus,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    def mcp_auth_authenticate(
        self,
        name: str,
        *,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[McpStatus]:
        """
        Start OAuth flow and wait for callback (opens browser)

        Parameters
        ----------
        name : str

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[McpStatus]
            OAuth authentication completed
        """
        _response = self._client_wrapper.httpx_client.request(
            f"mcp/{encode_path_param(name)}/auth/authenticate",
            method="POST",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    McpStatus,
                    parse_obj_as(
                        type_=McpStatus,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    def mcp_connect(
        self,
        name: str,
        *,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[bool]:
        """
        Connect an MCP server

        Parameters
        ----------
        name : str

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[bool]
            MCP server connected successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            f"mcp/{encode_path_param(name)}/connect",
            method="POST",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    bool,
                    parse_obj_as(
                        type_=bool,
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

    def mcp_disconnect(
        self,
        name: str,
        *,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[bool]:
        """
        Disconnect an MCP server

        Parameters
        ----------
        name : str

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[bool]
            MCP server disconnected successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            f"mcp/{encode_path_param(name)}/disconnect",
            method="POST",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    bool,
                    parse_obj_as(
                        type_=bool,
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

    def experimental_resource_list(
        self, *, directory: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Dict[str, McpResource]]:
        """
        Get all available MCP resources from connected servers. Optionally filter by name.

        Parameters
        ----------
        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Dict[str, McpResource]]
            MCP resources
        """
        _response = self._client_wrapper.httpx_client.request(
            "experimental/resource",
            method="GET",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Dict[str, McpResource],
                    parse_obj_as(
                        type_=typing.Dict[str, McpResource],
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

    def lsp_status(
        self, *, directory: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[LspStatus]]:
        """
        Get LSP server status

        Parameters
        ----------
        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[LspStatus]]
            LSP server status
        """
        _response = self._client_wrapper.httpx_client.request(
            "lsp",
            method="GET",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[LspStatus],
                    parse_obj_as(
                        type_=typing.List[LspStatus],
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

    def lsp_completion(
        self,
        *,
        path: str,
        line: float,
        character: float,
        directory: typing.Optional[str] = None,
        trigger_kind: typing.Optional[float] = OMIT,
        trigger_character: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.Optional[CompletionList]]:
        """
        Get code completion suggestions at a position

        Parameters
        ----------
        path : str
            File path

        line : float
            Line number (0-indexed)

        character : float
            Character offset (0-indexed)

        directory : typing.Optional[str]

        trigger_kind : typing.Optional[float]
            Trigger kind (1=Invoked, 2=TriggerCharacter, 3=Incomplete)

        trigger_character : typing.Optional[str]
            Trigger character

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Optional[CompletionList]]
            Completion items
        """
        _response = self._client_wrapper.httpx_client.request(
            "lsp/completion",
            method="POST",
            params={
                "directory": directory,
            },
            json={
                "path": path,
                "line": line,
                "character": character,
                "triggerKind": trigger_kind,
                "triggerCharacter": trigger_character,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if _response is None or not _response.text.strip():
                return HttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Optional[CompletionList],
                    parse_obj_as(
                        type_=typing.Optional[CompletionList],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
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

    def lsp_hover(
        self,
        *,
        path: str,
        line: float,
        character: float,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.Optional[typing.Any]]:
        """
        Get hover information at a position

        Parameters
        ----------
        path : str
            File path

        line : float
            Line number (0-indexed)

        character : float
            Character offset (0-indexed)

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Optional[typing.Any]]
            Hover information
        """
        _response = self._client_wrapper.httpx_client.request(
            "lsp/hover",
            method="POST",
            params={
                "directory": directory,
            },
            json={
                "path": path,
                "line": line,
                "character": character,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if _response is None or not _response.text.strip():
                return HttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Optional[typing.Any],
                    parse_obj_as(
                        type_=typing.Optional[typing.Any],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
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

    def lsp_definition(
        self,
        *,
        path: str,
        line: float,
        character: float,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[typing.Any]]:
        """
        Go to definition at a position

        Parameters
        ----------
        path : str
            File path

        line : float
            Line number (0-indexed)

        character : float
            Character offset (0-indexed)

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[typing.Any]]
            Definition locations
        """
        _response = self._client_wrapper.httpx_client.request(
            "lsp/definition",
            method="POST",
            params={
                "directory": directory,
            },
            json={
                "path": path,
                "line": line,
                "character": character,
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
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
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

    def lsp_document_open(
        self,
        *,
        path: str,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[LspDocumentOpenResponse]:
        """
        Notify LSP that a document was opened

        Parameters
        ----------
        path : str
            File path

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[LspDocumentOpenResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "lsp/document/open",
            method="POST",
            params={
                "directory": directory,
            },
            json={
                "path": path,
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
                    LspDocumentOpenResponse,
                    parse_obj_as(
                        type_=LspDocumentOpenResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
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

    def lsp_document_change(
        self,
        *,
        path: str,
        text: str,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[LspDocumentChangeResponse]:
        """
        Notify LSP that a document changed

        Parameters
        ----------
        path : str
            File path

        text : str
            New file content

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[LspDocumentChangeResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "lsp/document/change",
            method="POST",
            params={
                "directory": directory,
            },
            json={
                "path": path,
                "text": text,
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
                    LspDocumentChangeResponse,
                    parse_obj_as(
                        type_=LspDocumentChangeResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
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

    def lsp_document_save(
        self,
        *,
        path: str,
        directory: typing.Optional[str] = None,
        text: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[LspDocumentSaveResponse]:
        """
        Notify LSP that a document was saved

        Parameters
        ----------
        path : str
            File path

        directory : typing.Optional[str]

        text : typing.Optional[str]
            Saved content (optional)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[LspDocumentSaveResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "lsp/document/save",
            method="POST",
            params={
                "directory": directory,
            },
            json={
                "path": path,
                "text": text,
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
                    LspDocumentSaveResponse,
                    parse_obj_as(
                        type_=LspDocumentSaveResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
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

    def lsp_document_close(
        self,
        *,
        path: str,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[LspDocumentCloseResponse]:
        """
        Notify LSP that a document was closed

        Parameters
        ----------
        path : str
            File path

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[LspDocumentCloseResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "lsp/document/close",
            method="POST",
            params={
                "directory": directory,
            },
            json={
                "path": path,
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
                    LspDocumentCloseResponse,
                    parse_obj_as(
                        type_=LspDocumentCloseResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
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

    def lsp_diagnostics(
        self, *, directory: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Dict[str, typing.List[typing.Any]]]:
        """
        Get all diagnostics from LSP servers

        Parameters
        ----------
        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Dict[str, typing.List[typing.Any]]]
            Diagnostics by file path
        """
        _response = self._client_wrapper.httpx_client.request(
            "lsp/diagnostics",
            method="GET",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Dict[str, typing.List[typing.Any]],
                    parse_obj_as(
                        type_=typing.Dict[str, typing.List[typing.Any]],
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

    def formatter_status(
        self, *, directory: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[FormatterStatus]]:
        """
        Get formatter status

        Parameters
        ----------
        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[FormatterStatus]]
            Formatter status
        """
        _response = self._client_wrapper.httpx_client.request(
            "formatter",
            method="GET",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[FormatterStatus],
                    parse_obj_as(
                        type_=typing.List[FormatterStatus],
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

    def auth_set(
        self,
        provider_id: str,
        *,
        request: Auth,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[bool]:
        """
        Set authentication credentials

        Parameters
        ----------
        provider_id : str

        request : Auth

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[bool]
            Successfully set authentication credentials
        """
        _response = self._client_wrapper.httpx_client.request(
            f"auth/{encode_path_param(provider_id)}",
            method="PUT",
            params={
                "directory": directory,
            },
            json=convert_and_respect_annotation_metadata(object_=request, annotation=Auth, direction="write"),
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    bool,
                    parse_obj_as(
                        type_=bool,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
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

    @contextlib.contextmanager
    def event_subscribe(
        self, *, directory: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[HttpResponse[typing.Iterator[Event]]]:
        """
        Get events

        Parameters
        ----------
        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.Iterator[HttpResponse[typing.Iterator[Event]]]
            Event stream
        """
        with self._client_wrapper.httpx_client.stream(
            "event",
            method="GET",
            params={
                "directory": directory,
            },
            request_options=request_options,
        ) as _response:

            def _stream() -> HttpResponse[typing.Iterator[Event]]:
                try:
                    if 200 <= _response.status_code < 300:

                        def _iter():
                            _event_source = EventSource(_response)
                            for _sse in _event_source.iter_sse():
                                if _sse.data == None:
                                    return
                                if len(_sse.data) == 0:
                                    continue
                                try:
                                    yield typing.cast(
                                        Event,
                                        parse_sse_obj(
                                            sse=_sse,
                                            type_=Event,
                                        ),
                                    )
                                except JSONDecodeError as e:
                                    warning(f"Skipping SSE event with invalid JSON: {e}, sse: {_sse!r}")
                                except (TypeError, ValueError, KeyError, AttributeError) as e:
                                    warning(
                                        f"Skipping SSE event due to model construction error: {type(e).__name__}: {e}, sse: {_sse!r}"
                                    )
                                except Exception as e:
                                    error(
                                        f"Unexpected error processing SSE event: {type(e).__name__}: {e}, sse: {_sse!r}"
                                    )
                            return

                        return HttpResponse(response=_response, data=_iter())
                    _response.read()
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


class AsyncRawFernApi:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def global_health(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GlobalHealthResponse]:
        """
        Get health information about the OpenCode server.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GlobalHealthResponse]
            Health information
        """
        _response = await self._client_wrapper.httpx_client.request(
            "global/health",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GlobalHealthResponse,
                    parse_obj_as(
                        type_=GlobalHealthResponse,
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

    @contextlib.asynccontextmanager
    async def global_event(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[GlobalEvent]]]:
        """
        Subscribe to global events from the OpenCode system using server-sent events.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[GlobalEvent]]]
            Event stream
        """
        async with self._client_wrapper.httpx_client.stream(
            "global/event",
            method="GET",
            request_options=request_options,
        ) as _response:

            async def _stream() -> AsyncHttpResponse[typing.AsyncIterator[GlobalEvent]]:
                try:
                    if 200 <= _response.status_code < 300:

                        async def _iter():
                            _event_source = EventSource(_response)
                            async for _sse in _event_source.aiter_sse():
                                if _sse.data == None:
                                    return
                                if len(_sse.data) == 0:
                                    continue
                                try:
                                    yield typing.cast(
                                        GlobalEvent,
                                        parse_sse_obj(
                                            sse=_sse,
                                            type_=GlobalEvent,
                                        ),
                                    )
                                except JSONDecodeError as e:
                                    warning(f"Skipping SSE event with invalid JSON: {e}, sse: {_sse!r}")
                                except (TypeError, ValueError, KeyError, AttributeError) as e:
                                    warning(
                                        f"Skipping SSE event due to model construction error: {type(e).__name__}: {e}, sse: {_sse!r}"
                                    )
                                except Exception as e:
                                    error(
                                        f"Unexpected error processing SSE event: {type(e).__name__}: {e}, sse: {_sse!r}"
                                    )
                            return

                        return AsyncHttpResponse(response=_response, data=_iter())
                    await _response.aread()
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

    async def global_dispose(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[bool]:
        """
        Clean up and dispose all OpenCode instances, releasing all resources.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[bool]
            Global disposed
        """
        _response = await self._client_wrapper.httpx_client.request(
            "global/dispose",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    bool,
                    parse_obj_as(
                        type_=bool,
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

    async def project_list(
        self, *, directory: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[Project]]:
        """
        Get a list of projects that have been opened with OpenCode.

        Parameters
        ----------
        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[Project]]
            List of projects
        """
        _response = await self._client_wrapper.httpx_client.request(
            "project",
            method="GET",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Project],
                    parse_obj_as(
                        type_=typing.List[Project],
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

    async def project_current(
        self, *, directory: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Project]:
        """
        Retrieve the currently active project that OpenCode is working with.

        Parameters
        ----------
        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Project]
            Current project information
        """
        _response = await self._client_wrapper.httpx_client.request(
            "project/current",
            method="GET",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Project,
                    parse_obj_as(
                        type_=Project,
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

    async def project_update(
        self,
        project_id: str,
        *,
        directory: typing.Optional[str] = None,
        name: typing.Optional[str] = OMIT,
        icon: typing.Optional[ProjectUpdateRequestIcon] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Project]:
        """
        Update project properties such as name, icon and color.

        Parameters
        ----------
        project_id : str

        directory : typing.Optional[str]

        name : typing.Optional[str]

        icon : typing.Optional[ProjectUpdateRequestIcon]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Project]
            Updated project information
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"project/{encode_path_param(project_id)}",
            method="PATCH",
            params={
                "directory": directory,
            },
            json={
                "name": name,
                "icon": convert_and_respect_annotation_metadata(
                    object_=icon, annotation=ProjectUpdateRequestIcon, direction="write"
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
                    Project,
                    parse_obj_as(
                        type_=Project,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    async def pty_list(
        self, *, directory: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[Pty]]:
        """
        Get a list of all active pseudo-terminal (PTY) sessions managed by OpenCode.

        Parameters
        ----------
        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[Pty]]
            List of sessions
        """
        _response = await self._client_wrapper.httpx_client.request(
            "pty",
            method="GET",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Pty],
                    parse_obj_as(
                        type_=typing.List[Pty],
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

    async def pty_create(
        self,
        *,
        directory: typing.Optional[str] = None,
        command: typing.Optional[str] = OMIT,
        args: typing.Optional[typing.Sequence[str]] = OMIT,
        cwd: typing.Optional[str] = OMIT,
        title: typing.Optional[str] = OMIT,
        env: typing.Optional[typing.Dict[str, str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Pty]:
        """
        Create a new pseudo-terminal (PTY) session for running shell commands and processes.

        Parameters
        ----------
        directory : typing.Optional[str]

        command : typing.Optional[str]

        args : typing.Optional[typing.Sequence[str]]

        cwd : typing.Optional[str]

        title : typing.Optional[str]

        env : typing.Optional[typing.Dict[str, str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Pty]
            Created session
        """
        _response = await self._client_wrapper.httpx_client.request(
            "pty",
            method="POST",
            params={
                "directory": directory,
            },
            json={
                "command": command,
                "args": args,
                "cwd": cwd,
                "title": title,
                "env": env,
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
                    Pty,
                    parse_obj_as(
                        type_=Pty,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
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

    async def pty_get(
        self,
        pty_id: str,
        *,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Pty]:
        """
        Retrieve detailed information about a specific pseudo-terminal (PTY) session.

        Parameters
        ----------
        pty_id : str

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Pty]
            Session info
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"pty/{encode_path_param(pty_id)}",
            method="GET",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Pty,
                    parse_obj_as(
                        type_=Pty,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    async def pty_update(
        self,
        pty_id: str,
        *,
        directory: typing.Optional[str] = None,
        title: typing.Optional[str] = OMIT,
        size: typing.Optional[PtyUpdateRequestSize] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Pty]:
        """
        Update properties of an existing pseudo-terminal (PTY) session.

        Parameters
        ----------
        pty_id : str

        directory : typing.Optional[str]

        title : typing.Optional[str]

        size : typing.Optional[PtyUpdateRequestSize]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Pty]
            Updated session
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"pty/{encode_path_param(pty_id)}",
            method="PUT",
            params={
                "directory": directory,
            },
            json={
                "title": title,
                "size": convert_and_respect_annotation_metadata(
                    object_=size, annotation=PtyUpdateRequestSize, direction="write"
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
                    Pty,
                    parse_obj_as(
                        type_=Pty,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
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

    async def pty_remove(
        self,
        pty_id: str,
        *,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[bool]:
        """
        Remove and terminate a specific pseudo-terminal (PTY) session.

        Parameters
        ----------
        pty_id : str

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[bool]
            Session removed
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"pty/{encode_path_param(pty_id)}",
            method="DELETE",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    bool,
                    parse_obj_as(
                        type_=bool,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    async def pty_connect(
        self,
        pty_id: str,
        *,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[bool]:
        """
        Establish a WebSocket connection to interact with a pseudo-terminal (PTY) session in real-time.

        Parameters
        ----------
        pty_id : str

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[bool]
            Connected session
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"pty/{encode_path_param(pty_id)}/connect",
            method="GET",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    bool,
                    parse_obj_as(
                        type_=bool,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    async def config_get(
        self, *, directory: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Config]:
        """
        Retrieve the current OpenCode configuration settings and preferences.

        Parameters
        ----------
        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Config]
            Get config info
        """
        _response = await self._client_wrapper.httpx_client.request(
            "config",
            method="GET",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Config,
                    parse_obj_as(
                        type_=Config,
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

    async def config_update(
        self,
        *,
        directory: typing.Optional[str] = None,
        schema: typing.Optional[str] = OMIT,
        theme: typing.Optional[str] = OMIT,
        keybinds: typing.Optional[KeybindsConfig] = OMIT,
        log_level: typing.Optional[LogLevel] = OMIT,
        tui: typing.Optional[ConfigTui] = OMIT,
        server: typing.Optional[ServerConfig] = OMIT,
        command: typing.Optional[typing.Dict[str, ConfigCommandValue]] = OMIT,
        watcher: typing.Optional[ConfigWatcher] = OMIT,
        plugin: typing.Optional[typing.Sequence[str]] = OMIT,
        snapshot: typing.Optional[bool] = OMIT,
        share: typing.Optional[ConfigShare] = OMIT,
        autoshare: typing.Optional[bool] = OMIT,
        autoupdate: typing.Optional[ConfigAutoupdate] = OMIT,
        disabled_providers: typing.Optional[typing.Sequence[str]] = OMIT,
        enabled_providers: typing.Optional[typing.Sequence[str]] = OMIT,
        model: typing.Optional[str] = OMIT,
        small_model: typing.Optional[str] = OMIT,
        default_agent: typing.Optional[str] = OMIT,
        username: typing.Optional[str] = OMIT,
        mode: typing.Optional[ConfigMode] = OMIT,
        agent: typing.Optional[ConfigAgent] = OMIT,
        provider: typing.Optional[typing.Dict[str, ProviderConfig]] = OMIT,
        mcp: typing.Optional[typing.Dict[str, ConfigMcpValue]] = OMIT,
        formatter: typing.Optional[ConfigFormatter] = OMIT,
        lsp: typing.Optional[ConfigLsp] = OMIT,
        instructions: typing.Optional[typing.Sequence[str]] = OMIT,
        layout: typing.Optional[LayoutConfig] = OMIT,
        permission: typing.Optional[PermissionConfig] = OMIT,
        tools: typing.Optional[typing.Dict[str, bool]] = OMIT,
        enterprise: typing.Optional[ConfigEnterprise] = OMIT,
        compaction: typing.Optional[ConfigCompaction] = OMIT,
        experimental: typing.Optional[ConfigExperimental] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Config]:
        """
        Update OpenCode configuration settings and preferences.

        Parameters
        ----------
        directory : typing.Optional[str]

        schema : typing.Optional[str]
            JSON schema reference for configuration validation

        theme : typing.Optional[str]
            Theme name to use for the interface

        keybinds : typing.Optional[KeybindsConfig]

        log_level : typing.Optional[LogLevel]

        tui : typing.Optional[ConfigTui]
            TUI specific settings

        server : typing.Optional[ServerConfig]

        command : typing.Optional[typing.Dict[str, ConfigCommandValue]]
            Command configuration, see https://claudius.to/docs/commands

        watcher : typing.Optional[ConfigWatcher]

        plugin : typing.Optional[typing.Sequence[str]]

        snapshot : typing.Optional[bool]

        share : typing.Optional[ConfigShare]
            Control sharing behavior:'manual' allows manual sharing via commands, 'auto' enables automatic sharing, 'disabled' disables all sharing

        autoshare : typing.Optional[bool]
            @deprecated Use 'share' field instead. Share newly created sessions automatically

        autoupdate : typing.Optional[ConfigAutoupdate]
            Automatically update to the latest version. Set to true to auto-update, false to disable, or 'notify' to show update notifications

        disabled_providers : typing.Optional[typing.Sequence[str]]
            Disable providers that are loaded automatically

        enabled_providers : typing.Optional[typing.Sequence[str]]
            When set, ONLY these providers will be enabled. All other providers will be ignored

        model : typing.Optional[str]
            Model to use in the format of provider/model, eg anthropic/claude-2

        small_model : typing.Optional[str]
            Small model to use for tasks like title generation in the format of provider/model

        default_agent : typing.Optional[str]
            Default agent to use when none is specified. Must be a primary agent. Falls back to 'build' if not set or if the specified agent is invalid.

        username : typing.Optional[str]
            Custom username to display in conversations instead of system username

        mode : typing.Optional[ConfigMode]
            @deprecated Use `agent` field instead.

        agent : typing.Optional[ConfigAgent]
            Agent configuration, see https://claudius.to/docs/agent

        provider : typing.Optional[typing.Dict[str, ProviderConfig]]
            Custom provider configurations and model overrides

        mcp : typing.Optional[typing.Dict[str, ConfigMcpValue]]
            MCP (Model Context Protocol) server configurations

        formatter : typing.Optional[ConfigFormatter]

        lsp : typing.Optional[ConfigLsp]

        instructions : typing.Optional[typing.Sequence[str]]
            Additional instruction files or patterns to include

        layout : typing.Optional[LayoutConfig]

        permission : typing.Optional[PermissionConfig]

        tools : typing.Optional[typing.Dict[str, bool]]

        enterprise : typing.Optional[ConfigEnterprise]

        compaction : typing.Optional[ConfigCompaction]

        experimental : typing.Optional[ConfigExperimental]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Config]
            Successfully updated config
        """
        _response = await self._client_wrapper.httpx_client.request(
            "config",
            method="PATCH",
            params={
                "directory": directory,
            },
            json={
                "$schema": schema,
                "theme": theme,
                "keybinds": convert_and_respect_annotation_metadata(
                    object_=keybinds, annotation=KeybindsConfig, direction="write"
                ),
                "logLevel": log_level,
                "tui": convert_and_respect_annotation_metadata(object_=tui, annotation=ConfigTui, direction="write"),
                "server": convert_and_respect_annotation_metadata(
                    object_=server, annotation=ServerConfig, direction="write"
                ),
                "command": convert_and_respect_annotation_metadata(
                    object_=command, annotation=typing.Dict[str, ConfigCommandValue], direction="write"
                ),
                "watcher": convert_and_respect_annotation_metadata(
                    object_=watcher, annotation=ConfigWatcher, direction="write"
                ),
                "plugin": plugin,
                "snapshot": snapshot,
                "share": share,
                "autoshare": autoshare,
                "autoupdate": convert_and_respect_annotation_metadata(
                    object_=autoupdate, annotation=ConfigAutoupdate, direction="write"
                ),
                "disabled_providers": disabled_providers,
                "enabled_providers": enabled_providers,
                "model": model,
                "small_model": small_model,
                "default_agent": default_agent,
                "username": username,
                "mode": convert_and_respect_annotation_metadata(object_=mode, annotation=ConfigMode, direction="write"),
                "agent": convert_and_respect_annotation_metadata(
                    object_=agent, annotation=ConfigAgent, direction="write"
                ),
                "provider": convert_and_respect_annotation_metadata(
                    object_=provider, annotation=typing.Dict[str, ProviderConfig], direction="write"
                ),
                "mcp": convert_and_respect_annotation_metadata(
                    object_=mcp, annotation=typing.Dict[str, ConfigMcpValue], direction="write"
                ),
                "formatter": convert_and_respect_annotation_metadata(
                    object_=formatter, annotation=ConfigFormatter, direction="write"
                ),
                "lsp": convert_and_respect_annotation_metadata(object_=lsp, annotation=ConfigLsp, direction="write"),
                "instructions": instructions,
                "layout": layout,
                "permission": convert_and_respect_annotation_metadata(
                    object_=permission, annotation=PermissionConfig, direction="write"
                ),
                "tools": tools,
                "enterprise": convert_and_respect_annotation_metadata(
                    object_=enterprise, annotation=ConfigEnterprise, direction="write"
                ),
                "compaction": convert_and_respect_annotation_metadata(
                    object_=compaction, annotation=ConfigCompaction, direction="write"
                ),
                "experimental": convert_and_respect_annotation_metadata(
                    object_=experimental, annotation=ConfigExperimental, direction="write"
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
                    Config,
                    parse_obj_as(
                        type_=Config,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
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

    async def instance_dispose(
        self, *, directory: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[bool]:
        """
        Clean up and dispose the current OpenCode instance, releasing all resources.

        Parameters
        ----------
        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[bool]
            Instance disposed
        """
        _response = await self._client_wrapper.httpx_client.request(
            "instance/dispose",
            method="POST",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    bool,
                    parse_obj_as(
                        type_=bool,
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

    async def path_get(
        self, *, directory: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Path]:
        """
        Retrieve the current working directory and related path information for the OpenCode instance.

        Parameters
        ----------
        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Path]
            Path
        """
        _response = await self._client_wrapper.httpx_client.request(
            "path",
            method="GET",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Path,
                    parse_obj_as(
                        type_=Path,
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

    async def worktree_list(
        self, *, directory: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[str]]:
        """
        List all sandbox worktrees for the current project.

        Parameters
        ----------
        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[str]]
            List of worktree directories
        """
        _response = await self._client_wrapper.httpx_client.request(
            "experimental/worktree",
            method="GET",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[str],
                    parse_obj_as(
                        type_=typing.List[str],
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

    async def worktree_create(
        self,
        *,
        directory: typing.Optional[str] = None,
        name: typing.Optional[str] = OMIT,
        start_command: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Worktree]:
        """
        Create a new git worktree for the current project.

        Parameters
        ----------
        directory : typing.Optional[str]

        name : typing.Optional[str]

        start_command : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Worktree]
            Worktree created
        """
        _response = await self._client_wrapper.httpx_client.request(
            "experimental/worktree",
            method="POST",
            params={
                "directory": directory,
            },
            json={
                "name": name,
                "startCommand": start_command,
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
                    Worktree,
                    parse_obj_as(
                        type_=Worktree,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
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

    async def worktree_remove(
        self,
        *,
        worktree_remove_input_directory: str,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[bool]:
        """
        Remove a git worktree and delete its branch.

        Parameters
        ----------
        worktree_remove_input_directory : str

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[bool]
            Worktree removed
        """
        _response = await self._client_wrapper.httpx_client.request(
            "experimental/worktree",
            method="DELETE",
            params={
                "directory": directory,
            },
            json={
                "directory": worktree_remove_input_directory,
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
                    bool,
                    parse_obj_as(
                        type_=bool,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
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

    async def worktree_reset(
        self,
        *,
        worktree_reset_input_directory: str,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[bool]:
        """
        Reset a worktree branch to the primary default branch.

        Parameters
        ----------
        worktree_reset_input_directory : str

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[bool]
            Worktree reset
        """
        _response = await self._client_wrapper.httpx_client.request(
            "experimental/worktree/reset",
            method="POST",
            params={
                "directory": directory,
            },
            json={
                "directory": worktree_reset_input_directory,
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
                    bool,
                    parse_obj_as(
                        type_=bool,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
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

    async def vcs_get(
        self, *, directory: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[VcsInfo]:
        """
        Retrieve version control system (VCS) information for the current project, such as git branch.

        Parameters
        ----------
        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[VcsInfo]
            VCS info
        """
        _response = await self._client_wrapper.httpx_client.request(
            "vcs",
            method="GET",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    VcsInfo,
                    parse_obj_as(
                        type_=VcsInfo,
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

    async def session_list(
        self,
        *,
        directory: typing.Optional[str] = None,
        start: typing.Optional[float] = None,
        search: typing.Optional[str] = None,
        limit: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[Session]]:
        """
        Get a list of all OpenCode sessions, sorted by most recently updated.

        Parameters
        ----------
        directory : typing.Optional[str]

        start : typing.Optional[float]
            Filter sessions updated on or after this timestamp (milliseconds since epoch)

        search : typing.Optional[str]
            Filter sessions by title (case-insensitive)

        limit : typing.Optional[float]
            Maximum number of sessions to return

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[Session]]
            List of sessions
        """
        _response = await self._client_wrapper.httpx_client.request(
            "session",
            method="GET",
            params={
                "directory": directory,
                "start": start,
                "search": search,
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Session],
                    parse_obj_as(
                        type_=typing.List[Session],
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

    async def session_create(
        self,
        *,
        directory: typing.Optional[str] = None,
        parent_id: typing.Optional[str] = OMIT,
        title: typing.Optional[str] = OMIT,
        permission: typing.Optional[PermissionRuleset] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Session]:
        """
        Create a new OpenCode session for interacting with AI assistants and managing conversations.

        Parameters
        ----------
        directory : typing.Optional[str]

        parent_id : typing.Optional[str]

        title : typing.Optional[str]

        permission : typing.Optional[PermissionRuleset]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Session]
            Successfully created session
        """
        _response = await self._client_wrapper.httpx_client.request(
            "session",
            method="POST",
            params={
                "directory": directory,
            },
            json={
                "parentID": parent_id,
                "title": title,
                "permission": convert_and_respect_annotation_metadata(
                    object_=permission, annotation=PermissionRuleset, direction="write"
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
                    Session,
                    parse_obj_as(
                        type_=Session,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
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

    async def session_status(
        self, *, directory: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Dict[str, SessionStatus]]:
        """
        Retrieve the current status of all sessions, including active, idle, and completed states.

        Parameters
        ----------
        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Dict[str, SessionStatus]]
            Get session status
        """
        _response = await self._client_wrapper.httpx_client.request(
            "session/status",
            method="GET",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Dict[str, SessionStatus],
                    parse_obj_as(
                        type_=typing.Dict[str, SessionStatus],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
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

    async def session_delete(
        self,
        session_id: str,
        *,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[bool]:
        """
        Delete a session and permanently remove all associated data, including messages and history.

        Parameters
        ----------
        session_id : str

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[bool]
            Successfully deleted session
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"session/{encode_path_param(session_id)}",
            method="DELETE",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    bool,
                    parse_obj_as(
                        type_=bool,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    async def session_update(
        self,
        session_id: str,
        *,
        directory: typing.Optional[str] = None,
        title: typing.Optional[str] = OMIT,
        time: typing.Optional[SessionUpdateRequestTime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Session]:
        """
        Update properties of an existing session, such as title or other metadata.

        Parameters
        ----------
        session_id : str

        directory : typing.Optional[str]

        title : typing.Optional[str]

        time : typing.Optional[SessionUpdateRequestTime]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Session]
            Successfully updated session
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"session/{encode_path_param(session_id)}",
            method="PATCH",
            params={
                "directory": directory,
            },
            json={
                "title": title,
                "time": convert_and_respect_annotation_metadata(
                    object_=time, annotation=SessionUpdateRequestTime, direction="write"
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
                    Session,
                    parse_obj_as(
                        type_=Session,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    async def session_todo(
        self,
        session_id: str,
        *,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[Todo]]:
        """
        Retrieve the todo list associated with a specific session, showing tasks and action items.

        Parameters
        ----------
        session_id : str
            Session ID

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[Todo]]
            Todo list
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"session/{encode_path_param(session_id)}/todo",
            method="GET",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Todo],
                    parse_obj_as(
                        type_=typing.List[Todo],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    async def session_init(
        self,
        session_id: str,
        *,
        model_id: str,
        provider_id: str,
        message_id: str,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[bool]:
        """
        Analyze the current application and create an AGENTS.md file with project-specific agent configurations.

        Parameters
        ----------
        session_id : str
            Session ID

        model_id : str

        provider_id : str

        message_id : str

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[bool]
            200
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"session/{encode_path_param(session_id)}/init",
            method="POST",
            params={
                "directory": directory,
            },
            json={
                "modelID": model_id,
                "providerID": provider_id,
                "messageID": message_id,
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
                    bool,
                    parse_obj_as(
                        type_=bool,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    async def session_fork(
        self,
        session_id: str,
        *,
        message_id: str,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Session]:
        """
        Create a new session by forking an existing session at a specific message point.

        Parameters
        ----------
        session_id : str

        message_id : str

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Session]
            200
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"session/{encode_path_param(session_id)}/fork",
            method="POST",
            params={
                "directory": directory,
            },
            json={
                "messageID": message_id,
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
                    Session,
                    parse_obj_as(
                        type_=Session,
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

    async def session_abort(
        self,
        session_id: str,
        *,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[bool]:
        """
        Abort an active session and stop any ongoing AI processing or command execution.

        Parameters
        ----------
        session_id : str

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[bool]
            Aborted session
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"session/{encode_path_param(session_id)}/abort",
            method="POST",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    bool,
                    parse_obj_as(
                        type_=bool,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    async def session_share(
        self,
        session_id: str,
        *,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Session]:
        """
        Create a shareable link for a session, allowing others to view the conversation.

        Parameters
        ----------
        session_id : str

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Session]
            Successfully shared session
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"session/{encode_path_param(session_id)}/share",
            method="POST",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Session,
                    parse_obj_as(
                        type_=Session,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    async def session_unshare(
        self,
        session_id: str,
        *,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Session]:
        """
        Remove the shareable link for a session, making it private again.

        Parameters
        ----------
        session_id : str

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Session]
            Successfully unshared session
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"session/{encode_path_param(session_id)}/share",
            method="DELETE",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Session,
                    parse_obj_as(
                        type_=Session,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    async def session_diff(
        self,
        session_id: str,
        *,
        directory: typing.Optional[str] = None,
        message_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[FileDiff]]:
        """
        Get all file changes (diffs) made during this session.

        Parameters
        ----------
        session_id : str
            Session ID

        directory : typing.Optional[str]

        message_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[FileDiff]]
            List of diffs
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"session/{encode_path_param(session_id)}/diff",
            method="GET",
            params={
                "directory": directory,
                "messageID": message_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[FileDiff],
                    parse_obj_as(
                        type_=typing.List[FileDiff],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    async def session_summarize(
        self,
        session_id: str,
        *,
        provider_id: str,
        model_id: str,
        directory: typing.Optional[str] = None,
        auto: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[bool]:
        """
        Generate a concise summary of the session using AI compaction to preserve key information.

        Parameters
        ----------
        session_id : str
            Session ID

        provider_id : str

        model_id : str

        directory : typing.Optional[str]

        auto : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[bool]
            Summarized session
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"session/{encode_path_param(session_id)}/summarize",
            method="POST",
            params={
                "directory": directory,
            },
            json={
                "providerID": provider_id,
                "modelID": model_id,
                "auto": auto,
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
                    bool,
                    parse_obj_as(
                        type_=bool,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    async def session_messages(
        self,
        session_id: str,
        *,
        directory: typing.Optional[str] = None,
        limit: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[SessionMessagesResponseItem]]:
        """
        Retrieve all messages in a session, including user prompts and AI responses.

        Parameters
        ----------
        session_id : str
            Session ID

        directory : typing.Optional[str]

        limit : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[SessionMessagesResponseItem]]
            List of messages
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"session/{encode_path_param(session_id)}/message",
            method="GET",
            params={
                "directory": directory,
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[SessionMessagesResponseItem],
                    parse_obj_as(
                        type_=typing.List[SessionMessagesResponseItem],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    async def session_prompt(
        self,
        session_id: str,
        *,
        parts: typing.Sequence[SessionPromptRequestPartsItem],
        directory: typing.Optional[str] = None,
        message_id: typing.Optional[str] = OMIT,
        model: typing.Optional[SessionPromptRequestModel] = OMIT,
        permission_mode: typing.Optional[SessionPromptRequestPermissionMode] = OMIT,
        variant: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SessionPromptResponse]:
        """
        Create and send a new message to a session, streaming the AI response.

        Parameters
        ----------
        session_id : str
            Session ID

        parts : typing.Sequence[SessionPromptRequestPartsItem]

        directory : typing.Optional[str]

        message_id : typing.Optional[str]

        model : typing.Optional[SessionPromptRequestModel]

        permission_mode : typing.Optional[SessionPromptRequestPermissionMode]

        variant : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SessionPromptResponse]
            Created message
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"session/{encode_path_param(session_id)}/message",
            method="POST",
            params={
                "directory": directory,
            },
            json={
                "messageID": message_id,
                "model": convert_and_respect_annotation_metadata(
                    object_=model, annotation=SessionPromptRequestModel, direction="write"
                ),
                "permissionMode": permission_mode,
                "variant": variant,
                "parts": convert_and_respect_annotation_metadata(
                    object_=parts, annotation=typing.Sequence[SessionPromptRequestPartsItem], direction="write"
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
                    SessionPromptResponse,
                    parse_obj_as(
                        type_=SessionPromptResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    async def session_message(
        self,
        session_id: str,
        message_id: str,
        *,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SessionMessageResponse]:
        """
        Retrieve a specific message from a session by its message ID.

        Parameters
        ----------
        session_id : str
            Session ID

        message_id : str
            Message ID

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SessionMessageResponse]
            Message
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"session/{encode_path_param(session_id)}/message/{encode_path_param(message_id)}",
            method="GET",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SessionMessageResponse,
                    parse_obj_as(
                        type_=SessionMessageResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    async def part_delete(
        self,
        session_id: str,
        message_id: str,
        part_id: str,
        *,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[bool]:
        """
        Delete a part from a message

        Parameters
        ----------
        session_id : str
            Session ID

        message_id : str
            Message ID

        part_id : str
            Part ID

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[bool]
            Successfully deleted part
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"session/{encode_path_param(session_id)}/message/{encode_path_param(message_id)}/part/{encode_path_param(part_id)}",
            method="DELETE",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    bool,
                    parse_obj_as(
                        type_=bool,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    async def part_update(
        self,
        session_id: str,
        message_id: str,
        part_id: str,
        *,
        request: Part,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Part]:
        """
        Update a part in a message

        Parameters
        ----------
        session_id : str
            Session ID

        message_id : str
            Message ID

        part_id : str
            Part ID

        request : Part

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Part]
            Successfully updated part
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"session/{encode_path_param(session_id)}/message/{encode_path_param(message_id)}/part/{encode_path_param(part_id)}",
            method="PATCH",
            params={
                "directory": directory,
            },
            json=convert_and_respect_annotation_metadata(object_=request, annotation=Part, direction="write"),
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Part,
                    parse_obj_as(
                        type_=Part,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    async def session_prompt_async(
        self,
        session_id: str,
        *,
        parts: typing.Sequence[SessionPromptAsyncRequestPartsItem],
        directory: typing.Optional[str] = None,
        message_id: typing.Optional[str] = OMIT,
        model: typing.Optional[SessionPromptAsyncRequestModel] = OMIT,
        permission_mode: typing.Optional[SessionPromptAsyncRequestPermissionMode] = OMIT,
        variant: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Create and send a new message to a session asynchronously, starting the session if needed and returning immediately.

        Parameters
        ----------
        session_id : str
            Session ID

        parts : typing.Sequence[SessionPromptAsyncRequestPartsItem]

        directory : typing.Optional[str]

        message_id : typing.Optional[str]

        model : typing.Optional[SessionPromptAsyncRequestModel]

        permission_mode : typing.Optional[SessionPromptAsyncRequestPermissionMode]

        variant : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"session/{encode_path_param(session_id)}/prompt_async",
            method="POST",
            params={
                "directory": directory,
            },
            json={
                "messageID": message_id,
                "model": convert_and_respect_annotation_metadata(
                    object_=model, annotation=SessionPromptAsyncRequestModel, direction="write"
                ),
                "permissionMode": permission_mode,
                "variant": variant,
                "parts": convert_and_respect_annotation_metadata(
                    object_=parts, annotation=typing.Sequence[SessionPromptAsyncRequestPartsItem], direction="write"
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
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    async def session_command(
        self,
        session_id: str,
        *,
        arguments: str,
        command: str,
        directory: typing.Optional[str] = None,
        message_id: typing.Optional[str] = OMIT,
        permission_mode: typing.Optional[SessionCommandRequestPermissionMode] = OMIT,
        model: typing.Optional[str] = OMIT,
        variant: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SessionCommandResponse]:
        """
        Send a new command to a session for execution by the AI assistant.

        Parameters
        ----------
        session_id : str
            Session ID

        arguments : str

        command : str

        directory : typing.Optional[str]

        message_id : typing.Optional[str]

        permission_mode : typing.Optional[SessionCommandRequestPermissionMode]

        model : typing.Optional[str]

        variant : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SessionCommandResponse]
            Created message
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"session/{encode_path_param(session_id)}/command",
            method="POST",
            params={
                "directory": directory,
            },
            json={
                "messageID": message_id,
                "permissionMode": permission_mode,
                "model": model,
                "arguments": arguments,
                "command": command,
                "variant": variant,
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
                    SessionCommandResponse,
                    parse_obj_as(
                        type_=SessionCommandResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    async def session_shell(
        self,
        session_id: str,
        *,
        command: str,
        directory: typing.Optional[str] = None,
        permission_mode: typing.Optional[SessionShellRequestPermissionMode] = OMIT,
        model: typing.Optional[SessionShellRequestModel] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[AssistantMessage]:
        """
        Execute a shell command within the session context and return the AI's response.

        Parameters
        ----------
        session_id : str
            Session ID

        command : str

        directory : typing.Optional[str]

        permission_mode : typing.Optional[SessionShellRequestPermissionMode]

        model : typing.Optional[SessionShellRequestModel]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AssistantMessage]
            Created message
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"session/{encode_path_param(session_id)}/shell",
            method="POST",
            params={
                "directory": directory,
            },
            json={
                "permissionMode": permission_mode,
                "model": convert_and_respect_annotation_metadata(
                    object_=model, annotation=SessionShellRequestModel, direction="write"
                ),
                "command": command,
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
                    AssistantMessage,
                    parse_obj_as(
                        type_=AssistantMessage,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    async def session_revert(
        self,
        session_id: str,
        *,
        message_id: str,
        directory: typing.Optional[str] = None,
        part_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Session]:
        """
        Revert a specific message in a session, undoing its effects and restoring the previous state.

        Parameters
        ----------
        session_id : str

        message_id : str

        directory : typing.Optional[str]

        part_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Session]
            Updated session
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"session/{encode_path_param(session_id)}/revert",
            method="POST",
            params={
                "directory": directory,
            },
            json={
                "messageID": message_id,
                "partID": part_id,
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
                    Session,
                    parse_obj_as(
                        type_=Session,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    async def session_unrevert(
        self,
        session_id: str,
        *,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Session]:
        """
        Restore all previously reverted messages in a session.

        Parameters
        ----------
        session_id : str

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Session]
            Updated session
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"session/{encode_path_param(session_id)}/unrevert",
            method="POST",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Session,
                    parse_obj_as(
                        type_=Session,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    async def permission_respond(
        self,
        session_id: str,
        permission_id: str,
        *,
        response: PermissionRespondRequestResponse,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[bool]:
        """
        Approve or deny a permission request from the AI assistant.

        Parameters
        ----------
        session_id : str

        permission_id : str

        response : PermissionRespondRequestResponse

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[bool]
            Permission processed successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"session/{encode_path_param(session_id)}/permissions/{encode_path_param(permission_id)}",
            method="POST",
            params={
                "directory": directory,
            },
            json={
                "response": response,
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
                    bool,
                    parse_obj_as(
                        type_=bool,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    async def permission_reply(
        self,
        request_id: str,
        *,
        reply: PermissionReplyRequestReply,
        directory: typing.Optional[str] = None,
        message: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[bool]:
        """
        Approve or deny a permission request from the AI assistant.

        Parameters
        ----------
        request_id : str

        reply : PermissionReplyRequestReply

        directory : typing.Optional[str]

        message : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[bool]
            Permission processed successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"permission/{encode_path_param(request_id)}/reply",
            method="POST",
            params={
                "directory": directory,
            },
            json={
                "reply": reply,
                "message": message,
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
                    bool,
                    parse_obj_as(
                        type_=bool,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    async def permission_list(
        self, *, directory: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[PermissionRequest]]:
        """
        Get all pending permission requests across all sessions.

        Parameters
        ----------
        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[PermissionRequest]]
            List of pending permissions
        """
        _response = await self._client_wrapper.httpx_client.request(
            "permission",
            method="GET",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[PermissionRequest],
                    parse_obj_as(
                        type_=typing.List[PermissionRequest],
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

    async def question_list(
        self, *, directory: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[QuestionRequest]]:
        """
        Get all pending question requests across all sessions.

        Parameters
        ----------
        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[QuestionRequest]]
            List of pending questions
        """
        _response = await self._client_wrapper.httpx_client.request(
            "question",
            method="GET",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[QuestionRequest],
                    parse_obj_as(
                        type_=typing.List[QuestionRequest],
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

    async def question_reply(
        self,
        request_id: str,
        *,
        answers: typing.Sequence[QuestionAnswer],
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[bool]:
        """
        Provide answers to a question request from the AI assistant.

        Parameters
        ----------
        request_id : str

        answers : typing.Sequence[QuestionAnswer]
            User answers in order of questions (each answer is an array of selected labels)

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[bool]
            Question answered successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"question/{encode_path_param(request_id)}/reply",
            method="POST",
            params={
                "directory": directory,
            },
            json={
                "answers": answers,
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
                    bool,
                    parse_obj_as(
                        type_=bool,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    async def question_reject(
        self,
        request_id: str,
        *,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[bool]:
        """
        Reject a question request from the AI assistant.

        Parameters
        ----------
        request_id : str

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[bool]
            Question rejected successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"question/{encode_path_param(request_id)}/reject",
            method="POST",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    bool,
                    parse_obj_as(
                        type_=bool,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    async def plan_list(
        self, *, directory: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[PlanRequest]]:
        """
        Get all pending plan approval requests across all sessions.

        Parameters
        ----------
        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[PlanRequest]]
            List of pending plan approvals
        """
        _response = await self._client_wrapper.httpx_client.request(
            "plan",
            method="GET",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[PlanRequest],
                    parse_obj_as(
                        type_=typing.List[PlanRequest],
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

    async def plan_approve(
        self,
        request_id: str,
        *,
        directory: typing.Optional[str] = None,
        permission_mode: typing.Optional[PlanApproveRequestPermissionMode] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[bool]:
        """
        Approve a plan from the AI assistant.

        Parameters
        ----------
        request_id : str

        directory : typing.Optional[str]

        permission_mode : typing.Optional[PlanApproveRequestPermissionMode]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[bool]
            Plan approved successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"plan/{encode_path_param(request_id)}/approve",
            method="POST",
            params={
                "directory": directory,
            },
            json={
                "permissionMode": permission_mode,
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
                    bool,
                    parse_obj_as(
                        type_=bool,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    async def plan_reject(
        self,
        request_id: str,
        *,
        directory: typing.Optional[str] = None,
        message: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[bool]:
        """
        Reject a plan from the AI assistant.

        Parameters
        ----------
        request_id : str

        directory : typing.Optional[str]

        message : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[bool]
            Plan rejected successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"plan/{encode_path_param(request_id)}/reject",
            method="POST",
            params={
                "directory": directory,
            },
            json={
                "message": message,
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
                    bool,
                    parse_obj_as(
                        type_=bool,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    async def command_list(
        self, *, directory: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[Command]]:
        """
        Get a list of all available commands in the OpenCode system.

        Parameters
        ----------
        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[Command]]
            List of commands
        """
        _response = await self._client_wrapper.httpx_client.request(
            "command",
            method="GET",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Command],
                    parse_obj_as(
                        type_=typing.List[Command],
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

    async def config_providers(
        self, *, directory: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ConfigProvidersResponse]:
        """
        Get a list of all configured AI providers and their models.

        Parameters
        ----------
        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ConfigProvidersResponse]
            List of providers
        """
        _response = await self._client_wrapper.httpx_client.request(
            "config/providers",
            method="GET",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ConfigProvidersResponse,
                    parse_obj_as(
                        type_=ConfigProvidersResponse,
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

    async def config_models(
        self, *, directory: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ConfigModelsResponse]:
        """
        Get available models and the default model.

        Parameters
        ----------
        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ConfigModelsResponse]
            List of models
        """
        _response = await self._client_wrapper.httpx_client.request(
            "config/models",
            method="GET",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ConfigModelsResponse,
                    parse_obj_as(
                        type_=ConfigModelsResponse,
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

    async def models_list(
        self, *, directory: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[Model]]:
        """
        Get available Claude models

        Parameters
        ----------
        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[Model]]
            List of models
        """
        _response = await self._client_wrapper.httpx_client.request(
            "models",
            method="GET",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Model],
                    parse_obj_as(
                        type_=typing.List[Model],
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

    async def provider_list(
        self, *, directory: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ProviderListResponse]:
        """
        Get available AI providers (Anthropic only for Claude SDK)

        Parameters
        ----------
        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ProviderListResponse]
            List of providers
        """
        _response = await self._client_wrapper.httpx_client.request(
            "provider",
            method="GET",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ProviderListResponse,
                    parse_obj_as(
                        type_=ProviderListResponse,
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

    async def provider_auth(
        self, *, directory: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Dict[str, typing.List[ProviderAuthResponseValueItem]]]:
        """
        Get available authentication methods for providers

        Parameters
        ----------
        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Dict[str, typing.List[ProviderAuthResponseValueItem]]]
            Auth methods by provider
        """
        _response = await self._client_wrapper.httpx_client.request(
            "provider/auth",
            method="GET",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Dict[str, typing.List[ProviderAuthResponseValueItem]],
                    parse_obj_as(
                        type_=typing.Dict[str, typing.List[ProviderAuthResponseValueItem]],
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

    async def find_text(
        self,
        *,
        pattern: str,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[FindTextResponseItem]]:
        """
        Search for text patterns across files in the project using ripgrep.

        Parameters
        ----------
        pattern : str

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[FindTextResponseItem]]
            Matches
        """
        _response = await self._client_wrapper.httpx_client.request(
            "find",
            method="GET",
            params={
                "directory": directory,
                "pattern": pattern,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[FindTextResponseItem],
                    parse_obj_as(
                        type_=typing.List[FindTextResponseItem],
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

    async def find_files(
        self,
        *,
        query: str,
        directory: typing.Optional[str] = None,
        dirs: typing.Optional[FindFilesRequestDirs] = None,
        type: typing.Optional[FindFilesRequestType] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[str]]:
        """
        Search for files or directories by name or pattern in the project directory.

        Parameters
        ----------
        query : str

        directory : typing.Optional[str]

        dirs : typing.Optional[FindFilesRequestDirs]

        type : typing.Optional[FindFilesRequestType]

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[str]]
            File paths
        """
        _response = await self._client_wrapper.httpx_client.request(
            "find/file",
            method="GET",
            params={
                "directory": directory,
                "query": query,
                "dirs": dirs,
                "type": type,
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[str],
                    parse_obj_as(
                        type_=typing.List[str],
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

    async def find_symbols(
        self,
        *,
        query: str,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[Symbol]]:
        """
        Search for workspace symbols like functions, classes, and variables using LSP.

        Parameters
        ----------
        query : str

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[Symbol]]
            Symbols
        """
        _response = await self._client_wrapper.httpx_client.request(
            "find/symbol",
            method="GET",
            params={
                "directory": directory,
                "query": query,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Symbol],
                    parse_obj_as(
                        type_=typing.List[Symbol],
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

    async def file_list(
        self,
        *,
        path: str,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[FileNode]]:
        """
        List files and directories in a specified path.

        Parameters
        ----------
        path : str

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[FileNode]]
            Files and directories
        """
        _response = await self._client_wrapper.httpx_client.request(
            "file",
            method="GET",
            params={
                "directory": directory,
                "path": path,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[FileNode],
                    parse_obj_as(
                        type_=typing.List[FileNode],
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

    async def file_read(
        self,
        *,
        path: str,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[FileContent]:
        """
        Read the content of a specified file.

        Parameters
        ----------
        path : str

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[FileContent]
            File content
        """
        _response = await self._client_wrapper.httpx_client.request(
            "file/content",
            method="GET",
            params={
                "directory": directory,
                "path": path,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FileContent,
                    parse_obj_as(
                        type_=FileContent,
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

    async def file_write(
        self,
        *,
        path: str,
        content: str,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[FileWriteResponse]:
        """
        Write content to a specified file.

        Parameters
        ----------
        path : str
            Path to the file

        content : str
            Content to write

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[FileWriteResponse]
            File written successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            "file/write",
            method="POST",
            params={
                "directory": directory,
            },
            json={
                "path": path,
                "content": content,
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
                    FileWriteResponse,
                    parse_obj_as(
                        type_=FileWriteResponse,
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

    async def file_status(
        self, *, directory: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[File]]:
        """
        Get the git status of all files in the project.

        Parameters
        ----------
        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[File]]
            File status
        """
        _response = await self._client_wrapper.httpx_client.request(
            "file/status",
            method="GET",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[File],
                    parse_obj_as(
                        type_=typing.List[File],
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

    async def git_status(
        self, *, directory: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GitStatus]:
        """
        Get full git status including staged, unstaged, and untracked files.

        Parameters
        ----------
        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GitStatus]
            Git status
        """
        _response = await self._client_wrapper.httpx_client.request(
            "git/status",
            method="GET",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GitStatus,
                    parse_obj_as(
                        type_=GitStatus,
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

    async def git_log(
        self,
        *,
        directory: typing.Optional[str] = None,
        limit: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[GitCommit]]:
        """
        Get recent commit history.

        Parameters
        ----------
        directory : typing.Optional[str]

        limit : typing.Optional[float]
            Maximum number of commits to return

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[GitCommit]]
            Commit history
        """
        _response = await self._client_wrapper.httpx_client.request(
            "git/log",
            method="GET",
            params={
                "directory": directory,
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[GitCommit],
                    parse_obj_as(
                        type_=typing.List[GitCommit],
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

    async def git_stage(
        self,
        *,
        files: typing.Sequence[str],
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GitStageResponse]:
        """
        Add files to the git staging area.

        Parameters
        ----------
        files : typing.Sequence[str]
            Array of file paths to stage

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GitStageResponse]
            Files staged successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            "git/stage",
            method="POST",
            params={
                "directory": directory,
            },
            json={
                "files": files,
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
                    GitStageResponse,
                    parse_obj_as(
                        type_=GitStageResponse,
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

    async def git_unstage(
        self,
        *,
        files: typing.Sequence[str],
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GitUnstageResponse]:
        """
        Remove files from the git staging area.

        Parameters
        ----------
        files : typing.Sequence[str]
            Array of file paths to unstage

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GitUnstageResponse]
            Files unstaged successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            "git/unstage",
            method="POST",
            params={
                "directory": directory,
            },
            json={
                "files": files,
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
                    GitUnstageResponse,
                    parse_obj_as(
                        type_=GitUnstageResponse,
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

    async def git_stage_all(
        self, *, directory: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GitStageAllResponse]:
        """
        Stage all modified, added, and deleted files.

        Parameters
        ----------
        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GitStageAllResponse]
            All changes staged successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            "git/stage-all",
            method="POST",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GitStageAllResponse,
                    parse_obj_as(
                        type_=GitStageAllResponse,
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

    async def git_unstage_all(
        self, *, directory: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GitUnstageAllResponse]:
        """
        Remove all files from the staging area.

        Parameters
        ----------
        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GitUnstageAllResponse]
            All changes unstaged successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            "git/unstage-all",
            method="POST",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GitUnstageAllResponse,
                    parse_obj_as(
                        type_=GitUnstageAllResponse,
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

    async def git_discard(
        self,
        *,
        files: typing.Sequence[str],
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GitDiscardResponse]:
        """
        Discard changes to files and revert to HEAD.

        Parameters
        ----------
        files : typing.Sequence[str]
            Array of file paths to discard

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GitDiscardResponse]
            Changes discarded successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            "git/discard",
            method="POST",
            params={
                "directory": directory,
            },
            json={
                "files": files,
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
                    GitDiscardResponse,
                    parse_obj_as(
                        type_=GitDiscardResponse,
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

    async def git_delete_untracked(
        self,
        *,
        files: typing.Sequence[str],
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GitDeleteUntrackedResponse]:
        """
        Delete untracked files from the working directory.

        Parameters
        ----------
        files : typing.Sequence[str]
            Array of untracked file paths to delete

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GitDeleteUntrackedResponse]
            Files deleted successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            "git/delete-untracked",
            method="POST",
            params={
                "directory": directory,
            },
            json={
                "files": files,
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
                    GitDeleteUntrackedResponse,
                    parse_obj_as(
                        type_=GitDeleteUntrackedResponse,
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

    async def git_commit(
        self,
        *,
        message: str,
        directory: typing.Optional[str] = None,
        amend: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GitCommitResult]:
        """
        Create a new commit with staged changes.

        Parameters
        ----------
        message : str
            Commit message

        directory : typing.Optional[str]

        amend : typing.Optional[bool]
            Whether to amend the last commit

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GitCommitResult]
            Commit created successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            "git/commit",
            method="POST",
            params={
                "directory": directory,
            },
            json={
                "message": message,
                "amend": amend,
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
                    GitCommitResult,
                    parse_obj_as(
                        type_=GitCommitResult,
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

    async def git_diff(
        self,
        *,
        file: str,
        directory: typing.Optional[str] = None,
        staged: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GitDiffResponse]:
        """
        Get the diff for a specific file.

        Parameters
        ----------
        file : str
            Path to the file

        directory : typing.Optional[str]

        staged : typing.Optional[bool]
            Whether to show staged changes

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GitDiffResponse]
            File diff
        """
        _response = await self._client_wrapper.httpx_client.request(
            "git/diff",
            method="GET",
            params={
                "directory": directory,
                "file": file,
                "staged": staged,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GitDiffResponse,
                    parse_obj_as(
                        type_=GitDiffResponse,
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

    async def git_show(
        self,
        *,
        file: str,
        directory: typing.Optional[str] = None,
        ref: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GitShowResponse]:
        """
        Get file content from a specific git ref (HEAD, index, or commit).

        Parameters
        ----------
        file : str
            Path to the file

        directory : typing.Optional[str]

        ref : typing.Optional[str]
            Git ref: HEAD, : (for staged), or commit hash

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GitShowResponse]
            File content
        """
        _response = await self._client_wrapper.httpx_client.request(
            "git/show",
            method="GET",
            params={
                "directory": directory,
                "file": file,
                "ref": ref,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GitShowResponse,
                    parse_obj_as(
                        type_=GitShowResponse,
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

    async def app_log(
        self,
        *,
        service: str,
        level: AppLogRequestLevel,
        message: str,
        directory: typing.Optional[str] = None,
        extra: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[bool]:
        """
        Write a log entry to the server logs with specified level and metadata.

        Parameters
        ----------
        service : str
            Service name for the log entry

        level : AppLogRequestLevel
            Log level

        message : str
            Log message

        directory : typing.Optional[str]

        extra : typing.Optional[typing.Dict[str, typing.Any]]
            Additional metadata for the log entry

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[bool]
            Log entry written successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            "log",
            method="POST",
            params={
                "directory": directory,
            },
            json={
                "service": service,
                "level": level,
                "message": message,
                "extra": extra,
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
                    bool,
                    parse_obj_as(
                        type_=bool,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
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

    async def app_permission_modes(
        self, *, directory: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[AppPermissionModesResponseItem]]:
        """
        Get a list of available permission modes (build, plan, auto-accept, bypass).

        Parameters
        ----------
        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[AppPermissionModesResponseItem]]
            List of permission modes
        """
        _response = await self._client_wrapper.httpx_client.request(
            "permission-modes",
            method="GET",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[AppPermissionModesResponseItem],
                    parse_obj_as(
                        type_=typing.List[AppPermissionModesResponseItem],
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

    async def mcp_status(
        self, *, directory: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Dict[str, McpStatus]]:
        """
        Get the status of all Model Context Protocol (MCP) servers.

        Parameters
        ----------
        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Dict[str, McpStatus]]
            MCP server status
        """
        _response = await self._client_wrapper.httpx_client.request(
            "mcp",
            method="GET",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Dict[str, McpStatus],
                    parse_obj_as(
                        type_=typing.Dict[str, McpStatus],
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

    async def mcp_add(
        self,
        *,
        name: str,
        config: McpAddRequestConfig,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.Dict[str, McpStatus]]:
        """
        Dynamically add a new Model Context Protocol (MCP) server to the system.

        Parameters
        ----------
        name : str

        config : McpAddRequestConfig

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Dict[str, McpStatus]]
            MCP server added successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            "mcp",
            method="POST",
            params={
                "directory": directory,
            },
            json={
                "name": name,
                "config": convert_and_respect_annotation_metadata(
                    object_=config, annotation=McpAddRequestConfig, direction="write"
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
                    typing.Dict[str, McpStatus],
                    parse_obj_as(
                        type_=typing.Dict[str, McpStatus],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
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

    async def mcp_auth_start(
        self,
        name: str,
        *,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[McpAuthStartResponse]:
        """
        Start OAuth authentication flow for a Model Context Protocol (MCP) server.

        Parameters
        ----------
        name : str

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[McpAuthStartResponse]
            OAuth flow started
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"mcp/{encode_path_param(name)}/auth",
            method="POST",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    McpAuthStartResponse,
                    parse_obj_as(
                        type_=McpAuthStartResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    async def mcp_auth_remove(
        self,
        name: str,
        *,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[McpAuthRemoveResponse]:
        """
        Remove OAuth credentials for an MCP server

        Parameters
        ----------
        name : str

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[McpAuthRemoveResponse]
            OAuth credentials removed
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"mcp/{encode_path_param(name)}/auth",
            method="DELETE",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    McpAuthRemoveResponse,
                    parse_obj_as(
                        type_=McpAuthRemoveResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    async def mcp_auth_callback(
        self,
        name: str,
        *,
        code: str,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[McpStatus]:
        """
        Complete OAuth authentication for a Model Context Protocol (MCP) server using the authorization code.

        Parameters
        ----------
        name : str

        code : str
            Authorization code from OAuth callback

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[McpStatus]
            OAuth authentication completed
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"mcp/{encode_path_param(name)}/auth/callback",
            method="POST",
            params={
                "directory": directory,
            },
            json={
                "code": code,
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
                    McpStatus,
                    parse_obj_as(
                        type_=McpStatus,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    async def mcp_auth_authenticate(
        self,
        name: str,
        *,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[McpStatus]:
        """
        Start OAuth flow and wait for callback (opens browser)

        Parameters
        ----------
        name : str

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[McpStatus]
            OAuth authentication completed
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"mcp/{encode_path_param(name)}/auth/authenticate",
            method="POST",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    McpStatus,
                    parse_obj_as(
                        type_=McpStatus,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    async def mcp_connect(
        self,
        name: str,
        *,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[bool]:
        """
        Connect an MCP server

        Parameters
        ----------
        name : str

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[bool]
            MCP server connected successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"mcp/{encode_path_param(name)}/connect",
            method="POST",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    bool,
                    parse_obj_as(
                        type_=bool,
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

    async def mcp_disconnect(
        self,
        name: str,
        *,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[bool]:
        """
        Disconnect an MCP server

        Parameters
        ----------
        name : str

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[bool]
            MCP server disconnected successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"mcp/{encode_path_param(name)}/disconnect",
            method="POST",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    bool,
                    parse_obj_as(
                        type_=bool,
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

    async def experimental_resource_list(
        self, *, directory: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Dict[str, McpResource]]:
        """
        Get all available MCP resources from connected servers. Optionally filter by name.

        Parameters
        ----------
        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Dict[str, McpResource]]
            MCP resources
        """
        _response = await self._client_wrapper.httpx_client.request(
            "experimental/resource",
            method="GET",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Dict[str, McpResource],
                    parse_obj_as(
                        type_=typing.Dict[str, McpResource],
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

    async def lsp_status(
        self, *, directory: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[LspStatus]]:
        """
        Get LSP server status

        Parameters
        ----------
        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[LspStatus]]
            LSP server status
        """
        _response = await self._client_wrapper.httpx_client.request(
            "lsp",
            method="GET",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[LspStatus],
                    parse_obj_as(
                        type_=typing.List[LspStatus],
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

    async def lsp_completion(
        self,
        *,
        path: str,
        line: float,
        character: float,
        directory: typing.Optional[str] = None,
        trigger_kind: typing.Optional[float] = OMIT,
        trigger_character: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.Optional[CompletionList]]:
        """
        Get code completion suggestions at a position

        Parameters
        ----------
        path : str
            File path

        line : float
            Line number (0-indexed)

        character : float
            Character offset (0-indexed)

        directory : typing.Optional[str]

        trigger_kind : typing.Optional[float]
            Trigger kind (1=Invoked, 2=TriggerCharacter, 3=Incomplete)

        trigger_character : typing.Optional[str]
            Trigger character

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Optional[CompletionList]]
            Completion items
        """
        _response = await self._client_wrapper.httpx_client.request(
            "lsp/completion",
            method="POST",
            params={
                "directory": directory,
            },
            json={
                "path": path,
                "line": line,
                "character": character,
                "triggerKind": trigger_kind,
                "triggerCharacter": trigger_character,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if _response is None or not _response.text.strip():
                return AsyncHttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Optional[CompletionList],
                    parse_obj_as(
                        type_=typing.Optional[CompletionList],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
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

    async def lsp_hover(
        self,
        *,
        path: str,
        line: float,
        character: float,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.Optional[typing.Any]]:
        """
        Get hover information at a position

        Parameters
        ----------
        path : str
            File path

        line : float
            Line number (0-indexed)

        character : float
            Character offset (0-indexed)

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Optional[typing.Any]]
            Hover information
        """
        _response = await self._client_wrapper.httpx_client.request(
            "lsp/hover",
            method="POST",
            params={
                "directory": directory,
            },
            json={
                "path": path,
                "line": line,
                "character": character,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if _response is None or not _response.text.strip():
                return AsyncHttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Optional[typing.Any],
                    parse_obj_as(
                        type_=typing.Optional[typing.Any],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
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

    async def lsp_definition(
        self,
        *,
        path: str,
        line: float,
        character: float,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[typing.Any]]:
        """
        Go to definition at a position

        Parameters
        ----------
        path : str
            File path

        line : float
            Line number (0-indexed)

        character : float
            Character offset (0-indexed)

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[typing.Any]]
            Definition locations
        """
        _response = await self._client_wrapper.httpx_client.request(
            "lsp/definition",
            method="POST",
            params={
                "directory": directory,
            },
            json={
                "path": path,
                "line": line,
                "character": character,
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
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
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

    async def lsp_document_open(
        self,
        *,
        path: str,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[LspDocumentOpenResponse]:
        """
        Notify LSP that a document was opened

        Parameters
        ----------
        path : str
            File path

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[LspDocumentOpenResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "lsp/document/open",
            method="POST",
            params={
                "directory": directory,
            },
            json={
                "path": path,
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
                    LspDocumentOpenResponse,
                    parse_obj_as(
                        type_=LspDocumentOpenResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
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

    async def lsp_document_change(
        self,
        *,
        path: str,
        text: str,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[LspDocumentChangeResponse]:
        """
        Notify LSP that a document changed

        Parameters
        ----------
        path : str
            File path

        text : str
            New file content

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[LspDocumentChangeResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "lsp/document/change",
            method="POST",
            params={
                "directory": directory,
            },
            json={
                "path": path,
                "text": text,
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
                    LspDocumentChangeResponse,
                    parse_obj_as(
                        type_=LspDocumentChangeResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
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

    async def lsp_document_save(
        self,
        *,
        path: str,
        directory: typing.Optional[str] = None,
        text: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[LspDocumentSaveResponse]:
        """
        Notify LSP that a document was saved

        Parameters
        ----------
        path : str
            File path

        directory : typing.Optional[str]

        text : typing.Optional[str]
            Saved content (optional)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[LspDocumentSaveResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "lsp/document/save",
            method="POST",
            params={
                "directory": directory,
            },
            json={
                "path": path,
                "text": text,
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
                    LspDocumentSaveResponse,
                    parse_obj_as(
                        type_=LspDocumentSaveResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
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

    async def lsp_document_close(
        self,
        *,
        path: str,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[LspDocumentCloseResponse]:
        """
        Notify LSP that a document was closed

        Parameters
        ----------
        path : str
            File path

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[LspDocumentCloseResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "lsp/document/close",
            method="POST",
            params={
                "directory": directory,
            },
            json={
                "path": path,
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
                    LspDocumentCloseResponse,
                    parse_obj_as(
                        type_=LspDocumentCloseResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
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

    async def lsp_diagnostics(
        self, *, directory: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Dict[str, typing.List[typing.Any]]]:
        """
        Get all diagnostics from LSP servers

        Parameters
        ----------
        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Dict[str, typing.List[typing.Any]]]
            Diagnostics by file path
        """
        _response = await self._client_wrapper.httpx_client.request(
            "lsp/diagnostics",
            method="GET",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Dict[str, typing.List[typing.Any]],
                    parse_obj_as(
                        type_=typing.Dict[str, typing.List[typing.Any]],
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

    async def formatter_status(
        self, *, directory: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[FormatterStatus]]:
        """
        Get formatter status

        Parameters
        ----------
        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[FormatterStatus]]
            Formatter status
        """
        _response = await self._client_wrapper.httpx_client.request(
            "formatter",
            method="GET",
            params={
                "directory": directory,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[FormatterStatus],
                    parse_obj_as(
                        type_=typing.List[FormatterStatus],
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

    async def auth_set(
        self,
        provider_id: str,
        *,
        request: Auth,
        directory: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[bool]:
        """
        Set authentication credentials

        Parameters
        ----------
        provider_id : str

        request : Auth

        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[bool]
            Successfully set authentication credentials
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"auth/{encode_path_param(provider_id)}",
            method="PUT",
            params={
                "directory": directory,
            },
            json=convert_and_respect_annotation_metadata(object_=request, annotation=Auth, direction="write"),
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    bool,
                    parse_obj_as(
                        type_=bool,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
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

    @contextlib.asynccontextmanager
    async def event_subscribe(
        self, *, directory: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[Event]]]:
        """
        Get events

        Parameters
        ----------
        directory : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[Event]]]
            Event stream
        """
        async with self._client_wrapper.httpx_client.stream(
            "event",
            method="GET",
            params={
                "directory": directory,
            },
            request_options=request_options,
        ) as _response:

            async def _stream() -> AsyncHttpResponse[typing.AsyncIterator[Event]]:
                try:
                    if 200 <= _response.status_code < 300:

                        async def _iter():
                            _event_source = EventSource(_response)
                            async for _sse in _event_source.aiter_sse():
                                if _sse.data == None:
                                    return
                                if len(_sse.data) == 0:
                                    continue
                                try:
                                    yield typing.cast(
                                        Event,
                                        parse_sse_obj(
                                            sse=_sse,
                                            type_=Event,
                                        ),
                                    )
                                except JSONDecodeError as e:
                                    warning(f"Skipping SSE event with invalid JSON: {e}, sse: {_sse!r}")
                                except (TypeError, ValueError, KeyError, AttributeError) as e:
                                    warning(
                                        f"Skipping SSE event due to model construction error: {type(e).__name__}: {e}, sse: {_sse!r}"
                                    )
                                except Exception as e:
                                    error(
                                        f"Unexpected error processing SSE event: {type(e).__name__}: {e}, sse: {_sse!r}"
                                    )
                            return

                        return AsyncHttpResponse(response=_response, data=_iter())
                    await _response.aread()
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

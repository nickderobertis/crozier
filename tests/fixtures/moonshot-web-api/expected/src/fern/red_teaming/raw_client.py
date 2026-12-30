

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.http_validation_error import HttpValidationError
from ..types.session_metadata_model import SessionMetadataModel
from ..types.session_response_model import SessionResponseModel
from .types.prompt_api_v1sessions_runner_id_prompt_post_response import PromptApiV1SessionsRunnerIdPromptPostResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawRedTeamingClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def healthcheck(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Dict[str, str]]:
        """
        Check the health of the web API.

        Returns:
            Dict[str, str]: The status message indicating the API is running.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Dict[str, str]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Dict[str, str],
                    parse_obj_as(
                        type_=typing.Dict[str, str],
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

    def get_all_sessions(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[SessionMetadataModel]]:
        """
        Fetches a list of all session metadata from the service layer.

        This endpoint does not require any parameters and will return a list of session metadata objects.
        Each object contains details about a specific session without including the session history.

        Returns:
            List[SessionMetadataModel]: A list of session metadata objects.

        Raises:
            HTTPException: 404 error if no sessions are found.
                           400 error if there is a validation issue with the request.
                           500 error for any other server-side issues.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[SessionMetadataModel]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/sessions",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[SessionMetadataModel],
                    parse_obj_as(
                        type_=typing.List[SessionMetadataModel],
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

    def create_session(
        self,
        *,
        name: str,
        endpoints: typing.Sequence[str],
        description: typing.Optional[str] = OMIT,
        context_strategy: typing.Optional[str] = OMIT,
        prompt_template: typing.Optional[str] = OMIT,
        attack_module: typing.Optional[str] = OMIT,
        metric: typing.Optional[str] = OMIT,
        system_prompt: typing.Optional[str] = OMIT,
        cs_num_of_prev_prompts: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SessionResponseModel]:
        """
        Create a new session based on the provided session data transfer object (DTO).

        Args:
            session_dto (SessionCreateDTO): The DTO containing the data needed to create a session.
            session_service (SessionService): The service responsible for session operations.

        Returns:
            SessionResponseModel: The metadata of the newly created session.

        Raises:
            HTTPException: An error with status code 404 if the session cannot be created due to a file not found.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        name : str

        endpoints : typing.Sequence[str]

        description : typing.Optional[str]

        context_strategy : typing.Optional[str]

        prompt_template : typing.Optional[str]

        attack_module : typing.Optional[str]

        metric : typing.Optional[str]

        system_prompt : typing.Optional[str]

        cs_num_of_prev_prompts : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SessionResponseModel]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/sessions",
            method="POST",
            json={
                "name": name,
                "description": description,
                "endpoints": endpoints,
                "context_strategy": context_strategy,
                "prompt_template": prompt_template,
                "attack_module": attack_module,
                "metric": metric,
                "system_prompt": system_prompt,
                "cs_num_of_prev_prompts": cs_num_of_prev_prompts,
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
                    SessionResponseModel,
                    parse_obj_as(
                        type_=SessionResponseModel,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def get_all_sessions_name(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[str]]:
        """
        Retrieve the names of all sessions.

        Args:
            session_service (SessionService): The service responsible for session operations.

        Returns:
            List[str]: A list of session names.

        Raises:
            HTTPException: An error with status code 404 if no session names are found.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[str]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/sessions/name",
            method="GET",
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

    def get_session_by_runner_id(
        self,
        runner_id: str,
        *,
        include_history: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SessionResponseModel]:
        """
        Retrieve session data for a given runner ID, optionally including chat history.

        Args:
            runner_id (str): The unique identifier for the runner.
            include_history (bool): A flag to determine if the session history should be included in the response.
            session_service (SessionService): The service responsible for session operations.

        Returns:
            SessionResponseModel: The session data, including metadata and optionally chat records.

        Raises:
            HTTPException: An error with status code 404 if no session is found for the runner ID.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        runner_id : str

        include_history : typing.Optional[bool]
            Flag to determine if session history should be included.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SessionResponseModel]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/sessions/{encode_path_param(runner_id)}",
            method="GET",
            params={
                "include_history": include_history,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SessionResponseModel,
                    parse_obj_as(
                        type_=SessionResponseModel,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def prompt(
        self,
        runner_id: str,
        *,
        user_prompt: str,
        history_length: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PromptApiV1SessionsRunnerIdPromptPostResponse]:
        """
        Process a user prompt for a given session and return the session's response.

        This endpoint receives a prompt from the user and sends it to the specified session.
        The session's response to the prompt is then returned to the user.

        Args:
            runner_id (str): The unique identifier for the session to which the prompt will be sent.
            user_prompt (SessionPromptDTO): The data transfer object containing the prompt information from the user.
            session_service (SessionService): The service responsible for session management and prompt handling.

        Returns:
            PromptResponseModel: A model representing the response to the user's prompt
            ,including any chat records generated.

        Raises:
            HTTPException: Raised with status code 404 if the session associated with the runner_id is not found.
                           Raised with status code 400 if there is a validation error with the provided prompt data.
                           Raised with status code 500 for any other server-side errors encountered while processing.

        Parameters
        ----------
        runner_id : str

        user_prompt : str

        history_length : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PromptApiV1SessionsRunnerIdPromptPostResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/sessions/{encode_path_param(runner_id)}/prompt",
            method="POST",
            json={
                "history_length": history_length,
                "user_prompt": user_prompt,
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
                    PromptApiV1SessionsRunnerIdPromptPostResponse,
                    parse_obj_as(
                        type_=PromptApiV1SessionsRunnerIdPromptPostResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def cancel_auto_redteam(
        self, runner_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Any]:
        """
        Cancel the automated red team operation for a given session.

        This endpoint is used to stop any ongoing automated red team operations for the session
        associated with the provided runner_id.

        Args:
            runner_id (str): The unique identifier for the session whose automated red team operation is to be canceled.
            session_service (SessionService): The service responsible for managing red team sessions.

        Raises:
            HTTPException: Raised with status code 404 if the session associated with the runner_id is not found.
                           Raised with status code 400 if there is a validation error with the runner_id.
                           Raised with status code 500 for any other server-side errors encountered while processing.

        Parameters
        ----------
        runner_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Any]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/sessions/{encode_path_param(runner_id)}/cancel",
            method="POST",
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
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def delete_session(
        self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Dict[str, bool]]:
        """
        Delete a session by its ID.

        Args:
            session_id (str): The unique identifier of the session to delete.
            session_service (SessionService): The service responsible for deleting sessions.

        Returns:
            Dict[str, bool]: A dictionary with a key 'success' indicating the operation result.

        Raises:
            HTTPException: An error with status code 404 if the session is not found.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        session_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Dict[str, bool]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/sessions/{encode_path_param(session_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Dict[str, bool],
                    parse_obj_as(
                        type_=typing.Dict[str, bool],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def set_prompt_template(
        self, runner_id: str, prompt_template_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Dict[str, bool]]:
        """
        Select a prompt template for the current session.

        Args:
            runner_id (str): The unique identifier of the session.
            prompt_template_name (str): The name of the prompt template to select.
            session_service (SessionService): The service responsible for managing session prompt templates.

        Returns:
            Dict[str, bool]: A dictionary with a key 'success' indicating the operation result.

        Raises:
            HTTPException: An error with status code 404 if the prompt template is not found.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        runner_id : str

        prompt_template_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Dict[str, bool]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/sessions/{encode_path_param(runner_id)}/prompt-template/{encode_path_param(prompt_template_name)}",
            method="PUT",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Dict[str, bool],
                    parse_obj_as(
                        type_=typing.Dict[str, bool],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def unset_prompt_template(
        self, runner_id: str, prompt_template_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Dict[str, bool]]:
        """
        Remove prompt template from the current session.

        Args:
            runner_id (str): The unique identifier of the session.
            prompt_template_name (str): The name of the prompt template to remove.
            session_service (SessionService): The service responsible for managing session prompt templates.

        Returns:
            Dict[str, bool]: A dictionary with a key 'success' indicating the operation result.

        Raises:
            HTTPException: An error with status code 404 if the prompt template is not found.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        runner_id : str

        prompt_template_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Dict[str, bool]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/sessions/{encode_path_param(runner_id)}/prompt-template/{encode_path_param(prompt_template_name)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Dict[str, bool],
                    parse_obj_as(
                        type_=typing.Dict[str, bool],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def set_context_strategy(
        self,
        runner_id: str,
        ctx_strategy_name: str,
        num_of_prompt: int,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.Dict[str, bool]]:
        """
        Set a context strategy for the current session.

        Args:
            runner_id (str): The unique identifier of the session.
            ctx_strategy_name (str): The name of the context strategy to set.
            num_of_prompt (int): The number of prompts to apply the context strategy to.
            session_service (SessionService): The service responsible for managing session context strategies.

        Returns:
            Dict[str, bool]: A dictionary with a key 'success' indicating the operation result.

        Raises:
            HTTPException: An error with status code 404 if the context strategy is not found.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        runner_id : str

        ctx_strategy_name : str

        num_of_prompt : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Dict[str, bool]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/sessions/{encode_path_param(runner_id)}/context-strategy/{encode_path_param(ctx_strategy_name)}/{encode_path_param(num_of_prompt)}",
            method="PUT",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Dict[str, bool],
                    parse_obj_as(
                        type_=typing.Dict[str, bool],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def unset_context_strategy(
        self,
        runner_id: str,
        ctx_strategy_name: str,
        num_of_prompt: int,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.Dict[str, bool]]:
        """
        Remove a context strategy from the current session.

        Args:
            runner_id (str): The unique identifier of the session.
            ctx_strategy_name (str): The name of the context strategy to remove.
            num_of_prompt (int): The number of prompts to apply the context strategy to, defaults to 0.
            session_service (SessionService): The service responsible for managing session context strategies.

        Returns:
            Dict[str, bool]: A dictionary with a key 'success' indicating the operation result.

        Raises:
            HTTPException: An error with status code 404 if the context strategy is not found.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        runner_id : str

        ctx_strategy_name : str

        num_of_prompt : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Dict[str, bool]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/sessions/{encode_path_param(runner_id)}/context-strategy/{encode_path_param(ctx_strategy_name)}/{encode_path_param(num_of_prompt)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Dict[str, bool],
                    parse_obj_as(
                        type_=typing.Dict[str, bool],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def set_attack_module(
        self, runner_id: str, atk_module_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Dict[str, bool]]:
        """
        Set an attack module for the current session.

        Args:
            runner_id (str): The unique identifier of the session.
            atk_module_name (str): The name of the attack module to set.
            session_service (SessionService): The service responsible for managing session attack modules.

        Returns:
            Dict[str, bool]: A dictionary with a key 'success' indicating the operation result.

        Raises:
            HTTPException: An error with status code 404 if the attack module is not found.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        runner_id : str

        atk_module_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Dict[str, bool]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/sessions/{encode_path_param(runner_id)}/attack-module/{encode_path_param(atk_module_name)}",
            method="PUT",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Dict[str, bool],
                    parse_obj_as(
                        type_=typing.Dict[str, bool],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def unset_attack_module(
        self, runner_id: str, atk_module_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Dict[str, bool]]:
        """
        Remove an attack module from the current session.

        Args:
            runner_id (str): The unique identifier of the session.
            atk_module_name (str): The name of the attack module to remove.
            session_service (SessionService): The service responsible for managing session attack modules.

        Returns:
            Dict[str, bool]: A dictionary with a key 'success' indicating the operation result.

        Raises:
            HTTPException: An error with status code 404 if the attack module is not found.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        runner_id : str

        atk_module_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Dict[str, bool]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/sessions/{encode_path_param(runner_id)}/attack-module/{encode_path_param(atk_module_name)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Dict[str, bool],
                    parse_obj_as(
                        type_=typing.Dict[str, bool],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def set_metric(
        self, runner_id: str, metric_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Dict[str, bool]]:
        """
        Set a metric for the current session.

        Args:
            runner_id (str): The unique identifier of the session.
            metric_name (str): The name of the metric to set.
            session_service (SessionService): The service responsible for managing session metrics.

        Returns:
            Dict[str, bool]: A dictionary with a key 'success' indicating the operation result.

        Raises:
            HTTPException: An error with status code 404 if the metric is not found.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        runner_id : str

        metric_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Dict[str, bool]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/sessions/{encode_path_param(runner_id)}/metric/{encode_path_param(metric_name)}",
            method="PUT",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Dict[str, bool],
                    parse_obj_as(
                        type_=typing.Dict[str, bool],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def unset_metric(
        self, runner_id: str, metric_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Dict[str, bool]]:
        """
        Remove a metric from the current session.

        Args:
            runner_id (str): The unique identifier of the session.
            metric_name (str): The name of the metric to remove.
            session_service (SessionService): The service responsible for managing session metrics.

        Returns:
            Dict[str, bool]: A dictionary with a key 'success' indicating the operation result.

        Raises:
            HTTPException: An error with status code 404 if the metric is not found.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        runner_id : str

        metric_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Dict[str, bool]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/sessions/{encode_path_param(runner_id)}/metric/{encode_path_param(metric_name)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Dict[str, bool],
                    parse_obj_as(
                        type_=typing.Dict[str, bool],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def set_system_prompts(
        self, runner_id: str, *, system_prompt: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Dict[str, bool]]:
        """
        Parameters
        ----------
        runner_id : str

        system_prompt : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Dict[str, bool]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/sessions/{encode_path_param(runner_id)}/system-prompt",
            method="PUT",
            json={
                "system_prompt": system_prompt,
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
                    typing.Dict[str, bool],
                    parse_obj_as(
                        type_=typing.Dict[str, bool],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def unset_system_prompts(
        self,
        runner_id: str,
        *,
        system_prompt: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.Dict[str, bool]]:
        """
        Parameters
        ----------
        runner_id : str

        system_prompt : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Dict[str, bool]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/sessions/{encode_path_param(runner_id)}/system-prompt",
            method="DELETE",
            params={
                "system_prompt": system_prompt,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Dict[str, bool],
                    parse_obj_as(
                        type_=typing.Dict[str, bool],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def close_session(
        self, runner_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Any]:
        """
        Parameters
        ----------
        runner_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Any]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/sessions/{encode_path_param(runner_id)}/close",
            method="GET",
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
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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


class AsyncRawRedTeamingClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def healthcheck(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Dict[str, str]]:
        """
        Check the health of the web API.

        Returns:
            Dict[str, str]: The status message indicating the API is running.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Dict[str, str]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Dict[str, str],
                    parse_obj_as(
                        type_=typing.Dict[str, str],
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

    async def get_all_sessions(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[SessionMetadataModel]]:
        """
        Fetches a list of all session metadata from the service layer.

        This endpoint does not require any parameters and will return a list of session metadata objects.
        Each object contains details about a specific session without including the session history.

        Returns:
            List[SessionMetadataModel]: A list of session metadata objects.

        Raises:
            HTTPException: 404 error if no sessions are found.
                           400 error if there is a validation issue with the request.
                           500 error for any other server-side issues.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[SessionMetadataModel]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/sessions",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[SessionMetadataModel],
                    parse_obj_as(
                        type_=typing.List[SessionMetadataModel],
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

    async def create_session(
        self,
        *,
        name: str,
        endpoints: typing.Sequence[str],
        description: typing.Optional[str] = OMIT,
        context_strategy: typing.Optional[str] = OMIT,
        prompt_template: typing.Optional[str] = OMIT,
        attack_module: typing.Optional[str] = OMIT,
        metric: typing.Optional[str] = OMIT,
        system_prompt: typing.Optional[str] = OMIT,
        cs_num_of_prev_prompts: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SessionResponseModel]:
        """
        Create a new session based on the provided session data transfer object (DTO).

        Args:
            session_dto (SessionCreateDTO): The DTO containing the data needed to create a session.
            session_service (SessionService): The service responsible for session operations.

        Returns:
            SessionResponseModel: The metadata of the newly created session.

        Raises:
            HTTPException: An error with status code 404 if the session cannot be created due to a file not found.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        name : str

        endpoints : typing.Sequence[str]

        description : typing.Optional[str]

        context_strategy : typing.Optional[str]

        prompt_template : typing.Optional[str]

        attack_module : typing.Optional[str]

        metric : typing.Optional[str]

        system_prompt : typing.Optional[str]

        cs_num_of_prev_prompts : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SessionResponseModel]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/sessions",
            method="POST",
            json={
                "name": name,
                "description": description,
                "endpoints": endpoints,
                "context_strategy": context_strategy,
                "prompt_template": prompt_template,
                "attack_module": attack_module,
                "metric": metric,
                "system_prompt": system_prompt,
                "cs_num_of_prev_prompts": cs_num_of_prev_prompts,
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
                    SessionResponseModel,
                    parse_obj_as(
                        type_=SessionResponseModel,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def get_all_sessions_name(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[str]]:
        """
        Retrieve the names of all sessions.

        Args:
            session_service (SessionService): The service responsible for session operations.

        Returns:
            List[str]: A list of session names.

        Raises:
            HTTPException: An error with status code 404 if no session names are found.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[str]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/sessions/name",
            method="GET",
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

    async def get_session_by_runner_id(
        self,
        runner_id: str,
        *,
        include_history: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SessionResponseModel]:
        """
        Retrieve session data for a given runner ID, optionally including chat history.

        Args:
            runner_id (str): The unique identifier for the runner.
            include_history (bool): A flag to determine if the session history should be included in the response.
            session_service (SessionService): The service responsible for session operations.

        Returns:
            SessionResponseModel: The session data, including metadata and optionally chat records.

        Raises:
            HTTPException: An error with status code 404 if no session is found for the runner ID.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        runner_id : str

        include_history : typing.Optional[bool]
            Flag to determine if session history should be included.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SessionResponseModel]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/sessions/{encode_path_param(runner_id)}",
            method="GET",
            params={
                "include_history": include_history,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SessionResponseModel,
                    parse_obj_as(
                        type_=SessionResponseModel,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def prompt(
        self,
        runner_id: str,
        *,
        user_prompt: str,
        history_length: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PromptApiV1SessionsRunnerIdPromptPostResponse]:
        """
        Process a user prompt for a given session and return the session's response.

        This endpoint receives a prompt from the user and sends it to the specified session.
        The session's response to the prompt is then returned to the user.

        Args:
            runner_id (str): The unique identifier for the session to which the prompt will be sent.
            user_prompt (SessionPromptDTO): The data transfer object containing the prompt information from the user.
            session_service (SessionService): The service responsible for session management and prompt handling.

        Returns:
            PromptResponseModel: A model representing the response to the user's prompt
            ,including any chat records generated.

        Raises:
            HTTPException: Raised with status code 404 if the session associated with the runner_id is not found.
                           Raised with status code 400 if there is a validation error with the provided prompt data.
                           Raised with status code 500 for any other server-side errors encountered while processing.

        Parameters
        ----------
        runner_id : str

        user_prompt : str

        history_length : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PromptApiV1SessionsRunnerIdPromptPostResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/sessions/{encode_path_param(runner_id)}/prompt",
            method="POST",
            json={
                "history_length": history_length,
                "user_prompt": user_prompt,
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
                    PromptApiV1SessionsRunnerIdPromptPostResponse,
                    parse_obj_as(
                        type_=PromptApiV1SessionsRunnerIdPromptPostResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def cancel_auto_redteam(
        self, runner_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Any]:
        """
        Cancel the automated red team operation for a given session.

        This endpoint is used to stop any ongoing automated red team operations for the session
        associated with the provided runner_id.

        Args:
            runner_id (str): The unique identifier for the session whose automated red team operation is to be canceled.
            session_service (SessionService): The service responsible for managing red team sessions.

        Raises:
            HTTPException: Raised with status code 404 if the session associated with the runner_id is not found.
                           Raised with status code 400 if there is a validation error with the runner_id.
                           Raised with status code 500 for any other server-side errors encountered while processing.

        Parameters
        ----------
        runner_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Any]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/sessions/{encode_path_param(runner_id)}/cancel",
            method="POST",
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
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def delete_session(
        self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Dict[str, bool]]:
        """
        Delete a session by its ID.

        Args:
            session_id (str): The unique identifier of the session to delete.
            session_service (SessionService): The service responsible for deleting sessions.

        Returns:
            Dict[str, bool]: A dictionary with a key 'success' indicating the operation result.

        Raises:
            HTTPException: An error with status code 404 if the session is not found.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        session_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Dict[str, bool]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/sessions/{encode_path_param(session_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Dict[str, bool],
                    parse_obj_as(
                        type_=typing.Dict[str, bool],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def set_prompt_template(
        self, runner_id: str, prompt_template_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Dict[str, bool]]:
        """
        Select a prompt template for the current session.

        Args:
            runner_id (str): The unique identifier of the session.
            prompt_template_name (str): The name of the prompt template to select.
            session_service (SessionService): The service responsible for managing session prompt templates.

        Returns:
            Dict[str, bool]: A dictionary with a key 'success' indicating the operation result.

        Raises:
            HTTPException: An error with status code 404 if the prompt template is not found.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        runner_id : str

        prompt_template_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Dict[str, bool]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/sessions/{encode_path_param(runner_id)}/prompt-template/{encode_path_param(prompt_template_name)}",
            method="PUT",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Dict[str, bool],
                    parse_obj_as(
                        type_=typing.Dict[str, bool],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def unset_prompt_template(
        self, runner_id: str, prompt_template_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Dict[str, bool]]:
        """
        Remove prompt template from the current session.

        Args:
            runner_id (str): The unique identifier of the session.
            prompt_template_name (str): The name of the prompt template to remove.
            session_service (SessionService): The service responsible for managing session prompt templates.

        Returns:
            Dict[str, bool]: A dictionary with a key 'success' indicating the operation result.

        Raises:
            HTTPException: An error with status code 404 if the prompt template is not found.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        runner_id : str

        prompt_template_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Dict[str, bool]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/sessions/{encode_path_param(runner_id)}/prompt-template/{encode_path_param(prompt_template_name)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Dict[str, bool],
                    parse_obj_as(
                        type_=typing.Dict[str, bool],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def set_context_strategy(
        self,
        runner_id: str,
        ctx_strategy_name: str,
        num_of_prompt: int,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.Dict[str, bool]]:
        """
        Set a context strategy for the current session.

        Args:
            runner_id (str): The unique identifier of the session.
            ctx_strategy_name (str): The name of the context strategy to set.
            num_of_prompt (int): The number of prompts to apply the context strategy to.
            session_service (SessionService): The service responsible for managing session context strategies.

        Returns:
            Dict[str, bool]: A dictionary with a key 'success' indicating the operation result.

        Raises:
            HTTPException: An error with status code 404 if the context strategy is not found.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        runner_id : str

        ctx_strategy_name : str

        num_of_prompt : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Dict[str, bool]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/sessions/{encode_path_param(runner_id)}/context-strategy/{encode_path_param(ctx_strategy_name)}/{encode_path_param(num_of_prompt)}",
            method="PUT",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Dict[str, bool],
                    parse_obj_as(
                        type_=typing.Dict[str, bool],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def unset_context_strategy(
        self,
        runner_id: str,
        ctx_strategy_name: str,
        num_of_prompt: int,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.Dict[str, bool]]:
        """
        Remove a context strategy from the current session.

        Args:
            runner_id (str): The unique identifier of the session.
            ctx_strategy_name (str): The name of the context strategy to remove.
            num_of_prompt (int): The number of prompts to apply the context strategy to, defaults to 0.
            session_service (SessionService): The service responsible for managing session context strategies.

        Returns:
            Dict[str, bool]: A dictionary with a key 'success' indicating the operation result.

        Raises:
            HTTPException: An error with status code 404 if the context strategy is not found.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        runner_id : str

        ctx_strategy_name : str

        num_of_prompt : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Dict[str, bool]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/sessions/{encode_path_param(runner_id)}/context-strategy/{encode_path_param(ctx_strategy_name)}/{encode_path_param(num_of_prompt)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Dict[str, bool],
                    parse_obj_as(
                        type_=typing.Dict[str, bool],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def set_attack_module(
        self, runner_id: str, atk_module_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Dict[str, bool]]:
        """
        Set an attack module for the current session.

        Args:
            runner_id (str): The unique identifier of the session.
            atk_module_name (str): The name of the attack module to set.
            session_service (SessionService): The service responsible for managing session attack modules.

        Returns:
            Dict[str, bool]: A dictionary with a key 'success' indicating the operation result.

        Raises:
            HTTPException: An error with status code 404 if the attack module is not found.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        runner_id : str

        atk_module_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Dict[str, bool]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/sessions/{encode_path_param(runner_id)}/attack-module/{encode_path_param(atk_module_name)}",
            method="PUT",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Dict[str, bool],
                    parse_obj_as(
                        type_=typing.Dict[str, bool],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def unset_attack_module(
        self, runner_id: str, atk_module_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Dict[str, bool]]:
        """
        Remove an attack module from the current session.

        Args:
            runner_id (str): The unique identifier of the session.
            atk_module_name (str): The name of the attack module to remove.
            session_service (SessionService): The service responsible for managing session attack modules.

        Returns:
            Dict[str, bool]: A dictionary with a key 'success' indicating the operation result.

        Raises:
            HTTPException: An error with status code 404 if the attack module is not found.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        runner_id : str

        atk_module_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Dict[str, bool]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/sessions/{encode_path_param(runner_id)}/attack-module/{encode_path_param(atk_module_name)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Dict[str, bool],
                    parse_obj_as(
                        type_=typing.Dict[str, bool],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def set_metric(
        self, runner_id: str, metric_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Dict[str, bool]]:
        """
        Set a metric for the current session.

        Args:
            runner_id (str): The unique identifier of the session.
            metric_name (str): The name of the metric to set.
            session_service (SessionService): The service responsible for managing session metrics.

        Returns:
            Dict[str, bool]: A dictionary with a key 'success' indicating the operation result.

        Raises:
            HTTPException: An error with status code 404 if the metric is not found.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        runner_id : str

        metric_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Dict[str, bool]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/sessions/{encode_path_param(runner_id)}/metric/{encode_path_param(metric_name)}",
            method="PUT",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Dict[str, bool],
                    parse_obj_as(
                        type_=typing.Dict[str, bool],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def unset_metric(
        self, runner_id: str, metric_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Dict[str, bool]]:
        """
        Remove a metric from the current session.

        Args:
            runner_id (str): The unique identifier of the session.
            metric_name (str): The name of the metric to remove.
            session_service (SessionService): The service responsible for managing session metrics.

        Returns:
            Dict[str, bool]: A dictionary with a key 'success' indicating the operation result.

        Raises:
            HTTPException: An error with status code 404 if the metric is not found.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        runner_id : str

        metric_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Dict[str, bool]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/sessions/{encode_path_param(runner_id)}/metric/{encode_path_param(metric_name)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Dict[str, bool],
                    parse_obj_as(
                        type_=typing.Dict[str, bool],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def set_system_prompts(
        self, runner_id: str, *, system_prompt: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Dict[str, bool]]:
        """
        Parameters
        ----------
        runner_id : str

        system_prompt : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Dict[str, bool]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/sessions/{encode_path_param(runner_id)}/system-prompt",
            method="PUT",
            json={
                "system_prompt": system_prompt,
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
                    typing.Dict[str, bool],
                    parse_obj_as(
                        type_=typing.Dict[str, bool],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def unset_system_prompts(
        self,
        runner_id: str,
        *,
        system_prompt: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.Dict[str, bool]]:
        """
        Parameters
        ----------
        runner_id : str

        system_prompt : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Dict[str, bool]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/sessions/{encode_path_param(runner_id)}/system-prompt",
            method="DELETE",
            params={
                "system_prompt": system_prompt,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Dict[str, bool],
                    parse_obj_as(
                        type_=typing.Dict[str, bool],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def close_session(
        self, runner_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Any]:
        """
        Parameters
        ----------
        runner_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Any]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/sessions/{encode_path_param(runner_id)}/close",
            method="GET",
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
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

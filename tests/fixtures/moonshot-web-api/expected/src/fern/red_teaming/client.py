

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.session_metadata_model import SessionMetadataModel
from ..types.session_response_model import SessionResponseModel
from .raw_client import AsyncRawRedTeamingClient, RawRedTeamingClient
from .types.prompt_api_v1sessions_runner_id_prompt_post_response import PromptApiV1SessionsRunnerIdPromptPostResponse


OMIT = typing.cast(typing.Any, ...)


class RedTeamingClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawRedTeamingClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawRedTeamingClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawRedTeamingClient
        """
        return self._raw_client

    def healthcheck(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Dict[str, str]:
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
        typing.Dict[str, str]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.red_teaming.healthcheck()
        """
        _response = self._raw_client.healthcheck(request_options=request_options)
        return _response.data

    def get_all_sessions(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[SessionMetadataModel]:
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
        typing.List[SessionMetadataModel]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.red_teaming.get_all_sessions()
        """
        _response = self._raw_client.get_all_sessions(request_options=request_options)
        return _response.data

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
    ) -> SessionResponseModel:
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
        SessionResponseModel
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.red_teaming.create_session(
            name="name",
            endpoints=["endpoints"],
        )
        """
        _response = self._raw_client.create_session(
            name=name,
            endpoints=endpoints,
            description=description,
            context_strategy=context_strategy,
            prompt_template=prompt_template,
            attack_module=attack_module,
            metric=metric,
            system_prompt=system_prompt,
            cs_num_of_prev_prompts=cs_num_of_prev_prompts,
            request_options=request_options,
        )
        return _response.data

    def get_all_sessions_name(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[str]:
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
        typing.List[str]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.red_teaming.get_all_sessions_name()
        """
        _response = self._raw_client.get_all_sessions_name(request_options=request_options)
        return _response.data

    def get_session_by_runner_id(
        self,
        runner_id: str,
        *,
        include_history: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SessionResponseModel:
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
        SessionResponseModel
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.red_teaming.get_session_by_runner_id(
            runner_id="runner_id",
        )
        """
        _response = self._raw_client.get_session_by_runner_id(
            runner_id, include_history=include_history, request_options=request_options
        )
        return _response.data

    def prompt(
        self,
        runner_id: str,
        *,
        user_prompt: str,
        history_length: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PromptApiV1SessionsRunnerIdPromptPostResponse:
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
        PromptApiV1SessionsRunnerIdPromptPostResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.red_teaming.prompt(
            runner_id="runner_id",
            user_prompt="user_prompt",
        )
        """
        _response = self._raw_client.prompt(
            runner_id, user_prompt=user_prompt, history_length=history_length, request_options=request_options
        )
        return _response.data

    def cancel_auto_redteam(
        self, runner_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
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
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.red_teaming.cancel_auto_redteam(
            runner_id="runner_id",
        )
        """
        _response = self._raw_client.cancel_auto_redteam(runner_id, request_options=request_options)
        return _response.data

    def delete_session(
        self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, bool]:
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
        typing.Dict[str, bool]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.red_teaming.delete_session(
            session_id="session_id",
        )
        """
        _response = self._raw_client.delete_session(session_id, request_options=request_options)
        return _response.data

    def set_prompt_template(
        self, runner_id: str, prompt_template_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, bool]:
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
        typing.Dict[str, bool]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.red_teaming.set_prompt_template(
            runner_id="runner_id",
            prompt_template_name="prompt_template_name",
        )
        """
        _response = self._raw_client.set_prompt_template(
            runner_id, prompt_template_name, request_options=request_options
        )
        return _response.data

    def unset_prompt_template(
        self, runner_id: str, prompt_template_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, bool]:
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
        typing.Dict[str, bool]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.red_teaming.unset_prompt_template(
            runner_id="runner_id",
            prompt_template_name="prompt_template_name",
        )
        """
        _response = self._raw_client.unset_prompt_template(
            runner_id, prompt_template_name, request_options=request_options
        )
        return _response.data

    def set_context_strategy(
        self,
        runner_id: str,
        ctx_strategy_name: str,
        num_of_prompt: int,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, bool]:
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
        typing.Dict[str, bool]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.red_teaming.set_context_strategy(
            runner_id="runner_id",
            ctx_strategy_name="ctx_strategy_name",
            num_of_prompt=1,
        )
        """
        _response = self._raw_client.set_context_strategy(
            runner_id, ctx_strategy_name, num_of_prompt, request_options=request_options
        )
        return _response.data

    def unset_context_strategy(
        self,
        runner_id: str,
        ctx_strategy_name: str,
        num_of_prompt: int,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, bool]:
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
        typing.Dict[str, bool]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.red_teaming.unset_context_strategy(
            runner_id="runner_id",
            ctx_strategy_name="ctx_strategy_name",
            num_of_prompt=1,
        )
        """
        _response = self._raw_client.unset_context_strategy(
            runner_id, ctx_strategy_name, num_of_prompt, request_options=request_options
        )
        return _response.data

    def set_attack_module(
        self, runner_id: str, atk_module_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, bool]:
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
        typing.Dict[str, bool]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.red_teaming.set_attack_module(
            runner_id="runner_id",
            atk_module_name="atk_module_name",
        )
        """
        _response = self._raw_client.set_attack_module(runner_id, atk_module_name, request_options=request_options)
        return _response.data

    def unset_attack_module(
        self, runner_id: str, atk_module_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, bool]:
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
        typing.Dict[str, bool]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.red_teaming.unset_attack_module(
            runner_id="runner_id",
            atk_module_name="atk_module_name",
        )
        """
        _response = self._raw_client.unset_attack_module(runner_id, atk_module_name, request_options=request_options)
        return _response.data

    def set_metric(
        self, runner_id: str, metric_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, bool]:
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
        typing.Dict[str, bool]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.red_teaming.set_metric(
            runner_id="runner_id",
            metric_name="metric_name",
        )
        """
        _response = self._raw_client.set_metric(runner_id, metric_name, request_options=request_options)
        return _response.data

    def unset_metric(
        self, runner_id: str, metric_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, bool]:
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
        typing.Dict[str, bool]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.red_teaming.unset_metric(
            runner_id="runner_id",
            metric_name="metric_name",
        )
        """
        _response = self._raw_client.unset_metric(runner_id, metric_name, request_options=request_options)
        return _response.data

    def set_system_prompts(
        self, runner_id: str, *, system_prompt: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, bool]:
        """
        Parameters
        ----------
        runner_id : str

        system_prompt : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, bool]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.red_teaming.set_system_prompts(
            runner_id="runner_id",
            system_prompt="system_prompt",
        )
        """
        _response = self._raw_client.set_system_prompts(
            runner_id, system_prompt=system_prompt, request_options=request_options
        )
        return _response.data

    def unset_system_prompts(
        self,
        runner_id: str,
        *,
        system_prompt: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, bool]:
        """
        Parameters
        ----------
        runner_id : str

        system_prompt : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, bool]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.red_teaming.unset_system_prompts(
            runner_id="runner_id",
        )
        """
        _response = self._raw_client.unset_system_prompts(
            runner_id, system_prompt=system_prompt, request_options=request_options
        )
        return _response.data

    def close_session(self, runner_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Parameters
        ----------
        runner_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.red_teaming.close_session(
            runner_id="runner_id",
        )
        """
        _response = self._raw_client.close_session(runner_id, request_options=request_options)
        return _response.data


class AsyncRedTeamingClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawRedTeamingClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawRedTeamingClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawRedTeamingClient
        """
        return self._raw_client

    async def healthcheck(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Dict[str, str]:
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
        typing.Dict[str, str]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.red_teaming.healthcheck()


        asyncio.run(main())
        """
        _response = await self._raw_client.healthcheck(request_options=request_options)
        return _response.data

    async def get_all_sessions(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[SessionMetadataModel]:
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
        typing.List[SessionMetadataModel]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.red_teaming.get_all_sessions()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_sessions(request_options=request_options)
        return _response.data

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
    ) -> SessionResponseModel:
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
        SessionResponseModel
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.red_teaming.create_session(
                name="name",
                endpoints=["endpoints"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_session(
            name=name,
            endpoints=endpoints,
            description=description,
            context_strategy=context_strategy,
            prompt_template=prompt_template,
            attack_module=attack_module,
            metric=metric,
            system_prompt=system_prompt,
            cs_num_of_prev_prompts=cs_num_of_prev_prompts,
            request_options=request_options,
        )
        return _response.data

    async def get_all_sessions_name(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[str]:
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
        typing.List[str]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.red_teaming.get_all_sessions_name()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_sessions_name(request_options=request_options)
        return _response.data

    async def get_session_by_runner_id(
        self,
        runner_id: str,
        *,
        include_history: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SessionResponseModel:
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
        SessionResponseModel
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.red_teaming.get_session_by_runner_id(
                runner_id="runner_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_session_by_runner_id(
            runner_id, include_history=include_history, request_options=request_options
        )
        return _response.data

    async def prompt(
        self,
        runner_id: str,
        *,
        user_prompt: str,
        history_length: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PromptApiV1SessionsRunnerIdPromptPostResponse:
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
        PromptApiV1SessionsRunnerIdPromptPostResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.red_teaming.prompt(
                runner_id="runner_id",
                user_prompt="user_prompt",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.prompt(
            runner_id, user_prompt=user_prompt, history_length=history_length, request_options=request_options
        )
        return _response.data

    async def cancel_auto_redteam(
        self, runner_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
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
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.red_teaming.cancel_auto_redteam(
                runner_id="runner_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.cancel_auto_redteam(runner_id, request_options=request_options)
        return _response.data

    async def delete_session(
        self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, bool]:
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
        typing.Dict[str, bool]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.red_teaming.delete_session(
                session_id="session_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_session(session_id, request_options=request_options)
        return _response.data

    async def set_prompt_template(
        self, runner_id: str, prompt_template_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, bool]:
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
        typing.Dict[str, bool]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.red_teaming.set_prompt_template(
                runner_id="runner_id",
                prompt_template_name="prompt_template_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_prompt_template(
            runner_id, prompt_template_name, request_options=request_options
        )
        return _response.data

    async def unset_prompt_template(
        self, runner_id: str, prompt_template_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, bool]:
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
        typing.Dict[str, bool]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.red_teaming.unset_prompt_template(
                runner_id="runner_id",
                prompt_template_name="prompt_template_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.unset_prompt_template(
            runner_id, prompt_template_name, request_options=request_options
        )
        return _response.data

    async def set_context_strategy(
        self,
        runner_id: str,
        ctx_strategy_name: str,
        num_of_prompt: int,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, bool]:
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
        typing.Dict[str, bool]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.red_teaming.set_context_strategy(
                runner_id="runner_id",
                ctx_strategy_name="ctx_strategy_name",
                num_of_prompt=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_context_strategy(
            runner_id, ctx_strategy_name, num_of_prompt, request_options=request_options
        )
        return _response.data

    async def unset_context_strategy(
        self,
        runner_id: str,
        ctx_strategy_name: str,
        num_of_prompt: int,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, bool]:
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
        typing.Dict[str, bool]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.red_teaming.unset_context_strategy(
                runner_id="runner_id",
                ctx_strategy_name="ctx_strategy_name",
                num_of_prompt=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.unset_context_strategy(
            runner_id, ctx_strategy_name, num_of_prompt, request_options=request_options
        )
        return _response.data

    async def set_attack_module(
        self, runner_id: str, atk_module_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, bool]:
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
        typing.Dict[str, bool]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.red_teaming.set_attack_module(
                runner_id="runner_id",
                atk_module_name="atk_module_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_attack_module(
            runner_id, atk_module_name, request_options=request_options
        )
        return _response.data

    async def unset_attack_module(
        self, runner_id: str, atk_module_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, bool]:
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
        typing.Dict[str, bool]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.red_teaming.unset_attack_module(
                runner_id="runner_id",
                atk_module_name="atk_module_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.unset_attack_module(
            runner_id, atk_module_name, request_options=request_options
        )
        return _response.data

    async def set_metric(
        self, runner_id: str, metric_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, bool]:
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
        typing.Dict[str, bool]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.red_teaming.set_metric(
                runner_id="runner_id",
                metric_name="metric_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_metric(runner_id, metric_name, request_options=request_options)
        return _response.data

    async def unset_metric(
        self, runner_id: str, metric_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, bool]:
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
        typing.Dict[str, bool]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.red_teaming.unset_metric(
                runner_id="runner_id",
                metric_name="metric_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.unset_metric(runner_id, metric_name, request_options=request_options)
        return _response.data

    async def set_system_prompts(
        self, runner_id: str, *, system_prompt: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, bool]:
        """
        Parameters
        ----------
        runner_id : str

        system_prompt : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, bool]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.red_teaming.set_system_prompts(
                runner_id="runner_id",
                system_prompt="system_prompt",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_system_prompts(
            runner_id, system_prompt=system_prompt, request_options=request_options
        )
        return _response.data

    async def unset_system_prompts(
        self,
        runner_id: str,
        *,
        system_prompt: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, bool]:
        """
        Parameters
        ----------
        runner_id : str

        system_prompt : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, bool]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.red_teaming.unset_system_prompts(
                runner_id="runner_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.unset_system_prompts(
            runner_id, system_prompt=system_prompt, request_options=request_options
        )
        return _response.data

    async def close_session(
        self, runner_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Parameters
        ----------
        runner_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.red_teaming.close_session(
                runner_id="runner_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.close_session(runner_id, request_options=request_options)
        return _response.data

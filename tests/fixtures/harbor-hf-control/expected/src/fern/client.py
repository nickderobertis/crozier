

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .core.request_options import RequestOptions
from .raw_client import AsyncRawFernApi, RawFernApi
from .types.get_api_v1agents_response import GetApiV1AgentsResponse
from .types.get_api_v1hardware_response_item import GetApiV1HardwareResponseItem
from .types.get_api_v1leaderboard_response import GetApiV1LeaderboardResponse
from .types.get_api_v1runs_response import GetApiV1RunsResponse
from .types.get_api_v1runs_run_id_trials_response import GetApiV1RunsRunIdTrialsResponse
from .types.inference_bindings import InferenceBindings
from .types.inference_review import InferenceReview
from .types.inference_review_request_preset import InferenceReviewRequestPreset
from .types.launch_pricing import LaunchPricing
from .types.launch_validation import LaunchValidation
from .types.model_providers_response import ModelProvidersResponse
from .types.post_api_v1runs_request_body import PostApiV1RunsRequestBody
from .types.post_api_v1runs_validate_response import PostApiV1RunsValidateResponse
from .types.replacement_view import ReplacementView
from .types.run_inference_review import RunInferenceReview
from .types.run_inference_review_request import RunInferenceReviewRequest
from .types.run_presentation import RunPresentation
from .types.run_pricing_corrections import RunPricingCorrections
from .types.run_view import RunView
from .types.submission_result import SubmissionResult
from .types.trial_progress import TrialProgress
from .types.workbench_recipe import WorkbenchRecipe
from .types.workbench_recipe_environment_binding import WorkbenchRecipeEnvironmentBinding
from .types.workbench_recipe_output_declaration import WorkbenchRecipeOutputDeclaration
from .types.workbench_recipe_route_api import WorkbenchRecipeRouteApi
from .types.workbench_recipe_schema_version import WorkbenchRecipeSchemaVersion


OMIT = typing.cast(typing.Any, ...)


class FernApi:
    """
    Use this class to access the different functions within the SDK. You can instantiate any number of clients with different configuration that will propagate to these functions.

    Parameters
    ----------
    base_url : str
        The base url to use for requests from the client.

    token : typing.Optional[typing.Union[str, typing.Callable[[], str]]]
    headers : typing.Optional[typing.Dict[str, str]]
        Additional headers to send with every request.

    timeout : typing.Optional[float]
        The timeout to be used, in seconds, for requests. By default the timeout is 60 seconds, unless a custom httpx client is used, in which case this default is not enforced.

    max_retries : typing.Optional[int]
        The default maximum number of retries for failed requests. Defaults to 2. Per-request `max_retries` in `request_options` takes precedence over this value.

    stream_reconnection_enabled : typing.Optional[bool]
        Whether to automatically reconnect on stream disconnection for resumable streaming endpoints. Defaults to True. Per-request `stream_reconnection_enabled` in `request_options` takes precedence over this value.

    max_stream_reconnection_attempts : typing.Optional[int]
        The maximum number of reconnection attempts for resumable streaming endpoints. Defaults to no limit. Per-request `max_stream_reconnection_attempts` in `request_options` takes precedence over this value.

    follow_redirects : typing.Optional[bool]
        Whether the default httpx client follows redirects or not, this is irrelevant if a custom httpx client is passed in.

    httpx_client : typing.Optional[httpx.Client]
        The httpx client to use for making requests, a preconfigured client is used by default, however this is useful should you want to pass in any custom httpx configuration.

    logging : typing.Optional[typing.Union[LogConfig, Logger]]
        Configure logging for the SDK. Accepts a LogConfig dict with 'level' (debug/info/warn/error), 'logger' (custom logger implementation), and 'silent' (boolean, defaults to True) fields. You can also pass a pre-configured Logger instance.

    Examples
    --------
    from fern import FernApi

    client = FernApi(
        token="YOUR_TOKEN",
        base_url="https://yourhost.com/path/to/api",
    )
    """

    def __init__(
        self,
        *,
        base_url: str,
        token: typing.Optional[typing.Union[str, typing.Callable[[], str]]] = None,
        headers: typing.Optional[typing.Dict[str, str]] = None,
        timeout: typing.Optional[float] = None,
        max_retries: typing.Optional[int] = None,
        stream_reconnection_enabled: typing.Optional[bool] = None,
        max_stream_reconnection_attempts: typing.Optional[int] = None,
        follow_redirects: typing.Optional[bool] = True,
        httpx_client: typing.Optional[httpx.Client] = None,
        logging: typing.Optional[typing.Union[LogConfig, Logger]] = None,
    ):
        _defaulted_timeout = timeout if timeout is not None else 60 if httpx_client is None else None
        _defaulted_max_retries = max_retries if max_retries is not None else 2
        self._client_wrapper = SyncClientWrapper(
            base_url=base_url,
            token=token,
            headers=headers,
            httpx_client=httpx_client
            if httpx_client is not None
            else httpx.Client(timeout=_defaulted_timeout, follow_redirects=follow_redirects)
            if follow_redirects is not None
            else httpx.Client(timeout=_defaulted_timeout),
            timeout=_defaulted_timeout,
            max_retries=_defaulted_max_retries,
            stream_reconnection_enabled=stream_reconnection_enabled,
            max_stream_reconnection_attempts=max_stream_reconnection_attempts,
            logging=logging,
        )
        self._raw_client = RawFernApi(client_wrapper=self._client_wrapper)

    @property
    def with_raw_response(self) -> RawFernApi:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawFernApi
        """
        return self._raw_client

    def post_api_v1runs_run_id_replacements_validate(
        self,
        run_id: str,
        *,
        trial_ids: typing.Sequence[str],
        cost_ceiling_usd: float,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LaunchValidation:
        """
        Parameters
        ----------
        run_id : str

        trial_ids : typing.Sequence[str]

        cost_ceiling_usd : float

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LaunchValidation
            Reviewed selection and budget

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.post_api_v1runs_run_id_replacements_validate(
            run_id="run_id",
            trial_ids=["trial_ids"],
            cost_ceiling_usd=1.1,
        )
        """
        _response = self._raw_client.post_api_v1runs_run_id_replacements_validate(
            run_id, trial_ids=trial_ids, cost_ceiling_usd=cost_ceiling_usd, request_options=request_options
        )
        return _response.data

    def get_api_v1runs_run_id_replacements(
        self, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ReplacementView:
        """
        Parameters
        ----------
        run_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReplacementView
            Ephemeral native assembly and reported attempt cost coverage (not infrastructure billing)

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.get_api_v1runs_run_id_replacements(
            run_id="run_id",
        )
        """
        _response = self._raw_client.get_api_v1runs_run_id_replacements(run_id, request_options=request_options)
        return _response.data

    def post_api_v1runs_run_id_replacements(
        self,
        run_id: str,
        *,
        idempotency_key: str,
        trial_ids: typing.Sequence[str],
        cost_ceiling_usd: float,
        fingerprint: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SubmissionResult:
        """
        Parameters
        ----------
        run_id : str

        idempotency_key : str

        trial_ids : typing.Sequence[str]

        cost_ceiling_usd : float

        fingerprint : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SubmissionResult
            Exact retry

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.post_api_v1runs_run_id_replacements(
            run_id="run_id",
            idempotency_key="Idempotency-Key",
            trial_ids=["trial_ids"],
            cost_ceiling_usd=1.1,
            fingerprint="fingerprint",
        )
        """
        _response = self._raw_client.post_api_v1runs_run_id_replacements(
            run_id,
            idempotency_key=idempotency_key,
            trial_ids=trial_ids,
            cost_ceiling_usd=cost_ceiling_usd,
            fingerprint=fingerprint,
            request_options=request_options,
        )
        return _response.data

    def post_api_v1runs_run_id_inference_review(
        self,
        run_id: str,
        *,
        request: RunInferenceReviewRequest,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RunInferenceReview:
        """
        Review the immutable run configuration against existing owned approval scope for the current image. No recipe, binding override, execution or credential values. Save through the existing inference binding approval endpoint.

        Parameters
        ----------
        run_id : str

        request : RunInferenceReviewRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunInferenceReview
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.post_api_v1runs_run_id_inference_review(
            run_id="run_id",
            request={"key": "value"},
        )
        """
        _response = self._raw_client.post_api_v1runs_run_id_inference_review(
            run_id, request=request, request_options=request_options
        )
        return _response.data

    def post_api_v1inference_bindings_ref_review(
        self,
        ref: str,
        *,
        expected_revision: int,
        model_name: str,
        allowed_hosts: typing.Sequence[str],
        recipe: typing.Optional[WorkbenchRecipe] = OMIT,
        preset: typing.Optional[InferenceReviewRequestPreset] = OMIT,
        base_url: typing.Optional[str] = OMIT,
        model_api: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InferenceReview:
        """
        Operator only; CSRF and write mode required. No query parameters. Revision-checked; Cache-Control: no-store. Values are never accepted or returned.

        Parameters
        ----------
        ref : str

        expected_revision : int

        model_name : str

        allowed_hosts : typing.Sequence[str]

        recipe : typing.Optional[WorkbenchRecipe]

        preset : typing.Optional[InferenceReviewRequestPreset]
            Native agent preset selected from the preset catalog

        base_url : typing.Optional[str]

        model_api : typing.Optional[str]
            Wire API the reviewed endpoint speaks for this preset subject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InferenceReview
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.post_api_v1inference_bindings_ref_review(
            ref="ref",
            expected_revision=1,
            model_name="model_name",
            allowed_hosts=["allowed_hosts"],
        )
        """
        _response = self._raw_client.post_api_v1inference_bindings_ref_review(
            ref,
            expected_revision=expected_revision,
            model_name=model_name,
            allowed_hosts=allowed_hosts,
            recipe=recipe,
            preset=preset,
            base_url=base_url,
            model_api=model_api,
            request_options=request_options,
        )
        return _response.data

    def post_api_v1inference_bindings_ref_approve(
        self,
        ref: str,
        *,
        expected_revision: int,
        review_id: str,
        reviewed_confirmation: str,
        reason: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InferenceBindings:
        """
        Operator only; CSRF and write mode required. No query parameters. Revision-checked; Cache-Control: no-store. Values are never accepted or returned.

        Parameters
        ----------
        ref : str

        expected_revision : int

        review_id : str

        reviewed_confirmation : str

        reason : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InferenceBindings
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.post_api_v1inference_bindings_ref_approve(
            ref="ref",
            expected_revision=1,
            review_id="review_id",
            reviewed_confirmation="reviewed_confirmation",
            reason="reason",
        )
        """
        _response = self._raw_client.post_api_v1inference_bindings_ref_approve(
            ref,
            expected_revision=expected_revision,
            review_id=review_id,
            reviewed_confirmation=reviewed_confirmation,
            reason=reason,
            request_options=request_options,
        )
        return _response.data

    def patch_api_v1inference_bindings_ref(
        self,
        ref: str,
        *,
        expected_revision: int,
        enabled: bool,
        reason: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InferenceBindings:
        """
        Operator only; CSRF and write mode required. No query parameters. Revision-checked; Cache-Control: no-store. Values are never accepted or returned.

        Parameters
        ----------
        ref : str

        expected_revision : int

        enabled : bool

        reason : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InferenceBindings
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.patch_api_v1inference_bindings_ref(
            ref="ref",
            expected_revision=1,
            enabled=True,
            reason="reason",
        )
        """
        _response = self._raw_client.patch_api_v1inference_bindings_ref(
            ref, expected_revision=expected_revision, enabled=enabled, reason=reason, request_options=request_options
        )
        return _response.data

    def get_api_v1inference_bindings(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> InferenceBindings:
        """
        Owner-scoped registration names, current grants and presence, never secret values. No query parameters. Cache-Control: no-store.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InferenceBindings
            Visible reviewed references

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.get_api_v1inference_bindings()
        """
        _response = self._raw_client.get_api_v1inference_bindings(request_options=request_options)
        return _response.data

    def post_api_v1inference_bindings(
        self,
        *,
        expected_revision: int,
        source_env: str,
        label: str,
        reason: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InferenceBindings:
        """
        Operator only; CSRF and write mode required. No query parameters. Revision-checked; Cache-Control: no-store. Values are never accepted or returned.

        Parameters
        ----------
        expected_revision : int

        source_env : str

        label : str

        reason : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InferenceBindings
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.post_api_v1inference_bindings(
            expected_revision=1,
            source_env="source_env",
            label="label",
            reason="reason",
        )
        """
        _response = self._raw_client.post_api_v1inference_bindings(
            expected_revision=expected_revision,
            source_env=source_env,
            label=label,
            reason=reason,
            request_options=request_options,
        )
        return _response.data

    def read_the_current_session(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.read_the_current_session()
        """
        _response = self._raw_client.read_the_current_session(request_options=request_options)
        return _response.data

    def read_system_state(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.read_system_state()
        """
        _response = self._raw_client.read_system_state(request_options=request_options)
        return _response.data

    def list_benchmark_and_agent_presets(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.list_benchmark_and_agent_presets()
        """
        _response = self._raw_client.list_benchmark_and_agent_presets(request_options=request_options)
        return _response.data

    def read_hf_jobs_hardware_specifications_and_prices(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[GetApiV1HardwareResponseItem]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GetApiV1HardwareResponseItem]
            Current HF catalog; not a capacity or quota guarantee

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.read_hf_jobs_hardware_specifications_and_prices()
        """
        _response = self._raw_client.read_hf_jobs_hardware_specifications_and_prices(request_options=request_options)
        return _response.data

    def list_reviewed_installed_agents_and_native_option_schemas(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV1AgentsResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV1AgentsResponse
            Pinned Harbor catalog

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.list_reviewed_installed_agents_and_native_option_schemas()
        """
        _response = self._raw_client.list_reviewed_installed_agents_and_native_option_schemas(
            request_options=request_options
        )
        return _response.data

    def inspect_native_configuration_without_creating_a_run_or_executing_agent_code(
        self, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> PostApiV1RunsValidateResponse:
        """
        Parameters
        ----------
        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostApiV1RunsValidateResponse
            Native plan counts and effective configuration; not an installation or inference test

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.inspect_native_configuration_without_creating_a_run_or_executing_agent_code(
            request={"key": "value"},
        )
        """
        _response = self._raw_client.inspect_native_configuration_without_creating_a_run_or_executing_agent_code(
            request=request, request_options=request_options
        )
        return _response.data

    def list_live_hub_inference_providers_for_a_model(
        self, *, model: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ModelProvidersResponse:
        """
        Parameters
        ----------
        model : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ModelProvidersResponse
            Available providers

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.list_live_hub_inference_providers_for_a_model(
            model="model",
        )
        """
        _response = self._raw_client.list_live_hub_inference_providers_for_a_model(
            model=model, request_options=request_options
        )
        return _response.data

    def compile_and_validate_a_workbench_recipe(
        self,
        *,
        schema_version: WorkbenchRecipeSchemaVersion,
        name: str,
        setup_command: str,
        run_command: str,
        route_api: WorkbenchRecipeRouteApi,
        setup_timeout_seconds: int,
        environment: typing.Sequence[WorkbenchRecipeEnvironmentBinding],
        outputs: WorkbenchRecipeOutputDeclaration,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        schema_version : WorkbenchRecipeSchemaVersion

        name : str

        setup_command : str

        run_command : str

        route_api : WorkbenchRecipeRouteApi

        setup_timeout_seconds : int

        environment : typing.Sequence[WorkbenchRecipeEnvironmentBinding]

        outputs : WorkbenchRecipeOutputDeclaration

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Success

        Examples
        --------
        from fern import (
            FernApi,
            WorkbenchRecipeEnvironmentBinding,
            WorkbenchRecipeEnvironmentBindingSource,
            WorkbenchRecipeOutputDeclaration,
            WorkbenchRecipeRouteApi,
            WorkbenchRecipeSchemaVersion,
        )

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.compile_and_validate_a_workbench_recipe(
            schema_version=WorkbenchRecipeSchemaVersion.V1,
            name="name",
            setup_command="setup_command",
            run_command="run_command",
            route_api=WorkbenchRecipeRouteApi.CHAT_COMPLETIONS,
            setup_timeout_seconds=1,
            environment=[
                WorkbenchRecipeEnvironmentBinding(
                    name="name",
                    source=WorkbenchRecipeEnvironmentBindingSource.LITERAL,
                )
            ],
            outputs=WorkbenchRecipeOutputDeclaration(
                results_path="results_path",
            ),
        )
        """
        _response = self._raw_client.compile_and_validate_a_workbench_recipe(
            schema_version=schema_version,
            name=name,
            setup_command=setup_command,
            run_command=run_command,
            route_api=route_api,
            setup_timeout_seconds=setup_timeout_seconds,
            environment=environment,
            outputs=outputs,
            request_options=request_options,
        )
        return _response.data

    def list_setup_tests_owned_by_the_current_actor(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.list_setup_tests_owned_by_the_current_actor()
        """
        _response = self._raw_client.list_setup_tests_owned_by_the_current_actor(request_options=request_options)
        return _response.data

    def start_a_credentialless_disposable_setup_test(
        self, *, idempotency_key: str, recipe: WorkbenchRecipe, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        idempotency_key : str

        recipe : WorkbenchRecipe

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Success

        Examples
        --------
        from fern import (
            FernApi,
            WorkbenchRecipe,
            WorkbenchRecipeEnvironmentBinding,
            WorkbenchRecipeEnvironmentBindingSource,
            WorkbenchRecipeOutputDeclaration,
            WorkbenchRecipeRouteApi,
            WorkbenchRecipeSchemaVersion,
        )

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.start_a_credentialless_disposable_setup_test(
            idempotency_key="Idempotency-Key",
            recipe=WorkbenchRecipe(
                schema_version=WorkbenchRecipeSchemaVersion.V1,
                name="name",
                setup_command="setup_command",
                run_command="run_command",
                route_api=WorkbenchRecipeRouteApi.CHAT_COMPLETIONS,
                setup_timeout_seconds=1,
                environment=[
                    WorkbenchRecipeEnvironmentBinding(
                        name="name",
                        source=WorkbenchRecipeEnvironmentBindingSource.LITERAL,
                    )
                ],
                outputs=WorkbenchRecipeOutputDeclaration(
                    results_path="results_path",
                ),
            ),
        )
        """
        _response = self._raw_client.start_a_credentialless_disposable_setup_test(
            idempotency_key=idempotency_key, recipe=recipe, request_options=request_options
        )
        return _response.data

    def read_one_actor_owned_setup_test(
        self, setup_test_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        setup_test_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.read_one_actor_owned_setup_test(
            setup_test_id="setup_test_id",
        )
        """
        _response = self._raw_client.read_one_actor_owned_setup_test(setup_test_id, request_options=request_options)
        return _response.data

    def cancel_one_actor_owned_setup_test(
        self, setup_test_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        setup_test_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.cancel_one_actor_owned_setup_test(
            setup_test_id="setup_test_id",
        )
        """
        _response = self._raw_client.cancel_one_actor_owned_setup_test(setup_test_id, request_options=request_options)
        return _response.data

    def read_bounded_setup_test_logs(
        self, setup_test_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        setup_test_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.read_bounded_setup_test_logs(
            setup_test_id="setup_test_id",
        )
        """
        _response = self._raw_client.read_bounded_setup_test_logs(setup_test_id, request_options=request_options)
        return _response.data

    def read_one_bounded_setup_test_file_preview(
        self, setup_test_id: str, file_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        setup_test_id : str

        file_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.read_one_bounded_setup_test_file_preview(
            setup_test_id="setup_test_id",
            file_id="file_id",
        )
        """
        _response = self._raw_client.read_one_bounded_setup_test_file_preview(
            setup_test_id, file_id, request_options=request_options
        )
        return _response.data

    def list_runs(self, *, request_options: typing.Optional[RequestOptions] = None) -> GetApiV1RunsResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV1RunsResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.list_runs()
        """
        _response = self._raw_client.list_runs(request_options=request_options)
        return _response.data

    def submit_a_reviewed_preset_or_attested_workbench_run(
        self,
        *,
        idempotency_key: str,
        request: PostApiV1RunsRequestBody,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        idempotency_key : str

        request : PostApiV1RunsRequestBody

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Success

        Examples
        --------
        from fern import (
            FernApi,
            PresetSubmission,
            PresetSubmissionBenchmark,
            PresetSubmissionHarness,
            PresetSubmissionModel,
        )

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.submit_a_reviewed_preset_or_attested_workbench_run(
            idempotency_key="Idempotency-Key",
            request=PresetSubmission(
                benchmark=PresetSubmissionBenchmark(
                    name="name",
                    preset="preset",
                ),
                model=PresetSubmissionModel(
                    id="id",
                    reasoning_effort="reasoning_effort",
                ),
                harness=PresetSubmissionHarness(
                    agent="agent",
                    version="version",
                ),
                cost_ceiling_usd=1.1,
            ),
        )
        """
        _response = self._raw_client.submit_a_reviewed_preset_or_attested_workbench_run(
            idempotency_key=idempotency_key, request=request, request_options=request_options
        )
        return _response.data

    def validate_and_submit_a_diagnostic_native_harbor_job_config(
        self,
        *,
        idempotency_key: str,
        harbor_hf_cost_ceiling_usd: float,
        request: typing.Dict[str, typing.Any],
        harbor_hf_validation: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        idempotency_key : str

        harbor_hf_cost_ceiling_usd : float
            Maximum reported trial-attempt cost for the complete campaign.

        request : typing.Dict[str, typing.Any]

        harbor_hf_validation : typing.Optional[str]
            Fingerprint from Validate. A changed configuration or policy returns 409.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.validate_and_submit_a_diagnostic_native_harbor_job_config(
            idempotency_key="Idempotency-Key",
            harbor_hf_cost_ceiling_usd=1.1,
            request={"key": "value"},
        )
        """
        _response = self._raw_client.validate_and_submit_a_diagnostic_native_harbor_job_config(
            idempotency_key=idempotency_key,
            harbor_hf_cost_ceiling_usd=harbor_hf_cost_ceiling_usd,
            request=request,
            harbor_hf_validation=harbor_hf_validation,
            request_options=request_options,
        )
        return _response.data

    def read_one_run(self, run_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> RunView:
        """
        Parameters
        ----------
        run_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunView
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.read_one_run(
            run_id="run_id",
        )
        """
        _response = self._raw_client.read_one_run(run_id, request_options=request_options)
        return _response.data

    def append_audited_shared_estimate_rates_operator_only_no_execution_effects(
        self,
        run_id: str,
        *,
        expected_revision: int,
        reason: str,
        pricing: LaunchPricing,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RunPricingCorrections:
        """
        Parameters
        ----------
        run_id : str

        expected_revision : int

        reason : str

        pricing : LaunchPricing

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunPricingCorrections
            Validated full correction history

        Examples
        --------
        from fern import FernApi, LaunchPricing, LaunchPricingCurrency

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.append_audited_shared_estimate_rates_operator_only_no_execution_effects(
            run_id="run_id",
            expected_revision=1,
            reason="reason",
            pricing=LaunchPricing(
                currency=LaunchPricingCurrency.USD,
                input_usd_per_million=1.1,
                output_usd_per_million=1.1,
                cached_usd_per_million=1.1,
            ),
        )
        """
        _response = self._raw_client.append_audited_shared_estimate_rates_operator_only_no_execution_effects(
            run_id, expected_revision=expected_revision, reason=reason, pricing=pricing, request_options=request_options
        )
        return _response.data

    def archive_or_restore_shared_runs_visibility_operator_only(
        self,
        run_id: str,
        *,
        archived: bool,
        expected_revision: int,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Optional[RunPresentation]:
        """
        Parameters
        ----------
        run_id : str

        archived : bool

        expected_revision : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Optional[RunPresentation]
            Current presentation; null means never archived

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.archive_or_restore_shared_runs_visibility_operator_only(
            run_id="run_id",
            archived=True,
            expected_revision=1,
        )
        """
        _response = self._raw_client.archive_or_restore_shared_runs_visibility_operator_only(
            run_id, archived=archived, expected_revision=expected_revision, request_options=request_options
        )
        return _response.data

    def pause_a_run(
        self, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        run_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.pause_a_run(
            run_id="run_id",
        )
        """
        _response = self._raw_client.pause_a_run(run_id, request_options=request_options)
        return _response.data

    def resume_a_run(
        self, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        run_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.resume_a_run(
            run_id="run_id",
        )
        """
        _response = self._raw_client.resume_a_run(run_id, request_options=request_options)
        return _response.data

    def cancel_a_run(
        self, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        run_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.cancel_a_run(
            run_id="run_id",
        )
        """
        _response = self._raw_client.cancel_a_run(run_id, request_options=request_options)
        return _response.data

    def observe_native_trial_artifacts_and_run_owned_hf_jobs_not_a_scheduler(
        self, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TrialProgress:
        """
        Parameters
        ----------
        run_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TrialProgress
            Allowlisted artifact observations

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.observe_native_trial_artifacts_and_run_owned_hf_jobs_not_a_scheduler(
            run_id="run_id",
        )
        """
        _response = self._raw_client.observe_native_trial_artifacts_and_run_owned_hf_jobs_not_a_scheduler(
            run_id, request_options=request_options
        )
        return _response.data

    def list_native_trial_identities_for_one_run(
        self, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV1RunsRunIdTrialsResponse:
        """
        Parameters
        ----------
        run_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV1RunsRunIdTrialsResponse
            Native result.id and exception type for operator selection

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.list_native_trial_identities_for_one_run(
            run_id="run_id",
        )
        """
        _response = self._raw_client.list_native_trial_identities_for_one_run(run_id, request_options=request_options)
        return _response.data

    def read_one_trial_result(
        self, run_id: str, trial_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        run_id : str

        trial_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.read_one_trial_result(
            run_id="run_id",
            trial_name="trial_name",
        )
        """
        _response = self._raw_client.read_one_trial_result(run_id, trial_name, request_options=request_options)
        return _response.data

    def list_parent_jobs(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.list_parent_jobs()
        """
        _response = self._raw_client.list_parent_jobs(request_options=request_options)
        return _response.data

    def read_the_public_leaderboard(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV1LeaderboardResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV1LeaderboardResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.read_the_public_leaderboard()
        """
        _response = self._raw_client.read_the_public_leaderboard(request_options=request_options)
        return _response.data


def _make_default_async_client(
    timeout: typing.Optional[float],
    follow_redirects: typing.Optional[bool],
) -> httpx.AsyncClient:
    try:
        import httpx_aiohttp
    except ImportError:
        pass
    else:
        if follow_redirects is not None:
            return httpx_aiohttp.HttpxAiohttpClient(timeout=timeout, follow_redirects=follow_redirects)
        return httpx_aiohttp.HttpxAiohttpClient(timeout=timeout)

    if follow_redirects is not None:
        return httpx.AsyncClient(timeout=timeout, follow_redirects=follow_redirects)
    return httpx.AsyncClient(timeout=timeout)


class AsyncFernApi:
    """
    Use this class to access the different functions within the SDK. You can instantiate any number of clients with different configuration that will propagate to these functions.

    Parameters
    ----------
    base_url : str
        The base url to use for requests from the client.

    token : typing.Optional[typing.Union[str, typing.Callable[[], str]]]
    headers : typing.Optional[typing.Dict[str, str]]
        Additional headers to send with every request.

    async_token : typing.Optional[typing.Callable[[], typing.Awaitable[str]]]
        An async callable that returns a bearer token. Use this when token acquisition involves async I/O (e.g., refreshing tokens via an async HTTP client). When provided, this is used instead of the synchronous token for async requests.

    timeout : typing.Optional[float]
        The timeout to be used, in seconds, for requests. By default the timeout is 60 seconds, unless a custom httpx client is used, in which case this default is not enforced.

    max_retries : typing.Optional[int]
        The default maximum number of retries for failed requests. Defaults to 2. Per-request `max_retries` in `request_options` takes precedence over this value.

    stream_reconnection_enabled : typing.Optional[bool]
        Whether to automatically reconnect on stream disconnection for resumable streaming endpoints. Defaults to True. Per-request `stream_reconnection_enabled` in `request_options` takes precedence over this value.

    max_stream_reconnection_attempts : typing.Optional[int]
        The maximum number of reconnection attempts for resumable streaming endpoints. Defaults to no limit. Per-request `max_stream_reconnection_attempts` in `request_options` takes precedence over this value.

    follow_redirects : typing.Optional[bool]
        Whether the default httpx client follows redirects or not, this is irrelevant if a custom httpx client is passed in.

    httpx_client : typing.Optional[httpx.AsyncClient]
        The httpx client to use for making requests, a preconfigured client is used by default, however this is useful should you want to pass in any custom httpx configuration.

    logging : typing.Optional[typing.Union[LogConfig, Logger]]
        Configure logging for the SDK. Accepts a LogConfig dict with 'level' (debug/info/warn/error), 'logger' (custom logger implementation), and 'silent' (boolean, defaults to True) fields. You can also pass a pre-configured Logger instance.

    Examples
    --------
    from fern import AsyncFernApi

    client = AsyncFernApi(
        token="YOUR_TOKEN",
        base_url="https://yourhost.com/path/to/api",
    )
    """

    def __init__(
        self,
        *,
        base_url: str,
        token: typing.Optional[typing.Union[str, typing.Callable[[], str]]] = None,
        headers: typing.Optional[typing.Dict[str, str]] = None,
        async_token: typing.Optional[typing.Callable[[], typing.Awaitable[str]]] = None,
        timeout: typing.Optional[float] = None,
        max_retries: typing.Optional[int] = None,
        stream_reconnection_enabled: typing.Optional[bool] = None,
        max_stream_reconnection_attempts: typing.Optional[int] = None,
        follow_redirects: typing.Optional[bool] = True,
        httpx_client: typing.Optional[httpx.AsyncClient] = None,
        logging: typing.Optional[typing.Union[LogConfig, Logger]] = None,
    ):
        _defaulted_timeout = timeout if timeout is not None else 60 if httpx_client is None else None
        _defaulted_max_retries = max_retries if max_retries is not None else 2
        self._client_wrapper = AsyncClientWrapper(
            base_url=base_url,
            token=token,
            headers=headers,
            async_token=async_token,
            httpx_client=httpx_client
            if httpx_client is not None
            else _make_default_async_client(timeout=_defaulted_timeout, follow_redirects=follow_redirects),
            timeout=_defaulted_timeout,
            max_retries=_defaulted_max_retries,
            stream_reconnection_enabled=stream_reconnection_enabled,
            max_stream_reconnection_attempts=max_stream_reconnection_attempts,
            logging=logging,
        )
        self._raw_client = AsyncRawFernApi(client_wrapper=self._client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawFernApi:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFernApi
        """
        return self._raw_client

    async def post_api_v1runs_run_id_replacements_validate(
        self,
        run_id: str,
        *,
        trial_ids: typing.Sequence[str],
        cost_ceiling_usd: float,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LaunchValidation:
        """
        Parameters
        ----------
        run_id : str

        trial_ids : typing.Sequence[str]

        cost_ceiling_usd : float

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LaunchValidation
            Reviewed selection and budget

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.post_api_v1runs_run_id_replacements_validate(
                run_id="run_id",
                trial_ids=["trial_ids"],
                cost_ceiling_usd=1.1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_api_v1runs_run_id_replacements_validate(
            run_id, trial_ids=trial_ids, cost_ceiling_usd=cost_ceiling_usd, request_options=request_options
        )
        return _response.data

    async def get_api_v1runs_run_id_replacements(
        self, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ReplacementView:
        """
        Parameters
        ----------
        run_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReplacementView
            Ephemeral native assembly and reported attempt cost coverage (not infrastructure billing)

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.get_api_v1runs_run_id_replacements(
                run_id="run_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_v1runs_run_id_replacements(run_id, request_options=request_options)
        return _response.data

    async def post_api_v1runs_run_id_replacements(
        self,
        run_id: str,
        *,
        idempotency_key: str,
        trial_ids: typing.Sequence[str],
        cost_ceiling_usd: float,
        fingerprint: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SubmissionResult:
        """
        Parameters
        ----------
        run_id : str

        idempotency_key : str

        trial_ids : typing.Sequence[str]

        cost_ceiling_usd : float

        fingerprint : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SubmissionResult
            Exact retry

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.post_api_v1runs_run_id_replacements(
                run_id="run_id",
                idempotency_key="Idempotency-Key",
                trial_ids=["trial_ids"],
                cost_ceiling_usd=1.1,
                fingerprint="fingerprint",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_api_v1runs_run_id_replacements(
            run_id,
            idempotency_key=idempotency_key,
            trial_ids=trial_ids,
            cost_ceiling_usd=cost_ceiling_usd,
            fingerprint=fingerprint,
            request_options=request_options,
        )
        return _response.data

    async def post_api_v1runs_run_id_inference_review(
        self,
        run_id: str,
        *,
        request: RunInferenceReviewRequest,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RunInferenceReview:
        """
        Review the immutable run configuration against existing owned approval scope for the current image. No recipe, binding override, execution or credential values. Save through the existing inference binding approval endpoint.

        Parameters
        ----------
        run_id : str

        request : RunInferenceReviewRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunInferenceReview
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.post_api_v1runs_run_id_inference_review(
                run_id="run_id",
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_api_v1runs_run_id_inference_review(
            run_id, request=request, request_options=request_options
        )
        return _response.data

    async def post_api_v1inference_bindings_ref_review(
        self,
        ref: str,
        *,
        expected_revision: int,
        model_name: str,
        allowed_hosts: typing.Sequence[str],
        recipe: typing.Optional[WorkbenchRecipe] = OMIT,
        preset: typing.Optional[InferenceReviewRequestPreset] = OMIT,
        base_url: typing.Optional[str] = OMIT,
        model_api: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InferenceReview:
        """
        Operator only; CSRF and write mode required. No query parameters. Revision-checked; Cache-Control: no-store. Values are never accepted or returned.

        Parameters
        ----------
        ref : str

        expected_revision : int

        model_name : str

        allowed_hosts : typing.Sequence[str]

        recipe : typing.Optional[WorkbenchRecipe]

        preset : typing.Optional[InferenceReviewRequestPreset]
            Native agent preset selected from the preset catalog

        base_url : typing.Optional[str]

        model_api : typing.Optional[str]
            Wire API the reviewed endpoint speaks for this preset subject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InferenceReview
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.post_api_v1inference_bindings_ref_review(
                ref="ref",
                expected_revision=1,
                model_name="model_name",
                allowed_hosts=["allowed_hosts"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_api_v1inference_bindings_ref_review(
            ref,
            expected_revision=expected_revision,
            model_name=model_name,
            allowed_hosts=allowed_hosts,
            recipe=recipe,
            preset=preset,
            base_url=base_url,
            model_api=model_api,
            request_options=request_options,
        )
        return _response.data

    async def post_api_v1inference_bindings_ref_approve(
        self,
        ref: str,
        *,
        expected_revision: int,
        review_id: str,
        reviewed_confirmation: str,
        reason: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InferenceBindings:
        """
        Operator only; CSRF and write mode required. No query parameters. Revision-checked; Cache-Control: no-store. Values are never accepted or returned.

        Parameters
        ----------
        ref : str

        expected_revision : int

        review_id : str

        reviewed_confirmation : str

        reason : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InferenceBindings
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.post_api_v1inference_bindings_ref_approve(
                ref="ref",
                expected_revision=1,
                review_id="review_id",
                reviewed_confirmation="reviewed_confirmation",
                reason="reason",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_api_v1inference_bindings_ref_approve(
            ref,
            expected_revision=expected_revision,
            review_id=review_id,
            reviewed_confirmation=reviewed_confirmation,
            reason=reason,
            request_options=request_options,
        )
        return _response.data

    async def patch_api_v1inference_bindings_ref(
        self,
        ref: str,
        *,
        expected_revision: int,
        enabled: bool,
        reason: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InferenceBindings:
        """
        Operator only; CSRF and write mode required. No query parameters. Revision-checked; Cache-Control: no-store. Values are never accepted or returned.

        Parameters
        ----------
        ref : str

        expected_revision : int

        enabled : bool

        reason : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InferenceBindings
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.patch_api_v1inference_bindings_ref(
                ref="ref",
                expected_revision=1,
                enabled=True,
                reason="reason",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.patch_api_v1inference_bindings_ref(
            ref, expected_revision=expected_revision, enabled=enabled, reason=reason, request_options=request_options
        )
        return _response.data

    async def get_api_v1inference_bindings(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> InferenceBindings:
        """
        Owner-scoped registration names, current grants and presence, never secret values. No query parameters. Cache-Control: no-store.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InferenceBindings
            Visible reviewed references

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.get_api_v1inference_bindings()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_v1inference_bindings(request_options=request_options)
        return _response.data

    async def post_api_v1inference_bindings(
        self,
        *,
        expected_revision: int,
        source_env: str,
        label: str,
        reason: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InferenceBindings:
        """
        Operator only; CSRF and write mode required. No query parameters. Revision-checked; Cache-Control: no-store. Values are never accepted or returned.

        Parameters
        ----------
        expected_revision : int

        source_env : str

        label : str

        reason : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InferenceBindings
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.post_api_v1inference_bindings(
                expected_revision=1,
                source_env="source_env",
                label="label",
                reason="reason",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_api_v1inference_bindings(
            expected_revision=expected_revision,
            source_env=source_env,
            label=label,
            reason=reason,
            request_options=request_options,
        )
        return _response.data

    async def read_the_current_session(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.read_the_current_session()


        asyncio.run(main())
        """
        _response = await self._raw_client.read_the_current_session(request_options=request_options)
        return _response.data

    async def read_system_state(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.read_system_state()


        asyncio.run(main())
        """
        _response = await self._raw_client.read_system_state(request_options=request_options)
        return _response.data

    async def list_benchmark_and_agent_presets(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.list_benchmark_and_agent_presets()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_benchmark_and_agent_presets(request_options=request_options)
        return _response.data

    async def read_hf_jobs_hardware_specifications_and_prices(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[GetApiV1HardwareResponseItem]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GetApiV1HardwareResponseItem]
            Current HF catalog; not a capacity or quota guarantee

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.read_hf_jobs_hardware_specifications_and_prices()


        asyncio.run(main())
        """
        _response = await self._raw_client.read_hf_jobs_hardware_specifications_and_prices(
            request_options=request_options
        )
        return _response.data

    async def list_reviewed_installed_agents_and_native_option_schemas(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV1AgentsResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV1AgentsResponse
            Pinned Harbor catalog

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.list_reviewed_installed_agents_and_native_option_schemas()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_reviewed_installed_agents_and_native_option_schemas(
            request_options=request_options
        )
        return _response.data

    async def inspect_native_configuration_without_creating_a_run_or_executing_agent_code(
        self, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> PostApiV1RunsValidateResponse:
        """
        Parameters
        ----------
        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostApiV1RunsValidateResponse
            Native plan counts and effective configuration; not an installation or inference test

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.inspect_native_configuration_without_creating_a_run_or_executing_agent_code(
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.inspect_native_configuration_without_creating_a_run_or_executing_agent_code(
            request=request, request_options=request_options
        )
        return _response.data

    async def list_live_hub_inference_providers_for_a_model(
        self, *, model: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ModelProvidersResponse:
        """
        Parameters
        ----------
        model : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ModelProvidersResponse
            Available providers

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.list_live_hub_inference_providers_for_a_model(
                model="model",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_live_hub_inference_providers_for_a_model(
            model=model, request_options=request_options
        )
        return _response.data

    async def compile_and_validate_a_workbench_recipe(
        self,
        *,
        schema_version: WorkbenchRecipeSchemaVersion,
        name: str,
        setup_command: str,
        run_command: str,
        route_api: WorkbenchRecipeRouteApi,
        setup_timeout_seconds: int,
        environment: typing.Sequence[WorkbenchRecipeEnvironmentBinding],
        outputs: WorkbenchRecipeOutputDeclaration,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        schema_version : WorkbenchRecipeSchemaVersion

        name : str

        setup_command : str

        run_command : str

        route_api : WorkbenchRecipeRouteApi

        setup_timeout_seconds : int

        environment : typing.Sequence[WorkbenchRecipeEnvironmentBinding]

        outputs : WorkbenchRecipeOutputDeclaration

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Success

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            WorkbenchRecipeEnvironmentBinding,
            WorkbenchRecipeEnvironmentBindingSource,
            WorkbenchRecipeOutputDeclaration,
            WorkbenchRecipeRouteApi,
            WorkbenchRecipeSchemaVersion,
        )

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.compile_and_validate_a_workbench_recipe(
                schema_version=WorkbenchRecipeSchemaVersion.V1,
                name="name",
                setup_command="setup_command",
                run_command="run_command",
                route_api=WorkbenchRecipeRouteApi.CHAT_COMPLETIONS,
                setup_timeout_seconds=1,
                environment=[
                    WorkbenchRecipeEnvironmentBinding(
                        name="name",
                        source=WorkbenchRecipeEnvironmentBindingSource.LITERAL,
                    )
                ],
                outputs=WorkbenchRecipeOutputDeclaration(
                    results_path="results_path",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.compile_and_validate_a_workbench_recipe(
            schema_version=schema_version,
            name=name,
            setup_command=setup_command,
            run_command=run_command,
            route_api=route_api,
            setup_timeout_seconds=setup_timeout_seconds,
            environment=environment,
            outputs=outputs,
            request_options=request_options,
        )
        return _response.data

    async def list_setup_tests_owned_by_the_current_actor(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.list_setup_tests_owned_by_the_current_actor()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_setup_tests_owned_by_the_current_actor(request_options=request_options)
        return _response.data

    async def start_a_credentialless_disposable_setup_test(
        self, *, idempotency_key: str, recipe: WorkbenchRecipe, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        idempotency_key : str

        recipe : WorkbenchRecipe

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Success

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            WorkbenchRecipe,
            WorkbenchRecipeEnvironmentBinding,
            WorkbenchRecipeEnvironmentBindingSource,
            WorkbenchRecipeOutputDeclaration,
            WorkbenchRecipeRouteApi,
            WorkbenchRecipeSchemaVersion,
        )

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.start_a_credentialless_disposable_setup_test(
                idempotency_key="Idempotency-Key",
                recipe=WorkbenchRecipe(
                    schema_version=WorkbenchRecipeSchemaVersion.V1,
                    name="name",
                    setup_command="setup_command",
                    run_command="run_command",
                    route_api=WorkbenchRecipeRouteApi.CHAT_COMPLETIONS,
                    setup_timeout_seconds=1,
                    environment=[
                        WorkbenchRecipeEnvironmentBinding(
                            name="name",
                            source=WorkbenchRecipeEnvironmentBindingSource.LITERAL,
                        )
                    ],
                    outputs=WorkbenchRecipeOutputDeclaration(
                        results_path="results_path",
                    ),
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.start_a_credentialless_disposable_setup_test(
            idempotency_key=idempotency_key, recipe=recipe, request_options=request_options
        )
        return _response.data

    async def read_one_actor_owned_setup_test(
        self, setup_test_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        setup_test_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.read_one_actor_owned_setup_test(
                setup_test_id="setup_test_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.read_one_actor_owned_setup_test(
            setup_test_id, request_options=request_options
        )
        return _response.data

    async def cancel_one_actor_owned_setup_test(
        self, setup_test_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        setup_test_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.cancel_one_actor_owned_setup_test(
                setup_test_id="setup_test_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.cancel_one_actor_owned_setup_test(
            setup_test_id, request_options=request_options
        )
        return _response.data

    async def read_bounded_setup_test_logs(
        self, setup_test_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        setup_test_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.read_bounded_setup_test_logs(
                setup_test_id="setup_test_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.read_bounded_setup_test_logs(setup_test_id, request_options=request_options)
        return _response.data

    async def read_one_bounded_setup_test_file_preview(
        self, setup_test_id: str, file_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        setup_test_id : str

        file_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.read_one_bounded_setup_test_file_preview(
                setup_test_id="setup_test_id",
                file_id="file_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.read_one_bounded_setup_test_file_preview(
            setup_test_id, file_id, request_options=request_options
        )
        return _response.data

    async def list_runs(self, *, request_options: typing.Optional[RequestOptions] = None) -> GetApiV1RunsResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV1RunsResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.list_runs()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_runs(request_options=request_options)
        return _response.data

    async def submit_a_reviewed_preset_or_attested_workbench_run(
        self,
        *,
        idempotency_key: str,
        request: PostApiV1RunsRequestBody,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        idempotency_key : str

        request : PostApiV1RunsRequestBody

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Success

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            PresetSubmission,
            PresetSubmissionBenchmark,
            PresetSubmissionHarness,
            PresetSubmissionModel,
        )

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.submit_a_reviewed_preset_or_attested_workbench_run(
                idempotency_key="Idempotency-Key",
                request=PresetSubmission(
                    benchmark=PresetSubmissionBenchmark(
                        name="name",
                        preset="preset",
                    ),
                    model=PresetSubmissionModel(
                        id="id",
                        reasoning_effort="reasoning_effort",
                    ),
                    harness=PresetSubmissionHarness(
                        agent="agent",
                        version="version",
                    ),
                    cost_ceiling_usd=1.1,
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.submit_a_reviewed_preset_or_attested_workbench_run(
            idempotency_key=idempotency_key, request=request, request_options=request_options
        )
        return _response.data

    async def validate_and_submit_a_diagnostic_native_harbor_job_config(
        self,
        *,
        idempotency_key: str,
        harbor_hf_cost_ceiling_usd: float,
        request: typing.Dict[str, typing.Any],
        harbor_hf_validation: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        idempotency_key : str

        harbor_hf_cost_ceiling_usd : float
            Maximum reported trial-attempt cost for the complete campaign.

        request : typing.Dict[str, typing.Any]

        harbor_hf_validation : typing.Optional[str]
            Fingerprint from Validate. A changed configuration or policy returns 409.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.validate_and_submit_a_diagnostic_native_harbor_job_config(
                idempotency_key="Idempotency-Key",
                harbor_hf_cost_ceiling_usd=1.1,
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.validate_and_submit_a_diagnostic_native_harbor_job_config(
            idempotency_key=idempotency_key,
            harbor_hf_cost_ceiling_usd=harbor_hf_cost_ceiling_usd,
            request=request,
            harbor_hf_validation=harbor_hf_validation,
            request_options=request_options,
        )
        return _response.data

    async def read_one_run(self, run_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> RunView:
        """
        Parameters
        ----------
        run_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunView
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.read_one_run(
                run_id="run_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.read_one_run(run_id, request_options=request_options)
        return _response.data

    async def append_audited_shared_estimate_rates_operator_only_no_execution_effects(
        self,
        run_id: str,
        *,
        expected_revision: int,
        reason: str,
        pricing: LaunchPricing,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RunPricingCorrections:
        """
        Parameters
        ----------
        run_id : str

        expected_revision : int

        reason : str

        pricing : LaunchPricing

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunPricingCorrections
            Validated full correction history

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, LaunchPricing, LaunchPricingCurrency

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.append_audited_shared_estimate_rates_operator_only_no_execution_effects(
                run_id="run_id",
                expected_revision=1,
                reason="reason",
                pricing=LaunchPricing(
                    currency=LaunchPricingCurrency.USD,
                    input_usd_per_million=1.1,
                    output_usd_per_million=1.1,
                    cached_usd_per_million=1.1,
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.append_audited_shared_estimate_rates_operator_only_no_execution_effects(
            run_id, expected_revision=expected_revision, reason=reason, pricing=pricing, request_options=request_options
        )
        return _response.data

    async def archive_or_restore_shared_runs_visibility_operator_only(
        self,
        run_id: str,
        *,
        archived: bool,
        expected_revision: int,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Optional[RunPresentation]:
        """
        Parameters
        ----------
        run_id : str

        archived : bool

        expected_revision : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Optional[RunPresentation]
            Current presentation; null means never archived

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.archive_or_restore_shared_runs_visibility_operator_only(
                run_id="run_id",
                archived=True,
                expected_revision=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.archive_or_restore_shared_runs_visibility_operator_only(
            run_id, archived=archived, expected_revision=expected_revision, request_options=request_options
        )
        return _response.data

    async def pause_a_run(
        self, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        run_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.pause_a_run(
                run_id="run_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.pause_a_run(run_id, request_options=request_options)
        return _response.data

    async def resume_a_run(
        self, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        run_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.resume_a_run(
                run_id="run_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.resume_a_run(run_id, request_options=request_options)
        return _response.data

    async def cancel_a_run(
        self, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        run_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.cancel_a_run(
                run_id="run_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.cancel_a_run(run_id, request_options=request_options)
        return _response.data

    async def observe_native_trial_artifacts_and_run_owned_hf_jobs_not_a_scheduler(
        self, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TrialProgress:
        """
        Parameters
        ----------
        run_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TrialProgress
            Allowlisted artifact observations

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.observe_native_trial_artifacts_and_run_owned_hf_jobs_not_a_scheduler(
                run_id="run_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.observe_native_trial_artifacts_and_run_owned_hf_jobs_not_a_scheduler(
            run_id, request_options=request_options
        )
        return _response.data

    async def list_native_trial_identities_for_one_run(
        self, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV1RunsRunIdTrialsResponse:
        """
        Parameters
        ----------
        run_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV1RunsRunIdTrialsResponse
            Native result.id and exception type for operator selection

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.list_native_trial_identities_for_one_run(
                run_id="run_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_native_trial_identities_for_one_run(
            run_id, request_options=request_options
        )
        return _response.data

    async def read_one_trial_result(
        self, run_id: str, trial_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        run_id : str

        trial_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.read_one_trial_result(
                run_id="run_id",
                trial_name="trial_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.read_one_trial_result(run_id, trial_name, request_options=request_options)
        return _response.data

    async def list_parent_jobs(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.list_parent_jobs()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_parent_jobs(request_options=request_options)
        return _response.data

    async def read_the_public_leaderboard(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV1LeaderboardResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV1LeaderboardResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.read_the_public_leaderboard()


        asyncio.run(main())
        """
        _response = await self._raw_client.read_the_public_leaderboard(request_options=request_options)
        return _response.data

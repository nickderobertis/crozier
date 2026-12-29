

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .core.request_options import RequestOptions
from .environment import FernApiEnvironment
from .raw_client import AsyncRawFernApi, RawFernApi
from .types.activity_item_detail import ActivityItemDetail
from .types.activity_list_response import ActivityListResponse
from .types.anthropic_message import AnthropicMessage
from .types.anthropic_messages_create_request_system import AnthropicMessagesCreateRequestSystem
from .types.anthropic_messages_create_request_tool_choice import AnthropicMessagesCreateRequestToolChoice
from .types.api_key_create_response import ApiKeyCreateResponse
from .types.api_key_list_response import ApiKeyListResponse
from .types.audit_log_response import AuditLogResponse
from .types.batch_create_request_window import BatchCreateRequestWindow
from .types.batch_list_response import BatchListResponse
from .types.batch_response import BatchResponse
from .types.batch_results_response import BatchResultsResponse
from .types.billing_balance_response import BillingBalanceResponse
from .types.billing_summary_response import BillingSummaryResponse
from .types.catalog_list_response import CatalogListResponse
from .types.catalog_model_response import CatalogModelResponse
from .types.chat_completion_create_request_reasoning_effort import ChatCompletionCreateRequestReasoningEffort
from .types.chat_completion_create_request_stop import ChatCompletionCreateRequestStop
from .types.chat_completion_create_request_tool_choice import ChatCompletionCreateRequestToolChoice
from .types.chat_message import ChatMessage
from .types.create_embedding_request_encoding_format import CreateEmbeddingRequestEncodingFormat
from .types.create_embedding_request_input import CreateEmbeddingRequestInput
from .types.custom_model_create_request_architecture import CustomModelCreateRequestArchitecture
from .types.custom_model_create_request_artifact_type import CustomModelCreateRequestArtifactType
from .types.custom_model_create_request_modality import CustomModelCreateRequestModality
from .types.department_item import DepartmentItem
from .types.department_list_response import DepartmentListResponse
from .types.deployment_create_request_model_source import DeploymentCreateRequestModelSource
from .types.deployment_create_request_performance import DeploymentCreateRequestPerformance
from .types.deployment_create_request_region import DeploymentCreateRequestRegion
from .types.deployment_list_response import DeploymentListResponse
from .types.deployment_response import DeploymentResponse
from .types.device_code_response import DeviceCodeResponse
from .types.device_token_response import DeviceTokenResponse
from .types.forgot_password_response import ForgotPasswordResponse
from .types.inference_request import InferenceRequest
from .types.invite_accept_response import InviteAcceptResponse
from .types.invite_item import InviteItem
from .types.invite_list_response import InviteListResponse
from .types.invite_preview_response import InvitePreviewResponse
from .types.ledger_list_response import LedgerListResponse
from .types.link_o_auth_response import LinkOAuthResponse
from .types.linked_accounts_response import LinkedAccountsResponse
from .types.login_response import LoginResponse
from .types.member_item import MemberItem
from .types.member_list_response import MemberListResponse
from .types.member_model_cap_request import MemberModelCapRequest
from .types.member_update_request_role import MemberUpdateRequestRole
from .types.model_deployment_request_response import ModelDeploymentRequestResponse
from .types.model_policy_response import ModelPolicyResponse
from .types.model_search_response import ModelSearchResponse
from .types.o_auth_complete_request_provider import OAuthCompleteRequestProvider
from .types.org_api_key_item import OrgApiKeyItem
from .types.org_api_key_list_response import OrgApiKeyListResponse
from .types.organization_response import OrganizationResponse
from .types.reasoning_config import ReasoningConfig
from .types.reset_password_response import ResetPasswordResponse
from .types.response_create_request_input import ResponseCreateRequestInput
from .types.response_create_request_tool_choice import ResponseCreateRequestToolChoice
from .types.response_item import ResponseItem
from .types.response_list import ResponseList
from .types.response_metadata import ResponseMetadata
from .types.response_text_config import ResponseTextConfig
from .types.signup_response import SignupResponse
from .types.spend_policy_response import SpendPolicyResponse
from .types.stream_create_request_window import StreamCreateRequestWindow
from .types.stream_detail_response import StreamDetailResponse
from .types.stream_event_list_response import StreamEventListResponse
from .types.stream_list_response import StreamListResponse
from .types.stream_options import StreamOptions
from .types.stream_patch_request_status import StreamPatchRequestStatus
from .types.team_me_response import TeamMeResponse
from .types.team_member_item import TeamMemberItem
from .types.topup_create_response import TopupCreateResponse
from .types.usage_by_department_response import UsageByDepartmentResponse
from .types.usage_by_key_response import UsageByKeyResponse
from .types.usage_by_member_response import UsageByMemberResponse
from .types.usage_daily_response import UsageDailyResponse
from .types.usage_summary_response import UsageSummaryResponse
from .types.user_response import UserResponse
from .types.v1chat_completions_create_chat_completion_response import V1ChatCompletionsCreateChatCompletionResponse
from .types.v1messages_create_message_response import V1MessagesCreateMessageResponse
from .types.v1models_list_models_response import V1ModelsListModelsResponse
from .types.v1responses_create_response_response import V1ResponsesCreateResponseResponse


OMIT = typing.cast(typing.Any, ...)


class FernApi:
    """
    Use this class to access the different functions within the SDK. You can instantiate any number of clients with different configuration that will propagate to these functions.

    Parameters
    ----------
    base_url : typing.Optional[str]
        The base url to use for requests from the client.

    environment : FernApiEnvironment
        The environment to use for requests from the client. from .environment import FernApiEnvironment



        Defaults to FernApiEnvironment.DEFAULT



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

    client = FernApi()
    """

    def __init__(
        self,
        *,
        base_url: typing.Optional[str] = None,
        environment: FernApiEnvironment = FernApiEnvironment.DEFAULT,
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
            base_url=_get_base_url(base_url=base_url, environment=environment),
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

    def v1health_health(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Dict[str, str]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, str]
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.v1health_health()
        """
        _response = self._raw_client.v1health_health(request_options=request_options)
        return _response.data

    def v1health_health_head(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Dict[str, str]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.v1health_health_head()
        """
        _response = self._raw_client.v1health_health_head(request_options=request_options)
        return _response.headers

    def v1health_ready_ready(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Dict[str, str]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, str]
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.v1health_ready_ready()
        """
        _response = self._raw_client.v1health_ready_ready(request_options=request_options)
        return _response.data

    def v1health_ready_ready_head(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, str]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.v1health_ready_ready_head()
        """
        _response = self._raw_client.v1health_ready_ready_head(request_options=request_options)
        return _response.headers

    def control_v1auth_api_keys_list_api_keys(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiKeyListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiKeyListResponse
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.control_v1auth_api_keys_list_api_keys()
        """
        _response = self._raw_client.control_v1auth_api_keys_list_api_keys(request_options=request_options)
        return _response.data

    def control_v1auth_api_keys_create_api_key(
        self,
        *,
        name: str,
        tag: typing.Optional[str] = OMIT,
        monthly_limit_micros: typing.Optional[int] = OMIT,
        daily_limit_micros: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiKeyCreateResponse:
        """
        Parameters
        ----------
        name : str

        tag : typing.Optional[str]

        monthly_limit_micros : typing.Optional[int]

        daily_limit_micros : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiKeyCreateResponse
            Document created, URL follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.control_v1auth_api_keys_create_api_key(
            name="name",
        )
        """
        _response = self._raw_client.control_v1auth_api_keys_create_api_key(
            name=name,
            tag=tag,
            monthly_limit_micros=monthly_limit_micros,
            daily_limit_micros=daily_limit_micros,
            request_options=request_options,
        )
        return _response.data

    def control_v1auth_forgot_password_forgot_password(
        self,
        *,
        email: str,
        captcha_token: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ForgotPasswordResponse:
        """
        Parameters
        ----------
        email : str

        captcha_token : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ForgotPasswordResponse
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.control_v1auth_forgot_password_forgot_password(
            email="email",
        )
        """
        _response = self._raw_client.control_v1auth_forgot_password_forgot_password(
            email=email, captcha_token=captcha_token, request_options=request_options
        )
        return _response.data

    def control_v1auth_link_oauth_link_oauth(
        self,
        *,
        provider: OAuthCompleteRequestProvider,
        id_token: typing.Optional[str] = OMIT,
        access_token: typing.Optional[str] = OMIT,
        invite_token: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LinkOAuthResponse:
        """
        Parameters
        ----------
        provider : OAuthCompleteRequestProvider

        id_token : typing.Optional[str]

        access_token : typing.Optional[str]

        invite_token : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LinkOAuthResponse
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi, OAuthCompleteRequestProvider

        client = FernApi()
        client.control_v1auth_link_oauth_link_oauth(
            provider=OAuthCompleteRequestProvider.GOOGLE,
        )
        """
        _response = self._raw_client.control_v1auth_link_oauth_link_oauth(
            provider=provider,
            id_token=id_token,
            access_token=access_token,
            invite_token=invite_token,
            request_options=request_options,
        )
        return _response.data

    def control_v1auth_linked_accounts_linked_accounts(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LinkedAccountsResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LinkedAccountsResponse
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.control_v1auth_linked_accounts_linked_accounts()
        """
        _response = self._raw_client.control_v1auth_linked_accounts_linked_accounts(request_options=request_options)
        return _response.data

    def control_v1auth_login_login(
        self,
        *,
        username: str,
        password: str,
        captcha_token: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LoginResponse:
        """
        Parameters
        ----------
        username : str

        password : str

        captcha_token : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LoginResponse
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.control_v1auth_login_login(
            username="username",
            password="password",
        )
        """
        _response = self._raw_client.control_v1auth_login_login(
            username=username, password=password, captcha_token=captcha_token, request_options=request_options
        )
        return _response.data

    def control_v1auth_me_me(self, *, request_options: typing.Optional[RequestOptions] = None) -> UserResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserResponse
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.control_v1auth_me_me()
        """
        _response = self._raw_client.control_v1auth_me_me(request_options=request_options)
        return _response.data

    def control_v1auth_oauth_complete_oauth_complete(
        self,
        *,
        provider: OAuthCompleteRequestProvider,
        id_token: typing.Optional[str] = OMIT,
        access_token: typing.Optional[str] = OMIT,
        invite_token: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LoginResponse:
        """
        Parameters
        ----------
        provider : OAuthCompleteRequestProvider

        id_token : typing.Optional[str]

        access_token : typing.Optional[str]

        invite_token : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LoginResponse
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi, OAuthCompleteRequestProvider

        client = FernApi()
        client.control_v1auth_oauth_complete_oauth_complete(
            provider=OAuthCompleteRequestProvider.GOOGLE,
        )
        """
        _response = self._raw_client.control_v1auth_oauth_complete_oauth_complete(
            provider=provider,
            id_token=id_token,
            access_token=access_token,
            invite_token=invite_token,
            request_options=request_options,
        )
        return _response.data

    def control_v1auth_reset_password_reset_password(
        self, *, token: str, password: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ResetPasswordResponse:
        """
        Parameters
        ----------
        token : str

        password : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResetPasswordResponse
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.control_v1auth_reset_password_reset_password(
            token="token",
            password="password",
        )
        """
        _response = self._raw_client.control_v1auth_reset_password_reset_password(
            token=token, password=password, request_options=request_options
        )
        return _response.data

    def control_v1auth_api_keys_key_id_revoke_api_key(
        self, key_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        key_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.control_v1auth_api_keys_key_id_revoke_api_key(
            key_id="key_id",
        )
        """
        _response = self._raw_client.control_v1auth_api_keys_key_id_revoke_api_key(
            key_id, request_options=request_options
        )
        return _response.data

    def control_v1auth_signup_signup(
        self,
        *,
        email: str,
        password: str,
        captcha_token: typing.Optional[str] = OMIT,
        invite_token: typing.Optional[str] = OMIT,
        team_invite_token: typing.Optional[str] = OMIT,
        phone_number: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SignupResponse:
        """
        Parameters
        ----------
        email : str

        password : str

        captcha_token : typing.Optional[str]

        invite_token : typing.Optional[str]

        team_invite_token : typing.Optional[str]

        phone_number : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SignupResponse
            Document created, URL follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.control_v1auth_signup_signup(
            email="email",
            password="password",
        )
        """
        _response = self._raw_client.control_v1auth_signup_signup(
            email=email,
            password=password,
            captcha_token=captcha_token,
            invite_token=invite_token,
            team_invite_token=team_invite_token,
            phone_number=phone_number,
            request_options=request_options,
        )
        return _response.data

    def control_v1auth_linked_accounts_provider_unlink_oauth(
        self, provider: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        provider : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.control_v1auth_linked_accounts_provider_unlink_oauth(
            provider="provider",
        )
        """
        _response = self._raw_client.control_v1auth_linked_accounts_provider_unlink_oauth(
            provider, request_options=request_options
        )
        return _response.data

    def control_v1auth_verify_email_verify_email(
        self, *, token: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Parameters
        ----------
        token : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.control_v1auth_verify_email_verify_email(
            token="token",
        )
        """
        _response = self._raw_client.control_v1auth_verify_email_verify_email(
            token=token, request_options=request_options
        )
        return _response.data

    def v1auth_me_me(self, *, request_options: typing.Optional[RequestOptions] = None) -> UserResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserResponse
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.v1auth_me_me()
        """
        _response = self._raw_client.v1auth_me_me(request_options=request_options)
        return _response.data

    def v1oauth_device_code_device_code(
        self,
        *,
        client_id: str,
        device_label: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DeviceCodeResponse:
        """
        Parameters
        ----------
        client_id : str

        device_label : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeviceCodeResponse
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.v1oauth_device_code_device_code(
            client_id="client_id",
        )
        """
        _response = self._raw_client.v1oauth_device_code_device_code(
            client_id=client_id, device_label=device_label, request_options=request_options
        )
        return _response.data

    def v1oauth_revoke_revoke(
        self, *, token: str, client_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        token : str

        client_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.v1oauth_revoke_revoke(
            token="token",
            client_id="client_id",
        )
        """
        _response = self._raw_client.v1oauth_revoke_revoke(
            token=token, client_id=client_id, request_options=request_options
        )
        return _response.data

    def v1oauth_token_token(
        self,
        *,
        grant_type: str,
        client_id: str,
        device_code: typing.Optional[str] = OMIT,
        refresh_token: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DeviceTokenResponse:
        """
        Parameters
        ----------
        grant_type : str

        client_id : str

        device_code : typing.Optional[str]

        refresh_token : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeviceTokenResponse
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.v1oauth_token_token(
            grant_type="grant_type",
            client_id="client_id",
        )
        """
        _response = self._raw_client.v1oauth_token_token(
            grant_type=grant_type,
            client_id=client_id,
            device_code=device_code,
            refresh_token=refresh_token,
            request_options=request_options,
        )
        return _response.data

    def v1batches_batch_id_cancel_cancel_batch(
        self, batch_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BatchResponse:
        """
        Parameters
        ----------
        batch_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BatchResponse
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.v1batches_batch_id_cancel_cancel_batch(
            batch_id="batch_id",
        )
        """
        _response = self._raw_client.v1batches_batch_id_cancel_cancel_batch(batch_id, request_options=request_options)
        return _response.data

    def v1batches_list_batches(self, *, request_options: typing.Optional[RequestOptions] = None) -> BatchListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BatchListResponse
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.v1batches_list_batches()
        """
        _response = self._raw_client.v1batches_list_batches(request_options=request_options)
        return _response.data

    def v1batches_create_batch(
        self,
        *,
        requests: typing.Sequence[InferenceRequest],
        window: typing.Optional[BatchCreateRequestWindow] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BatchResponse:
        """
        Parameters
        ----------
        requests : typing.Sequence[InferenceRequest]
            One or more inference rows sharing the same `body.model`. Each `body` is normalized to chat-completions shape at create (Responses `input` → `messages`), validated, then enqueued. Invalid rows return HTTP 400 with `requests[i]` and optional `custom_id`.

        window : typing.Optional[BatchCreateRequestWindow]
            Completion window for every row in the batch (`"24h"` is the only supported value).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BatchResponse
            Document created, URL follows

        Examples
        --------
        from fern import FernApi, InferenceRequest

        client = FernApi()
        client.v1batches_create_batch(
            requests=[
                InferenceRequest(
                    body={"key": "value"},
                )
            ],
        )
        """
        _response = self._raw_client.v1batches_create_batch(
            requests=requests, window=window, request_options=request_options
        )
        return _response.data

    def v1batches_batch_id_get_batch(
        self, batch_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BatchResponse:
        """
        Parameters
        ----------
        batch_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BatchResponse
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.v1batches_batch_id_get_batch(
            batch_id="batch_id",
        )
        """
        _response = self._raw_client.v1batches_batch_id_get_batch(batch_id, request_options=request_options)
        return _response.data

    def v1batches_batch_id_results_get_results(
        self, batch_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BatchResultsResponse:
        """
        Parameters
        ----------
        batch_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BatchResultsResponse
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.v1batches_batch_id_results_get_results(
            batch_id="batch_id",
        )
        """
        _response = self._raw_client.v1batches_batch_id_results_get_results(batch_id, request_options=request_options)
        return _response.data

    def v1batches_batch_id_results_jsonl_get_results_jsonl(
        self, batch_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        Parameters
        ----------
        batch_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.v1batches_batch_id_results_jsonl_get_results_jsonl(
            batch_id="batch_id",
        )
        """
        _response = self._raw_client.v1batches_batch_id_results_jsonl_get_results_jsonl(
            batch_id, request_options=request_options
        )
        return _response.data

    def control_v1billing_topups_create_topup(
        self, *, nonce: str, amount_usd: str, request_options: typing.Optional[RequestOptions] = None
    ) -> TopupCreateResponse:
        """
        Parameters
        ----------
        nonce : str
            Client-generated nonce to stabilize idempotency.

        amount_usd : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TopupCreateResponse
            Document created, URL follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.control_v1billing_topups_create_topup(
            nonce="nonce",
            amount_usd="amount_usd",
        )
        """
        _response = self._raw_client.control_v1billing_topups_create_topup(
            nonce=nonce, amount_usd=amount_usd, request_options=request_options
        )
        return _response.data

    def control_v1billing_balance_get_balance(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BillingBalanceResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BillingBalanceResponse
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.control_v1billing_balance_get_balance()
        """
        _response = self._raw_client.control_v1billing_balance_get_balance(request_options=request_options)
        return _response.data

    def control_v1billing_summary_get_summary(
        self, *, days: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> BillingSummaryResponse:
        """
        Parameters
        ----------
        days : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BillingSummaryResponse
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.control_v1billing_summary_get_summary()
        """
        _response = self._raw_client.control_v1billing_summary_get_summary(days=days, request_options=request_options)
        return _response.data

    def control_v1billing_transactions_get_transactions(
        self,
        *,
        limit: typing.Optional[int] = None,
        starting_after: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LedgerListResponse:
        """
        Parameters
        ----------
        limit : typing.Optional[int]

        starting_after : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LedgerListResponse
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.control_v1billing_transactions_get_transactions()
        """
        _response = self._raw_client.control_v1billing_transactions_get_transactions(
            limit=limit, starting_after=starting_after, request_options=request_options
        )
        return _response.data

    def control_v1teams_me_members_list_members(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> MemberListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MemberListResponse
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.control_v1teams_me_members_list_members()
        """
        _response = self._raw_client.control_v1teams_me_members_list_members(request_options=request_options)
        return _response.data

    def control_v1teams_me_members_add_member(
        self, *, email: str, request_options: typing.Optional[RequestOptions] = None
    ) -> TeamMemberItem:
        """
        Parameters
        ----------
        email : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TeamMemberItem
            Document created, URL follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.control_v1teams_me_members_add_member(
            email="email",
        )
        """
        _response = self._raw_client.control_v1teams_me_members_add_member(email=email, request_options=request_options)
        return _response.data

    def control_v1teams_me_get_me(self, *, request_options: typing.Optional[RequestOptions] = None) -> TeamMeResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TeamMeResponse
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.control_v1teams_me_get_me()
        """
        _response = self._raw_client.control_v1teams_me_get_me(request_options=request_options)
        return _response.data

    def control_v1teams_me_update_me(
        self,
        *,
        zero_data_retention_enabled: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TeamMeResponse:
        """
        Parameters
        ----------
        zero_data_retention_enabled : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TeamMeResponse
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.control_v1teams_me_update_me()
        """
        _response = self._raw_client.control_v1teams_me_update_me(
            zero_data_retention_enabled=zero_data_retention_enabled, request_options=request_options
        )
        return _response.data

    def control_v1teams_me_members_user_id_remove_member(
        self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        user_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.control_v1teams_me_members_user_id_remove_member(
            user_id="user_id",
        )
        """
        _response = self._raw_client.control_v1teams_me_members_user_id_remove_member(
            user_id, request_options=request_options
        )
        return _response.data

    def control_v1teams_me_members_user_id_update_member(
        self,
        user_id: str,
        *,
        role: typing.Optional[MemberUpdateRequestRole] = OMIT,
        department_id: typing.Optional[str] = OMIT,
        is_department_head: typing.Optional[bool] = OMIT,
        is_active: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MemberItem:
        """
        Parameters
        ----------
        user_id : str

        role : typing.Optional[MemberUpdateRequestRole]

        department_id : typing.Optional[str]

        is_department_head : typing.Optional[bool]

        is_active : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MemberItem
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.control_v1teams_me_members_user_id_update_member(
            user_id="user_id",
        )
        """
        _response = self._raw_client.control_v1teams_me_members_user_id_update_member(
            user_id,
            role=role,
            department_id=department_id,
            is_department_head=is_department_head,
            is_active=is_active,
            request_options=request_options,
        )
        return _response.data

    def control_v1teams_me_departments_list_departments(
        self, *, include_deleted: typing.Optional[bool] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> DepartmentListResponse:
        """
        Parameters
        ----------
        include_deleted : typing.Optional[bool]
            Include soft-deleted departments

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DepartmentListResponse
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.control_v1teams_me_departments_list_departments()
        """
        _response = self._raw_client.control_v1teams_me_departments_list_departments(
            include_deleted=include_deleted, request_options=request_options
        )
        return _response.data

    def control_v1teams_me_departments_create_department(
        self, *, name: str, request_options: typing.Optional[RequestOptions] = None
    ) -> DepartmentItem:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DepartmentItem
            Document created, URL follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.control_v1teams_me_departments_create_department(
            name="name",
        )
        """
        _response = self._raw_client.control_v1teams_me_departments_create_department(
            name=name, request_options=request_options
        )
        return _response.data

    def control_v1teams_me_invites_list_invites(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> InviteListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InviteListResponse
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.control_v1teams_me_invites_list_invites()
        """
        _response = self._raw_client.control_v1teams_me_invites_list_invites(request_options=request_options)
        return _response.data

    def control_v1teams_me_invites_create_invite(
        self,
        *,
        email: str,
        department_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InviteItem:
        """
        Parameters
        ----------
        email : str

        department_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InviteItem
            Document created, URL follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.control_v1teams_me_invites_create_invite(
            email="email",
        )
        """
        _response = self._raw_client.control_v1teams_me_invites_create_invite(
            email=email, department_id=department_id, request_options=request_options
        )
        return _response.data

    def control_v1teams_me_departments_department_id_delete_department(
        self, department_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        department_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.control_v1teams_me_departments_department_id_delete_department(
            department_id="department_id",
        )
        """
        _response = self._raw_client.control_v1teams_me_departments_department_id_delete_department(
            department_id, request_options=request_options
        )
        return _response.data

    def control_v1teams_me_departments_department_id_update_department(
        self,
        department_id: str,
        *,
        name: typing.Optional[str] = OMIT,
        monthly_limit_micros: typing.Optional[int] = OMIT,
        daily_limit_micros: typing.Optional[int] = OMIT,
        member_default_monthly_limit_micros: typing.Optional[int] = OMIT,
        member_default_daily_limit_micros: typing.Optional[int] = OMIT,
        model_allowlist: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DepartmentItem:
        """
        Parameters
        ----------
        department_id : str

        name : typing.Optional[str]

        monthly_limit_micros : typing.Optional[int]

        daily_limit_micros : typing.Optional[int]

        member_default_monthly_limit_micros : typing.Optional[int]

        member_default_daily_limit_micros : typing.Optional[int]

        model_allowlist : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DepartmentItem
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.control_v1teams_me_departments_department_id_update_department(
            department_id="department_id",
        )
        """
        _response = self._raw_client.control_v1teams_me_departments_department_id_update_department(
            department_id,
            name=name,
            monthly_limit_micros=monthly_limit_micros,
            daily_limit_micros=daily_limit_micros,
            member_default_monthly_limit_micros=member_default_monthly_limit_micros,
            member_default_daily_limit_micros=member_default_daily_limit_micros,
            model_allowlist=model_allowlist,
            request_options=request_options,
        )
        return _response.data

    def control_v1teams_me_audit_log_get_audit_log(
        self,
        *,
        action: typing.Optional[str] = None,
        q: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AuditLogResponse:
        """
        Parameters
        ----------
        action : typing.Optional[str]
            Filter to one action

        q : typing.Optional[str]
            Search actor, target or action text

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuditLogResponse
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.control_v1teams_me_audit_log_get_audit_log()
        """
        _response = self._raw_client.control_v1teams_me_audit_log_get_audit_log(
            action=action, q=q, limit=limit, request_options=request_options
        )
        return _response.data

    def control_v1teams_me_model_policy_get_model_policy(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ModelPolicyResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ModelPolicyResponse
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.control_v1teams_me_model_policy_get_model_policy()
        """
        _response = self._raw_client.control_v1teams_me_model_policy_get_model_policy(request_options=request_options)
        return _response.data

    def control_v1teams_me_model_policy_update_model_policy(
        self,
        *,
        org_allowlist: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ModelPolicyResponse:
        """
        Parameters
        ----------
        org_allowlist : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ModelPolicyResponse
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.control_v1teams_me_model_policy_update_model_policy()
        """
        _response = self._raw_client.control_v1teams_me_model_policy_update_model_policy(
            org_allowlist=org_allowlist, request_options=request_options
        )
        return _response.data

    def control_v1teams_me_organization_get_organization(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OrganizationResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OrganizationResponse
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.control_v1teams_me_organization_get_organization()
        """
        _response = self._raw_client.control_v1teams_me_organization_get_organization(request_options=request_options)
        return _response.data

    def control_v1teams_me_organization_update_organization(
        self,
        *,
        name: typing.Optional[str] = OMIT,
        departments_enabled: typing.Optional[bool] = OMIT,
        zero_data_retention_enabled: typing.Optional[bool] = OMIT,
        alert_threshold_pct: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OrganizationResponse:
        """
        Parameters
        ----------
        name : typing.Optional[str]

        departments_enabled : typing.Optional[bool]

        zero_data_retention_enabled : typing.Optional[bool]

        alert_threshold_pct : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OrganizationResponse
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.control_v1teams_me_organization_update_organization()
        """
        _response = self._raw_client.control_v1teams_me_organization_update_organization(
            name=name,
            departments_enabled=departments_enabled,
            zero_data_retention_enabled=zero_data_retention_enabled,
            alert_threshold_pct=alert_threshold_pct,
            request_options=request_options,
        )
        return _response.data

    def control_v1teams_me_spend_policy_get_spend_policy(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SpendPolicyResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SpendPolicyResponse
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.control_v1teams_me_spend_policy_get_spend_policy()
        """
        _response = self._raw_client.control_v1teams_me_spend_policy_get_spend_policy(request_options=request_options)
        return _response.data

    def control_v1teams_me_spend_policy_update_spend_policy(
        self,
        *,
        monthly_limit_micros: typing.Optional[int] = OMIT,
        daily_limit_micros: typing.Optional[int] = OMIT,
        member_default_monthly_limit_micros: typing.Optional[int] = OMIT,
        member_default_daily_limit_micros: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SpendPolicyResponse:
        """
        Parameters
        ----------
        monthly_limit_micros : typing.Optional[int]

        daily_limit_micros : typing.Optional[int]

        member_default_monthly_limit_micros : typing.Optional[int]

        member_default_daily_limit_micros : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SpendPolicyResponse
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.control_v1teams_me_spend_policy_update_spend_policy()
        """
        _response = self._raw_client.control_v1teams_me_spend_policy_update_spend_policy(
            monthly_limit_micros=monthly_limit_micros,
            daily_limit_micros=daily_limit_micros,
            member_default_monthly_limit_micros=member_default_monthly_limit_micros,
            member_default_daily_limit_micros=member_default_daily_limit_micros,
            request_options=request_options,
        )
        return _response.data

    def control_v1teams_me_api_keys_list_api_keys(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OrgApiKeyListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OrgApiKeyListResponse
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.control_v1teams_me_api_keys_list_api_keys()
        """
        _response = self._raw_client.control_v1teams_me_api_keys_list_api_keys(request_options=request_options)
        return _response.data

    def control_v1teams_me_departments_department_id_restore_restore_department(
        self, department_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DepartmentItem:
        """
        Parameters
        ----------
        department_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DepartmentItem
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.control_v1teams_me_departments_department_id_restore_restore_department(
            department_id="department_id",
        )
        """
        _response = self._raw_client.control_v1teams_me_departments_department_id_restore_restore_department(
            department_id, request_options=request_options
        )
        return _response.data

    def control_v1teams_me_api_keys_key_id_revoke_api_key(
        self, key_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        key_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.control_v1teams_me_api_keys_key_id_revoke_api_key(
            key_id="key_id",
        )
        """
        _response = self._raw_client.control_v1teams_me_api_keys_key_id_revoke_api_key(
            key_id, request_options=request_options
        )
        return _response.data

    def control_v1teams_me_api_keys_key_id_update_api_key(
        self,
        key_id: str,
        *,
        name: typing.Optional[str] = OMIT,
        tag: typing.Optional[str] = OMIT,
        monthly_limit_micros: typing.Optional[int] = OMIT,
        daily_limit_micros: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OrgApiKeyItem:
        """
        Parameters
        ----------
        key_id : str

        name : typing.Optional[str]

        tag : typing.Optional[str]

        monthly_limit_micros : typing.Optional[int]

        daily_limit_micros : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OrgApiKeyItem
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.control_v1teams_me_api_keys_key_id_update_api_key(
            key_id="key_id",
        )
        """
        _response = self._raw_client.control_v1teams_me_api_keys_key_id_update_api_key(
            key_id,
            name=name,
            tag=tag,
            monthly_limit_micros=monthly_limit_micros,
            daily_limit_micros=daily_limit_micros,
            request_options=request_options,
        )
        return _response.data

    def control_v1teams_me_invites_invite_id_revoke_invite(
        self, invite_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        invite_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.control_v1teams_me_invites_invite_id_revoke_invite(
            invite_id="invite_id",
        )
        """
        _response = self._raw_client.control_v1teams_me_invites_invite_id_revoke_invite(
            invite_id, request_options=request_options
        )
        return _response.data

    def control_v1teams_me_members_user_id_spend_policy_update_member_spend_policy(
        self,
        user_id: str,
        *,
        monthly_limit_micros: typing.Optional[int] = OMIT,
        daily_limit_micros: typing.Optional[int] = OMIT,
        model_caps: typing.Optional[typing.Sequence[MemberModelCapRequest]] = OMIT,
        model_allowlist: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MemberItem:
        """
        Parameters
        ----------
        user_id : str

        monthly_limit_micros : typing.Optional[int]

        daily_limit_micros : typing.Optional[int]

        model_caps : typing.Optional[typing.Sequence[MemberModelCapRequest]]

        model_allowlist : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MemberItem
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.control_v1teams_me_members_user_id_spend_policy_update_member_spend_policy(
            user_id="user_id",
        )
        """
        _response = self._raw_client.control_v1teams_me_members_user_id_spend_policy_update_member_spend_policy(
            user_id,
            monthly_limit_micros=monthly_limit_micros,
            daily_limit_micros=daily_limit_micros,
            model_caps=model_caps,
            model_allowlist=model_allowlist,
            request_options=request_options,
        )
        return _response.data

    def control_v1teams_invites_accept_accept_invite(
        self, *, token: str, request_options: typing.Optional[RequestOptions] = None
    ) -> InviteAcceptResponse:
        """
        Parameters
        ----------
        token : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InviteAcceptResponse
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.control_v1teams_invites_accept_accept_invite(
            token="token",
        )
        """
        _response = self._raw_client.control_v1teams_invites_accept_accept_invite(
            token=token, request_options=request_options
        )
        return _response.data

    def control_v1teams_invites_token_get_invite_preview(
        self, token: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> InvitePreviewResponse:
        """
        Parameters
        ----------
        token : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InvitePreviewResponse
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.control_v1teams_invites_token_get_invite_preview(
            token="token",
        )
        """
        _response = self._raw_client.control_v1teams_invites_token_get_invite_preview(
            token, request_options=request_options
        )
        return _response.data

    def control_v1activity_export_csv_export_activity_csv(
        self,
        *,
        limit: typing.Optional[int] = None,
        type: typing.Optional[str] = None,
        status: typing.Optional[str] = None,
        model: typing.Optional[str] = None,
        api_key_id: typing.Optional[str] = None,
        user_id: typing.Optional[str] = None,
        tag: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        limit : typing.Optional[int]
            Rows to export

        type : typing.Optional[str]

        status : typing.Optional[str]

        model : typing.Optional[str]

        api_key_id : typing.Optional[str]

        user_id : typing.Optional[str]

        tag : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.control_v1activity_export_csv_export_activity_csv()
        """
        _response = self._raw_client.control_v1activity_export_csv_export_activity_csv(
            limit=limit,
            type=type,
            status=status,
            model=model,
            api_key_id=api_key_id,
            user_id=user_id,
            tag=tag,
            request_options=request_options,
        )
        return _response.data

    def control_v1activity_request_id_get_activity_detail(
        self, request_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ActivityItemDetail:
        """
        Parameters
        ----------
        request_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActivityItemDetail
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.control_v1activity_request_id_get_activity_detail(
            request_id="request_id",
        )
        """
        _response = self._raw_client.control_v1activity_request_id_get_activity_detail(
            request_id, request_options=request_options
        )
        return _response.data

    def control_v1activity_list_activity(
        self,
        *,
        page_size: typing.Optional[int] = None,
        cursor: typing.Optional[str] = None,
        type: typing.Optional[str] = None,
        status: typing.Optional[str] = None,
        model: typing.Optional[str] = None,
        created_after: typing.Optional[str] = None,
        created_before: typing.Optional[str] = None,
        api_key_id: typing.Optional[str] = None,
        user_id: typing.Optional[str] = None,
        tag: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ActivityListResponse:
        """
        Parameters
        ----------
        page_size : typing.Optional[int]

        cursor : typing.Optional[str]
            UUIDv7 id of the last row of the previous page (keyset)

        type : typing.Optional[str]

        status : typing.Optional[str]

        model : typing.Optional[str]

        created_after : typing.Optional[str]

        created_before : typing.Optional[str]

        api_key_id : typing.Optional[str]
            Filter activity to one API key

        user_id : typing.Optional[str]
            Team admins: filter activity to one member

        tag : typing.Optional[str]
            Filter activity to keys carrying this tag

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActivityListResponse
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.control_v1activity_list_activity()
        """
        _response = self._raw_client.control_v1activity_list_activity(
            page_size=page_size,
            cursor=cursor,
            type=type,
            status=status,
            model=model,
            created_after=created_after,
            created_before=created_before,
            api_key_id=api_key_id,
            user_id=user_id,
            tag=tag,
            request_options=request_options,
        )
        return _response.data

    def control_v1activity_models_list_models(
        self, *, user_id: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[str]:
        """
        Parameters
        ----------
        user_id : typing.Optional[str]
            Team admins: filter models to one member

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.control_v1activity_models_list_models()
        """
        _response = self._raw_client.control_v1activity_models_list_models(
            user_id=user_id, request_options=request_options
        )
        return _response.data

    def control_v1models_custom_create_custom_model(
        self,
        *,
        model_id: str,
        architecture: CustomModelCreateRequestArchitecture,
        display_name: typing.Optional[str] = OMIT,
        modality: typing.Optional[CustomModelCreateRequestModality] = OMIT,
        architecture_detail: typing.Optional[str] = OMIT,
        artifact_type: typing.Optional[CustomModelCreateRequestArtifactType] = OMIT,
        base_model_id: typing.Optional[str] = OMIT,
        hf_repo: typing.Optional[str] = OMIT,
        hf_revision: typing.Optional[str] = OMIT,
        private_repo: typing.Optional[bool] = OMIT,
        hf_token: typing.Optional[str] = OMIT,
        notes: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CatalogModelResponse:
        """
        Parameters
        ----------
        model_id : str

        architecture : CustomModelCreateRequestArchitecture

        display_name : typing.Optional[str]

        modality : typing.Optional[CustomModelCreateRequestModality]

        architecture_detail : typing.Optional[str]

        artifact_type : typing.Optional[CustomModelCreateRequestArtifactType]

        base_model_id : typing.Optional[str]

        hf_repo : typing.Optional[str]

        hf_revision : typing.Optional[str]

        private_repo : typing.Optional[bool]

        hf_token : typing.Optional[str]

        notes : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CatalogModelResponse
            Document created, URL follows

        Examples
        --------
        from fern import CustomModelCreateRequestArchitecture, FernApi

        client = FernApi()
        client.control_v1models_custom_create_custom_model(
            model_id="model_id",
            architecture=CustomModelCreateRequestArchitecture.QWEN,
        )
        """
        _response = self._raw_client.control_v1models_custom_create_custom_model(
            model_id=model_id,
            architecture=architecture,
            display_name=display_name,
            modality=modality,
            architecture_detail=architecture_detail,
            artifact_type=artifact_type,
            base_model_id=base_model_id,
            hf_repo=hf_repo,
            hf_revision=hf_revision,
            private_repo=private_repo,
            hf_token=hf_token,
            notes=notes,
            request_options=request_options,
        )
        return _response.data

    def control_v1models_custom_delete_custom_model(
        self, *, model_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        model_id : str
            Custom model id (e.g. org/name)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.control_v1models_custom_delete_custom_model(
            model_id="model_id",
        )
        """
        _response = self._raw_client.control_v1models_custom_delete_custom_model(
            model_id=model_id, request_options=request_options
        )
        return _response.data

    def control_v1models_catalog_get_catalog(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CatalogListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CatalogListResponse
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.control_v1models_catalog_get_catalog()
        """
        _response = self._raw_client.control_v1models_catalog_get_catalog(request_options=request_options)
        return _response.data

    def control_v1models_request_deployment_request_model_deployment(
        self,
        *,
        model_id: str,
        display_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ModelDeploymentRequestResponse:
        """
        Parameters
        ----------
        model_id : str

        display_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ModelDeploymentRequestResponse
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.control_v1models_request_deployment_request_model_deployment(
            model_id="model_id",
        )
        """
        _response = self._raw_client.control_v1models_request_deployment_request_model_deployment(
            model_id=model_id, display_name=display_name, request_options=request_options
        )
        return _response.data

    def control_v1models_search_search_models(
        self,
        *,
        q: typing.Optional[str] = None,
        modality: typing.Optional[str] = None,
        status: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ModelSearchResponse:
        """
        Parameters
        ----------
        q : typing.Optional[str]
            Filter by model id, display name, or provider

        modality : typing.Optional[str]

        status : typing.Optional[str]
            One of: "available", "coming_soon", "deprecated", "all"

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ModelSearchResponse
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.control_v1models_search_search_models()
        """
        _response = self._raw_client.control_v1models_search_search_models(
            q=q, modality=modality, status=status, request_options=request_options
        )
        return _response.data

    def control_v1deployments_list_deployments(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeploymentListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeploymentListResponse
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.control_v1deployments_list_deployments()
        """
        _response = self._raw_client.control_v1deployments_list_deployments(request_options=request_options)
        return _response.data

    def control_v1deployments_create_deployment(
        self,
        *,
        name: str,
        model_source: DeploymentCreateRequestModelSource,
        model_id: str,
        region: typing.Optional[DeploymentCreateRequestRegion] = OMIT,
        performance: typing.Optional[DeploymentCreateRequestPerformance] = OMIT,
        min_replicas: typing.Optional[int] = OMIT,
        max_replicas: typing.Optional[int] = OMIT,
        notes: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DeploymentResponse:
        """
        Parameters
        ----------
        name : str

        model_source : DeploymentCreateRequestModelSource

        model_id : str

        region : typing.Optional[DeploymentCreateRequestRegion]

        performance : typing.Optional[DeploymentCreateRequestPerformance]

        min_replicas : typing.Optional[int]

        max_replicas : typing.Optional[int]

        notes : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeploymentResponse
            Document created, URL follows

        Examples
        --------
        from fern import DeploymentCreateRequestModelSource, FernApi

        client = FernApi()
        client.control_v1deployments_create_deployment(
            name="name",
            model_source=DeploymentCreateRequestModelSource.PLATFORM,
            model_id="model_id",
        )
        """
        _response = self._raw_client.control_v1deployments_create_deployment(
            name=name,
            model_source=model_source,
            model_id=model_id,
            region=region,
            performance=performance,
            min_replicas=min_replicas,
            max_replicas=max_replicas,
            notes=notes,
            request_options=request_options,
        )
        return _response.data

    def control_v1deployments_deployment_id_delete_deployment(
        self, deployment_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        deployment_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.control_v1deployments_deployment_id_delete_deployment(
            deployment_id="deployment_id",
        )
        """
        _response = self._raw_client.control_v1deployments_deployment_id_delete_deployment(
            deployment_id, request_options=request_options
        )
        return _response.data

    def v1responses_response_id_get_response(
        self, response_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResponseItem:
        """
        Parameters
        ----------
        response_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseItem
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.v1responses_response_id_get_response(
            response_id="response_id",
        )
        """
        _response = self._raw_client.v1responses_response_id_get_response(response_id, request_options=request_options)
        return _response.data

    def v1responses_response_id_cancel_response(
        self, response_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResponseItem:
        """
        Parameters
        ----------
        response_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseItem
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.v1responses_response_id_cancel_response(
            response_id="response_id",
        )
        """
        _response = self._raw_client.v1responses_response_id_cancel_response(
            response_id, request_options=request_options
        )
        return _response.data

    def v1responses_list_responses(
        self,
        *,
        limit: typing.Optional[int] = None,
        stream_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResponseList:
        """
        Parameters
        ----------
        limit : typing.Optional[int]

        stream_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseList
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.v1responses_list_responses()
        """
        _response = self._raw_client.v1responses_list_responses(
            limit=limit, stream_id=stream_id, request_options=request_options
        )
        return _response.data

    def v1responses_create_response(
        self,
        *,
        model: str,
        input: ResponseCreateRequestInput,
        instructions: typing.Optional[str] = OMIT,
        tools: typing.Optional[typing.Sequence[typing.Dict[str, typing.Any]]] = OMIT,
        tool_choice: typing.Optional[ResponseCreateRequestToolChoice] = OMIT,
        max_output_tokens: typing.Optional[int] = OMIT,
        temperature: typing.Optional[float] = OMIT,
        top_p: typing.Optional[float] = OMIT,
        include_reasoning: typing.Optional[bool] = OMIT,
        enable_thinking: typing.Optional[bool] = OMIT,
        reasoning: typing.Optional[ReasoningConfig] = OMIT,
        include: typing.Optional[typing.Sequence[str]] = OMIT,
        background: typing.Optional[bool] = OMIT,
        stream: typing.Optional[bool] = OMIT,
        text: typing.Optional[ResponseTextConfig] = OMIT,
        prompt_cache_key: typing.Optional[str] = OMIT,
        service_tier: typing.Optional[str] = OMIT,
        max_queue_wait_s: typing.Optional[int] = OMIT,
        metadata: typing.Optional[ResponseMetadata] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> V1ResponsesCreateResponseResponse:
        """
        Parameters
        ----------
        model : str
            Model identifier, e.g. "zai-org/GLM-5"

        input : ResponseCreateRequestInput
            Input for the completion. Either a plain string (shorthand for a single user message) or an array of OpenAI Responses input items.

        instructions : typing.Optional[str]
            Developer instructions (system prompt).

        tools : typing.Optional[typing.Sequence[typing.Dict[str, typing.Any]]]

        tool_choice : typing.Optional[ResponseCreateRequestToolChoice]

        max_output_tokens : typing.Optional[int]

        temperature : typing.Optional[float]

        top_p : typing.Optional[float]

        include_reasoning : typing.Optional[bool]

        enable_thinking : typing.Optional[bool]

        reasoning : typing.Optional[ReasoningConfig]

        include : typing.Optional[typing.Sequence[str]]
            Ignored. Every value OpenAI defines here (web search, code interpreter, computer use, file search, logprobs, encrypted reasoning) depends on a feature this API does not implement, so the requested extra data is never present in the response regardless. Silently ignored rather than rejected: upstream routers such as requesty.ai count a 400 as a failed request against our reliability, while an ignored `include` degrades gracefully — the caller simply gets none of the extra data they would not have received anyway.

        background : typing.Optional[bool]

        stream : typing.Optional[bool]

        text : typing.Optional[ResponseTextConfig]

        prompt_cache_key : typing.Optional[str]
            Stable identifier for a sequence of requests that share a long prefix (a chat session, an agent loop). Requests with the same key are routed to the same worker while it stays warm, so the shared prefix is served from its prompt cache. Without it, placement is inferred from the input text.

        service_tier : typing.Optional[str]
            Processing tier for the request. `"flex"` selects flex processing (beta) on flex-enabled accounts: discounted tokens in exchange for lower scheduling priority and best-effort completion — the request may queue significantly longer than default-tier requests, so raise your client timeout accordingly, or use `background: true` and poll. All other accepted values (`auto`, `default`, `scale`, `priority`) are served at the default tier. Responses echo the tier actually served in `service_tier`.

        max_queue_wait_s : typing.Optional[int]
            Maximum projected wait behind already-queued work, in seconds (pending time already spent counts against it). Your own prompt's prefill time is not counted — the bound is on congestion, not prompt size. Admission control, best effort — an admitted request is served to completion. Incompatible with `background: true` (background rows queue by design); flex-tier requests count their deliberate dispatch hold against the bound.

        metadata : typing.Optional[ResponseMetadata]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        V1ResponsesCreateResponseResponse
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.v1responses_create_response(
            model="model",
            input="input",
        )
        """
        _response = self._raw_client.v1responses_create_response(
            model=model,
            input=input,
            instructions=instructions,
            tools=tools,
            tool_choice=tool_choice,
            max_output_tokens=max_output_tokens,
            temperature=temperature,
            top_p=top_p,
            include_reasoning=include_reasoning,
            enable_thinking=enable_thinking,
            reasoning=reasoning,
            include=include,
            background=background,
            stream=stream,
            text=text,
            prompt_cache_key=prompt_cache_key,
            service_tier=service_tier,
            max_queue_wait_s=max_queue_wait_s,
            metadata=metadata,
            request_options=request_options,
        )
        return _response.data

    def v1responses_events_list_response_events(
        self,
        *,
        stream_id: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        starting_after: typing.Optional[str] = None,
        ending_before: typing.Optional[str] = None,
        wait_ms: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StreamEventListResponse:
        """
        Parameters
        ----------
        stream_id : typing.Optional[str]

        limit : typing.Optional[int]

        starting_after : typing.Optional[str]

        ending_before : typing.Optional[str]

        wait_ms : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StreamEventListResponse
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.v1responses_events_list_response_events()
        """
        _response = self._raw_client.v1responses_events_list_response_events(
            stream_id=stream_id,
            limit=limit,
            starting_after=starting_after,
            ending_before=ending_before,
            wait_ms=wait_ms,
            request_options=request_options,
        )
        return _response.data

    def v1chat_completions_create_chat_completion(
        self,
        *,
        model: str,
        messages: typing.Sequence[ChatMessage],
        temperature: typing.Optional[float] = OMIT,
        top_p: typing.Optional[float] = OMIT,
        presence_penalty: typing.Optional[float] = OMIT,
        frequency_penalty: typing.Optional[float] = OMIT,
        max_tokens: typing.Optional[int] = OMIT,
        max_completion_tokens: typing.Optional[int] = OMIT,
        top_k: typing.Optional[int] = OMIT,
        min_p: typing.Optional[float] = OMIT,
        repetition_penalty: typing.Optional[float] = OMIT,
        stop: typing.Optional[ChatCompletionCreateRequestStop] = OMIT,
        seed: typing.Optional[int] = OMIT,
        stream: typing.Optional[bool] = OMIT,
        stream_options: typing.Optional[StreamOptions] = OMIT,
        tools: typing.Optional[typing.Sequence[typing.Dict[str, typing.Any]]] = OMIT,
        tool_choice: typing.Optional[ChatCompletionCreateRequestToolChoice] = OMIT,
        response_format: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        reasoning_effort: typing.Optional[ChatCompletionCreateRequestReasoningEffort] = OMIT,
        enable_thinking: typing.Optional[bool] = OMIT,
        prompt_cache_key: typing.Optional[str] = OMIT,
        service_tier: typing.Optional[str] = OMIT,
        max_queue_wait_s: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> V1ChatCompletionsCreateChatCompletionResponse:
        """
        Parameters
        ----------
        model : str

        messages : typing.Sequence[ChatMessage]

        temperature : typing.Optional[float]

        top_p : typing.Optional[float]

        presence_penalty : typing.Optional[float]

        frequency_penalty : typing.Optional[float]

        max_tokens : typing.Optional[int]

        max_completion_tokens : typing.Optional[int]

        top_k : typing.Optional[int]

        min_p : typing.Optional[float]

        repetition_penalty : typing.Optional[float]

        stop : typing.Optional[ChatCompletionCreateRequestStop]

        seed : typing.Optional[int]

        stream : typing.Optional[bool]

        stream_options : typing.Optional[StreamOptions]

        tools : typing.Optional[typing.Sequence[typing.Dict[str, typing.Any]]]

        tool_choice : typing.Optional[ChatCompletionCreateRequestToolChoice]

        response_format : typing.Optional[typing.Dict[str, typing.Any]]

        reasoning_effort : typing.Optional[ChatCompletionCreateRequestReasoningEffort]

        enable_thinking : typing.Optional[bool]

        prompt_cache_key : typing.Optional[str]
            Stable identifier for a sequence of requests that share a long prefix (a chat session, an agent loop). Requests with the same key are routed to the same worker while it stays warm, so the shared prefix is served from its prompt cache. Without it, placement is inferred from the message text.

        service_tier : typing.Optional[str]
            Processing tier for the request. `"flex"` selects flex processing (beta) on flex-enabled accounts: discounted tokens in exchange for lower scheduling priority and best-effort completion — the request may queue significantly longer than default-tier requests, so raise your client timeout accordingly. A flex request that cannot complete in time fails with 408 (OpenAI SDKs retry it automatically). All other accepted values (`auto`, `default`, `scale`, `priority`) are served at the default tier. Responses echo the tier actually served in `service_tier`.

        max_queue_wait_s : typing.Optional[int]
            Maximum projected wait behind already-queued work, in seconds (pending time already spent counts against it). Your own prompt's prefill time is not counted — the bound is on congestion, not prompt size. Admission control, best effort — an admitted request is served to completion. Flex-tier requests count their deliberate dispatch hold against the bound.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        V1ChatCompletionsCreateChatCompletionResponse
            Request fulfilled, document follows

        Examples
        --------
        from fern import ChatMessage, FernApi

        client = FernApi()
        client.v1chat_completions_create_chat_completion(
            model="model",
            messages=[
                ChatMessage(
                    role="role",
                )
            ],
        )
        """
        _response = self._raw_client.v1chat_completions_create_chat_completion(
            model=model,
            messages=messages,
            temperature=temperature,
            top_p=top_p,
            presence_penalty=presence_penalty,
            frequency_penalty=frequency_penalty,
            max_tokens=max_tokens,
            max_completion_tokens=max_completion_tokens,
            top_k=top_k,
            min_p=min_p,
            repetition_penalty=repetition_penalty,
            stop=stop,
            seed=seed,
            stream=stream,
            stream_options=stream_options,
            tools=tools,
            tool_choice=tool_choice,
            response_format=response_format,
            reasoning_effort=reasoning_effort,
            enable_thinking=enable_thinking,
            prompt_cache_key=prompt_cache_key,
            service_tier=service_tier,
            max_queue_wait_s=max_queue_wait_s,
            request_options=request_options,
        )
        return _response.data

    def v1embeddings_create_embedding(
        self,
        *,
        model: str,
        input: CreateEmbeddingRequestInput,
        encoding_format: typing.Optional[CreateEmbeddingRequestEncodingFormat] = OMIT,
        dimensions: typing.Optional[int] = OMIT,
        user: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        model : str

        input : CreateEmbeddingRequestInput

        encoding_format : typing.Optional[CreateEmbeddingRequestEncodingFormat]

        dimensions : typing.Optional[int]

        user : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.v1embeddings_create_embedding(
            model="model",
            input="input",
        )
        """
        _response = self._raw_client.v1embeddings_create_embedding(
            model=model,
            input=input,
            encoding_format=encoding_format,
            dimensions=dimensions,
            user=user,
            request_options=request_options,
        )
        return _response.data

    def v1messages_create_message(
        self,
        *,
        model: str,
        max_tokens: int,
        messages: typing.Sequence[AnthropicMessage],
        beta: typing.Optional[bool] = None,
        system: typing.Optional[AnthropicMessagesCreateRequestSystem] = OMIT,
        stop_sequences: typing.Optional[typing.Sequence[str]] = OMIT,
        stream: typing.Optional[bool] = OMIT,
        temperature: typing.Optional[float] = OMIT,
        top_p: typing.Optional[float] = OMIT,
        top_k: typing.Optional[int] = OMIT,
        tools: typing.Optional[typing.Sequence[typing.Dict[str, typing.Any]]] = OMIT,
        tool_choice: typing.Optional[AnthropicMessagesCreateRequestToolChoice] = OMIT,
        thinking: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        enable_thinking: typing.Optional[bool] = OMIT,
        max_queue_wait_s: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> V1MessagesCreateMessageResponse:
        """
        Parameters
        ----------
        model : str

        max_tokens : int

        messages : typing.Sequence[AnthropicMessage]

        beta : typing.Optional[bool]

        system : typing.Optional[AnthropicMessagesCreateRequestSystem]

        stop_sequences : typing.Optional[typing.Sequence[str]]

        stream : typing.Optional[bool]

        temperature : typing.Optional[float]

        top_p : typing.Optional[float]

        top_k : typing.Optional[int]

        tools : typing.Optional[typing.Sequence[typing.Dict[str, typing.Any]]]

        tool_choice : typing.Optional[AnthropicMessagesCreateRequestToolChoice]

        thinking : typing.Optional[typing.Dict[str, typing.Any]]

        enable_thinking : typing.Optional[bool]

        max_queue_wait_s : typing.Optional[int]
            Maximum projected wait behind already-queued work, in seconds (pending time already spent counts against it). Your own prompt's prefill time is not counted — the bound is on congestion, not prompt size. Admission control, best effort — an admitted request is served to completion.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        V1MessagesCreateMessageResponse
            Request fulfilled, document follows

        Examples
        --------
        from fern import AnthropicMessage, AnthropicMessageRole, FernApi

        client = FernApi()
        client.v1messages_create_message(
            model="model",
            max_tokens=1,
            messages=[
                AnthropicMessage(
                    role=AnthropicMessageRole.USER,
                    content="content",
                )
            ],
        )
        """
        _response = self._raw_client.v1messages_create_message(
            model=model,
            max_tokens=max_tokens,
            messages=messages,
            beta=beta,
            system=system,
            stop_sequences=stop_sequences,
            stream=stream,
            temperature=temperature,
            top_p=top_p,
            top_k=top_k,
            tools=tools,
            tool_choice=tool_choice,
            thinking=thinking,
            enable_thinking=enable_thinking,
            max_queue_wait_s=max_queue_wait_s,
            request_options=request_options,
        )
        return _response.data

    def v1models_list_models(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> V1ModelsListModelsResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        V1ModelsListModelsResponse
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.v1models_list_models()
        """
        _response = self._raw_client.v1models_list_models(request_options=request_options)
        return _response.data

    def v1streams_list_streams(self, *, request_options: typing.Optional[RequestOptions] = None) -> StreamListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StreamListResponse
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.v1streams_list_streams()
        """
        _response = self._raw_client.v1streams_list_streams(request_options=request_options)
        return _response.data

    def v1streams_create_stream(
        self,
        *,
        name: str,
        window: typing.Optional[StreamCreateRequestWindow] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StreamDetailResponse:
        """
        Parameters
        ----------
        name : str

        window : typing.Optional[StreamCreateRequestWindow]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StreamDetailResponse
            Document created, URL follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.v1streams_create_stream(
            name="name",
        )
        """
        _response = self._raw_client.v1streams_create_stream(name=name, window=window, request_options=request_options)
        return _response.data

    def v1streams_stream_id_get_stream(
        self, stream_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> StreamDetailResponse:
        """
        Parameters
        ----------
        stream_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StreamDetailResponse
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.v1streams_stream_id_get_stream(
            stream_id="stream_id",
        )
        """
        _response = self._raw_client.v1streams_stream_id_get_stream(stream_id, request_options=request_options)
        return _response.data

    def v1streams_stream_id_patch_stream(
        self,
        stream_id: str,
        *,
        name: typing.Optional[str] = OMIT,
        status: typing.Optional[StreamPatchRequestStatus] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StreamDetailResponse:
        """
        Parameters
        ----------
        stream_id : str

        name : typing.Optional[str]

        status : typing.Optional[StreamPatchRequestStatus]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StreamDetailResponse
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.v1streams_stream_id_patch_stream(
            stream_id="stream_id",
        )
        """
        _response = self._raw_client.v1streams_stream_id_patch_stream(
            stream_id, name=name, status=status, request_options=request_options
        )
        return _response.data

    def control_v1usage_by_department_get_by_department(
        self,
        *,
        days: typing.Optional[int] = None,
        month: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UsageByDepartmentResponse:
        """
        Parameters
        ----------
        days : typing.Optional[int]
            Rolling window

        month : typing.Optional[str]
            Calendar month YYYY-MM; overrides `days`

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UsageByDepartmentResponse
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.control_v1usage_by_department_get_by_department()
        """
        _response = self._raw_client.control_v1usage_by_department_get_by_department(
            days=days, month=month, request_options=request_options
        )
        return _response.data

    def control_v1usage_by_department_csv_get_by_department_csv(
        self,
        *,
        days: typing.Optional[int] = None,
        month: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        days : typing.Optional[int]
            Rolling window

        month : typing.Optional[str]
            Calendar month YYYY-MM; overrides `days`

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.control_v1usage_by_department_csv_get_by_department_csv()
        """
        _response = self._raw_client.control_v1usage_by_department_csv_get_by_department_csv(
            days=days, month=month, request_options=request_options
        )
        return _response.data

    def control_v1usage_by_key_get_by_key(
        self,
        *,
        days: typing.Optional[int] = None,
        month: typing.Optional[str] = None,
        tag: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UsageByKeyResponse:
        """
        Parameters
        ----------
        days : typing.Optional[int]
            Rolling window

        month : typing.Optional[str]
            Calendar month YYYY-MM; overrides `days`

        tag : typing.Optional[str]
            Filter to one key tag

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UsageByKeyResponse
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.control_v1usage_by_key_get_by_key()
        """
        _response = self._raw_client.control_v1usage_by_key_get_by_key(
            days=days, month=month, tag=tag, request_options=request_options
        )
        return _response.data

    def control_v1usage_by_key_csv_get_by_key_csv(
        self,
        *,
        days: typing.Optional[int] = None,
        month: typing.Optional[str] = None,
        tag: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        days : typing.Optional[int]
            Rolling window

        month : typing.Optional[str]
            Calendar month YYYY-MM; overrides `days`

        tag : typing.Optional[str]
            Filter to one key tag

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.control_v1usage_by_key_csv_get_by_key_csv()
        """
        _response = self._raw_client.control_v1usage_by_key_csv_get_by_key_csv(
            days=days, month=month, tag=tag, request_options=request_options
        )
        return _response.data

    def control_v1usage_by_member_get_by_member(
        self,
        *,
        days: typing.Optional[int] = None,
        month: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UsageByMemberResponse:
        """
        Parameters
        ----------
        days : typing.Optional[int]
            Rolling window

        month : typing.Optional[str]
            Calendar month YYYY-MM; overrides `days`

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UsageByMemberResponse
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.control_v1usage_by_member_get_by_member()
        """
        _response = self._raw_client.control_v1usage_by_member_get_by_member(
            days=days, month=month, request_options=request_options
        )
        return _response.data

    def control_v1usage_by_member_csv_get_by_member_csv(
        self,
        *,
        days: typing.Optional[int] = None,
        month: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        days : typing.Optional[int]
            Rolling window

        month : typing.Optional[str]
            Calendar month YYYY-MM; overrides `days`

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.control_v1usage_by_member_csv_get_by_member_csv()
        """
        _response = self._raw_client.control_v1usage_by_member_csv_get_by_member_csv(
            days=days, month=month, request_options=request_options
        )
        return _response.data

    def control_v1usage_by_model_csv_get_by_model_csv(
        self,
        *,
        days: typing.Optional[int] = None,
        user_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        days : typing.Optional[int]
            Number of days to look back

        user_id : typing.Optional[str]
            Team admins: filter usage to one member

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.control_v1usage_by_model_csv_get_by_model_csv()
        """
        _response = self._raw_client.control_v1usage_by_model_csv_get_by_model_csv(
            days=days, user_id=user_id, request_options=request_options
        )
        return _response.data

    def control_v1usage_daily_get_daily(
        self,
        *,
        days: typing.Optional[int] = None,
        user_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UsageDailyResponse:
        """
        Parameters
        ----------
        days : typing.Optional[int]
            Number of days to look back

        user_id : typing.Optional[str]
            Team admins: filter usage to one member

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UsageDailyResponse
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.control_v1usage_daily_get_daily()
        """
        _response = self._raw_client.control_v1usage_daily_get_daily(
            days=days, user_id=user_id, request_options=request_options
        )
        return _response.data

    def control_v1usage_summary_get_summary(
        self,
        *,
        days: typing.Optional[int] = None,
        user_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UsageSummaryResponse:
        """
        Parameters
        ----------
        days : typing.Optional[int]
            Number of days to look back

        user_id : typing.Optional[str]
            Team admins: filter usage to one member

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UsageSummaryResponse
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.control_v1usage_summary_get_summary()
        """
        _response = self._raw_client.control_v1usage_summary_get_summary(
            days=days, user_id=user_id, request_options=request_options
        )
        return _response.data

    def public_v1webhooks_stripe_stripe_webhook(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, str]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, str]
            Document created, URL follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.public_v1webhooks_stripe_stripe_webhook()
        """
        _response = self._raw_client.public_v1webhooks_stripe_stripe_webhook(request_options=request_options)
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
    base_url : typing.Optional[str]
        The base url to use for requests from the client.

    environment : FernApiEnvironment
        The environment to use for requests from the client. from .environment import FernApiEnvironment



        Defaults to FernApiEnvironment.DEFAULT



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

    httpx_client : typing.Optional[httpx.AsyncClient]
        The httpx client to use for making requests, a preconfigured client is used by default, however this is useful should you want to pass in any custom httpx configuration.

    logging : typing.Optional[typing.Union[LogConfig, Logger]]
        Configure logging for the SDK. Accepts a LogConfig dict with 'level' (debug/info/warn/error), 'logger' (custom logger implementation), and 'silent' (boolean, defaults to True) fields. You can also pass a pre-configured Logger instance.

    Examples
    --------
    from fern import AsyncFernApi

    client = AsyncFernApi()
    """

    def __init__(
        self,
        *,
        base_url: typing.Optional[str] = None,
        environment: FernApiEnvironment = FernApiEnvironment.DEFAULT,
        headers: typing.Optional[typing.Dict[str, str]] = None,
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
            base_url=_get_base_url(base_url=base_url, environment=environment),
            headers=headers,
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

    async def v1health_health(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, str]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, str]
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.v1health_health()


        asyncio.run(main())
        """
        _response = await self._raw_client.v1health_health(request_options=request_options)
        return _response.data

    async def v1health_health_head(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, str]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.v1health_health_head()


        asyncio.run(main())
        """
        _response = await self._raw_client.v1health_health_head(request_options=request_options)
        return _response.headers

    async def v1health_ready_ready(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, str]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, str]
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.v1health_ready_ready()


        asyncio.run(main())
        """
        _response = await self._raw_client.v1health_ready_ready(request_options=request_options)
        return _response.data

    async def v1health_ready_ready_head(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, str]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.v1health_ready_ready_head()


        asyncio.run(main())
        """
        _response = await self._raw_client.v1health_ready_ready_head(request_options=request_options)
        return _response.headers

    async def control_v1auth_api_keys_list_api_keys(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiKeyListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiKeyListResponse
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.control_v1auth_api_keys_list_api_keys()


        asyncio.run(main())
        """
        _response = await self._raw_client.control_v1auth_api_keys_list_api_keys(request_options=request_options)
        return _response.data

    async def control_v1auth_api_keys_create_api_key(
        self,
        *,
        name: str,
        tag: typing.Optional[str] = OMIT,
        monthly_limit_micros: typing.Optional[int] = OMIT,
        daily_limit_micros: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiKeyCreateResponse:
        """
        Parameters
        ----------
        name : str

        tag : typing.Optional[str]

        monthly_limit_micros : typing.Optional[int]

        daily_limit_micros : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiKeyCreateResponse
            Document created, URL follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.control_v1auth_api_keys_create_api_key(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.control_v1auth_api_keys_create_api_key(
            name=name,
            tag=tag,
            monthly_limit_micros=monthly_limit_micros,
            daily_limit_micros=daily_limit_micros,
            request_options=request_options,
        )
        return _response.data

    async def control_v1auth_forgot_password_forgot_password(
        self,
        *,
        email: str,
        captcha_token: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ForgotPasswordResponse:
        """
        Parameters
        ----------
        email : str

        captcha_token : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ForgotPasswordResponse
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.control_v1auth_forgot_password_forgot_password(
                email="email",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.control_v1auth_forgot_password_forgot_password(
            email=email, captcha_token=captcha_token, request_options=request_options
        )
        return _response.data

    async def control_v1auth_link_oauth_link_oauth(
        self,
        *,
        provider: OAuthCompleteRequestProvider,
        id_token: typing.Optional[str] = OMIT,
        access_token: typing.Optional[str] = OMIT,
        invite_token: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LinkOAuthResponse:
        """
        Parameters
        ----------
        provider : OAuthCompleteRequestProvider

        id_token : typing.Optional[str]

        access_token : typing.Optional[str]

        invite_token : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LinkOAuthResponse
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, OAuthCompleteRequestProvider

        client = AsyncFernApi()


        async def main() -> None:
            await client.control_v1auth_link_oauth_link_oauth(
                provider=OAuthCompleteRequestProvider.GOOGLE,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.control_v1auth_link_oauth_link_oauth(
            provider=provider,
            id_token=id_token,
            access_token=access_token,
            invite_token=invite_token,
            request_options=request_options,
        )
        return _response.data

    async def control_v1auth_linked_accounts_linked_accounts(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LinkedAccountsResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LinkedAccountsResponse
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.control_v1auth_linked_accounts_linked_accounts()


        asyncio.run(main())
        """
        _response = await self._raw_client.control_v1auth_linked_accounts_linked_accounts(
            request_options=request_options
        )
        return _response.data

    async def control_v1auth_login_login(
        self,
        *,
        username: str,
        password: str,
        captcha_token: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LoginResponse:
        """
        Parameters
        ----------
        username : str

        password : str

        captcha_token : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LoginResponse
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.control_v1auth_login_login(
                username="username",
                password="password",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.control_v1auth_login_login(
            username=username, password=password, captcha_token=captcha_token, request_options=request_options
        )
        return _response.data

    async def control_v1auth_me_me(self, *, request_options: typing.Optional[RequestOptions] = None) -> UserResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserResponse
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.control_v1auth_me_me()


        asyncio.run(main())
        """
        _response = await self._raw_client.control_v1auth_me_me(request_options=request_options)
        return _response.data

    async def control_v1auth_oauth_complete_oauth_complete(
        self,
        *,
        provider: OAuthCompleteRequestProvider,
        id_token: typing.Optional[str] = OMIT,
        access_token: typing.Optional[str] = OMIT,
        invite_token: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LoginResponse:
        """
        Parameters
        ----------
        provider : OAuthCompleteRequestProvider

        id_token : typing.Optional[str]

        access_token : typing.Optional[str]

        invite_token : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LoginResponse
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, OAuthCompleteRequestProvider

        client = AsyncFernApi()


        async def main() -> None:
            await client.control_v1auth_oauth_complete_oauth_complete(
                provider=OAuthCompleteRequestProvider.GOOGLE,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.control_v1auth_oauth_complete_oauth_complete(
            provider=provider,
            id_token=id_token,
            access_token=access_token,
            invite_token=invite_token,
            request_options=request_options,
        )
        return _response.data

    async def control_v1auth_reset_password_reset_password(
        self, *, token: str, password: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ResetPasswordResponse:
        """
        Parameters
        ----------
        token : str

        password : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResetPasswordResponse
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.control_v1auth_reset_password_reset_password(
                token="token",
                password="password",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.control_v1auth_reset_password_reset_password(
            token=token, password=password, request_options=request_options
        )
        return _response.data

    async def control_v1auth_api_keys_key_id_revoke_api_key(
        self, key_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        key_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.control_v1auth_api_keys_key_id_revoke_api_key(
                key_id="key_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.control_v1auth_api_keys_key_id_revoke_api_key(
            key_id, request_options=request_options
        )
        return _response.data

    async def control_v1auth_signup_signup(
        self,
        *,
        email: str,
        password: str,
        captcha_token: typing.Optional[str] = OMIT,
        invite_token: typing.Optional[str] = OMIT,
        team_invite_token: typing.Optional[str] = OMIT,
        phone_number: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SignupResponse:
        """
        Parameters
        ----------
        email : str

        password : str

        captcha_token : typing.Optional[str]

        invite_token : typing.Optional[str]

        team_invite_token : typing.Optional[str]

        phone_number : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SignupResponse
            Document created, URL follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.control_v1auth_signup_signup(
                email="email",
                password="password",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.control_v1auth_signup_signup(
            email=email,
            password=password,
            captcha_token=captcha_token,
            invite_token=invite_token,
            team_invite_token=team_invite_token,
            phone_number=phone_number,
            request_options=request_options,
        )
        return _response.data

    async def control_v1auth_linked_accounts_provider_unlink_oauth(
        self, provider: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        provider : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.control_v1auth_linked_accounts_provider_unlink_oauth(
                provider="provider",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.control_v1auth_linked_accounts_provider_unlink_oauth(
            provider, request_options=request_options
        )
        return _response.data

    async def control_v1auth_verify_email_verify_email(
        self, *, token: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Parameters
        ----------
        token : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.control_v1auth_verify_email_verify_email(
                token="token",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.control_v1auth_verify_email_verify_email(
            token=token, request_options=request_options
        )
        return _response.data

    async def v1auth_me_me(self, *, request_options: typing.Optional[RequestOptions] = None) -> UserResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserResponse
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.v1auth_me_me()


        asyncio.run(main())
        """
        _response = await self._raw_client.v1auth_me_me(request_options=request_options)
        return _response.data

    async def v1oauth_device_code_device_code(
        self,
        *,
        client_id: str,
        device_label: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DeviceCodeResponse:
        """
        Parameters
        ----------
        client_id : str

        device_label : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeviceCodeResponse
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.v1oauth_device_code_device_code(
                client_id="client_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.v1oauth_device_code_device_code(
            client_id=client_id, device_label=device_label, request_options=request_options
        )
        return _response.data

    async def v1oauth_revoke_revoke(
        self, *, token: str, client_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        token : str

        client_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.v1oauth_revoke_revoke(
                token="token",
                client_id="client_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.v1oauth_revoke_revoke(
            token=token, client_id=client_id, request_options=request_options
        )
        return _response.data

    async def v1oauth_token_token(
        self,
        *,
        grant_type: str,
        client_id: str,
        device_code: typing.Optional[str] = OMIT,
        refresh_token: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DeviceTokenResponse:
        """
        Parameters
        ----------
        grant_type : str

        client_id : str

        device_code : typing.Optional[str]

        refresh_token : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeviceTokenResponse
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.v1oauth_token_token(
                grant_type="grant_type",
                client_id="client_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.v1oauth_token_token(
            grant_type=grant_type,
            client_id=client_id,
            device_code=device_code,
            refresh_token=refresh_token,
            request_options=request_options,
        )
        return _response.data

    async def v1batches_batch_id_cancel_cancel_batch(
        self, batch_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BatchResponse:
        """
        Parameters
        ----------
        batch_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BatchResponse
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.v1batches_batch_id_cancel_cancel_batch(
                batch_id="batch_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.v1batches_batch_id_cancel_cancel_batch(
            batch_id, request_options=request_options
        )
        return _response.data

    async def v1batches_list_batches(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BatchListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BatchListResponse
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.v1batches_list_batches()


        asyncio.run(main())
        """
        _response = await self._raw_client.v1batches_list_batches(request_options=request_options)
        return _response.data

    async def v1batches_create_batch(
        self,
        *,
        requests: typing.Sequence[InferenceRequest],
        window: typing.Optional[BatchCreateRequestWindow] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BatchResponse:
        """
        Parameters
        ----------
        requests : typing.Sequence[InferenceRequest]
            One or more inference rows sharing the same `body.model`. Each `body` is normalized to chat-completions shape at create (Responses `input` → `messages`), validated, then enqueued. Invalid rows return HTTP 400 with `requests[i]` and optional `custom_id`.

        window : typing.Optional[BatchCreateRequestWindow]
            Completion window for every row in the batch (`"24h"` is the only supported value).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BatchResponse
            Document created, URL follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, InferenceRequest

        client = AsyncFernApi()


        async def main() -> None:
            await client.v1batches_create_batch(
                requests=[
                    InferenceRequest(
                        body={"key": "value"},
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.v1batches_create_batch(
            requests=requests, window=window, request_options=request_options
        )
        return _response.data

    async def v1batches_batch_id_get_batch(
        self, batch_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BatchResponse:
        """
        Parameters
        ----------
        batch_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BatchResponse
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.v1batches_batch_id_get_batch(
                batch_id="batch_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.v1batches_batch_id_get_batch(batch_id, request_options=request_options)
        return _response.data

    async def v1batches_batch_id_results_get_results(
        self, batch_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BatchResultsResponse:
        """
        Parameters
        ----------
        batch_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BatchResultsResponse
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.v1batches_batch_id_results_get_results(
                batch_id="batch_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.v1batches_batch_id_results_get_results(
            batch_id, request_options=request_options
        )
        return _response.data

    async def v1batches_batch_id_results_jsonl_get_results_jsonl(
        self, batch_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        Parameters
        ----------
        batch_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.v1batches_batch_id_results_jsonl_get_results_jsonl(
                batch_id="batch_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.v1batches_batch_id_results_jsonl_get_results_jsonl(
            batch_id, request_options=request_options
        )
        return _response.data

    async def control_v1billing_topups_create_topup(
        self, *, nonce: str, amount_usd: str, request_options: typing.Optional[RequestOptions] = None
    ) -> TopupCreateResponse:
        """
        Parameters
        ----------
        nonce : str
            Client-generated nonce to stabilize idempotency.

        amount_usd : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TopupCreateResponse
            Document created, URL follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.control_v1billing_topups_create_topup(
                nonce="nonce",
                amount_usd="amount_usd",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.control_v1billing_topups_create_topup(
            nonce=nonce, amount_usd=amount_usd, request_options=request_options
        )
        return _response.data

    async def control_v1billing_balance_get_balance(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BillingBalanceResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BillingBalanceResponse
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.control_v1billing_balance_get_balance()


        asyncio.run(main())
        """
        _response = await self._raw_client.control_v1billing_balance_get_balance(request_options=request_options)
        return _response.data

    async def control_v1billing_summary_get_summary(
        self, *, days: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> BillingSummaryResponse:
        """
        Parameters
        ----------
        days : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BillingSummaryResponse
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.control_v1billing_summary_get_summary()


        asyncio.run(main())
        """
        _response = await self._raw_client.control_v1billing_summary_get_summary(
            days=days, request_options=request_options
        )
        return _response.data

    async def control_v1billing_transactions_get_transactions(
        self,
        *,
        limit: typing.Optional[int] = None,
        starting_after: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LedgerListResponse:
        """
        Parameters
        ----------
        limit : typing.Optional[int]

        starting_after : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LedgerListResponse
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.control_v1billing_transactions_get_transactions()


        asyncio.run(main())
        """
        _response = await self._raw_client.control_v1billing_transactions_get_transactions(
            limit=limit, starting_after=starting_after, request_options=request_options
        )
        return _response.data

    async def control_v1teams_me_members_list_members(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> MemberListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MemberListResponse
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.control_v1teams_me_members_list_members()


        asyncio.run(main())
        """
        _response = await self._raw_client.control_v1teams_me_members_list_members(request_options=request_options)
        return _response.data

    async def control_v1teams_me_members_add_member(
        self, *, email: str, request_options: typing.Optional[RequestOptions] = None
    ) -> TeamMemberItem:
        """
        Parameters
        ----------
        email : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TeamMemberItem
            Document created, URL follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.control_v1teams_me_members_add_member(
                email="email",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.control_v1teams_me_members_add_member(
            email=email, request_options=request_options
        )
        return _response.data

    async def control_v1teams_me_get_me(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TeamMeResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TeamMeResponse
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.control_v1teams_me_get_me()


        asyncio.run(main())
        """
        _response = await self._raw_client.control_v1teams_me_get_me(request_options=request_options)
        return _response.data

    async def control_v1teams_me_update_me(
        self,
        *,
        zero_data_retention_enabled: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TeamMeResponse:
        """
        Parameters
        ----------
        zero_data_retention_enabled : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TeamMeResponse
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.control_v1teams_me_update_me()


        asyncio.run(main())
        """
        _response = await self._raw_client.control_v1teams_me_update_me(
            zero_data_retention_enabled=zero_data_retention_enabled, request_options=request_options
        )
        return _response.data

    async def control_v1teams_me_members_user_id_remove_member(
        self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        user_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.control_v1teams_me_members_user_id_remove_member(
                user_id="user_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.control_v1teams_me_members_user_id_remove_member(
            user_id, request_options=request_options
        )
        return _response.data

    async def control_v1teams_me_members_user_id_update_member(
        self,
        user_id: str,
        *,
        role: typing.Optional[MemberUpdateRequestRole] = OMIT,
        department_id: typing.Optional[str] = OMIT,
        is_department_head: typing.Optional[bool] = OMIT,
        is_active: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MemberItem:
        """
        Parameters
        ----------
        user_id : str

        role : typing.Optional[MemberUpdateRequestRole]

        department_id : typing.Optional[str]

        is_department_head : typing.Optional[bool]

        is_active : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MemberItem
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.control_v1teams_me_members_user_id_update_member(
                user_id="user_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.control_v1teams_me_members_user_id_update_member(
            user_id,
            role=role,
            department_id=department_id,
            is_department_head=is_department_head,
            is_active=is_active,
            request_options=request_options,
        )
        return _response.data

    async def control_v1teams_me_departments_list_departments(
        self, *, include_deleted: typing.Optional[bool] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> DepartmentListResponse:
        """
        Parameters
        ----------
        include_deleted : typing.Optional[bool]
            Include soft-deleted departments

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DepartmentListResponse
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.control_v1teams_me_departments_list_departments()


        asyncio.run(main())
        """
        _response = await self._raw_client.control_v1teams_me_departments_list_departments(
            include_deleted=include_deleted, request_options=request_options
        )
        return _response.data

    async def control_v1teams_me_departments_create_department(
        self, *, name: str, request_options: typing.Optional[RequestOptions] = None
    ) -> DepartmentItem:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DepartmentItem
            Document created, URL follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.control_v1teams_me_departments_create_department(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.control_v1teams_me_departments_create_department(
            name=name, request_options=request_options
        )
        return _response.data

    async def control_v1teams_me_invites_list_invites(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> InviteListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InviteListResponse
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.control_v1teams_me_invites_list_invites()


        asyncio.run(main())
        """
        _response = await self._raw_client.control_v1teams_me_invites_list_invites(request_options=request_options)
        return _response.data

    async def control_v1teams_me_invites_create_invite(
        self,
        *,
        email: str,
        department_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InviteItem:
        """
        Parameters
        ----------
        email : str

        department_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InviteItem
            Document created, URL follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.control_v1teams_me_invites_create_invite(
                email="email",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.control_v1teams_me_invites_create_invite(
            email=email, department_id=department_id, request_options=request_options
        )
        return _response.data

    async def control_v1teams_me_departments_department_id_delete_department(
        self, department_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        department_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.control_v1teams_me_departments_department_id_delete_department(
                department_id="department_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.control_v1teams_me_departments_department_id_delete_department(
            department_id, request_options=request_options
        )
        return _response.data

    async def control_v1teams_me_departments_department_id_update_department(
        self,
        department_id: str,
        *,
        name: typing.Optional[str] = OMIT,
        monthly_limit_micros: typing.Optional[int] = OMIT,
        daily_limit_micros: typing.Optional[int] = OMIT,
        member_default_monthly_limit_micros: typing.Optional[int] = OMIT,
        member_default_daily_limit_micros: typing.Optional[int] = OMIT,
        model_allowlist: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DepartmentItem:
        """
        Parameters
        ----------
        department_id : str

        name : typing.Optional[str]

        monthly_limit_micros : typing.Optional[int]

        daily_limit_micros : typing.Optional[int]

        member_default_monthly_limit_micros : typing.Optional[int]

        member_default_daily_limit_micros : typing.Optional[int]

        model_allowlist : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DepartmentItem
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.control_v1teams_me_departments_department_id_update_department(
                department_id="department_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.control_v1teams_me_departments_department_id_update_department(
            department_id,
            name=name,
            monthly_limit_micros=monthly_limit_micros,
            daily_limit_micros=daily_limit_micros,
            member_default_monthly_limit_micros=member_default_monthly_limit_micros,
            member_default_daily_limit_micros=member_default_daily_limit_micros,
            model_allowlist=model_allowlist,
            request_options=request_options,
        )
        return _response.data

    async def control_v1teams_me_audit_log_get_audit_log(
        self,
        *,
        action: typing.Optional[str] = None,
        q: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AuditLogResponse:
        """
        Parameters
        ----------
        action : typing.Optional[str]
            Filter to one action

        q : typing.Optional[str]
            Search actor, target or action text

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuditLogResponse
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.control_v1teams_me_audit_log_get_audit_log()


        asyncio.run(main())
        """
        _response = await self._raw_client.control_v1teams_me_audit_log_get_audit_log(
            action=action, q=q, limit=limit, request_options=request_options
        )
        return _response.data

    async def control_v1teams_me_model_policy_get_model_policy(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ModelPolicyResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ModelPolicyResponse
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.control_v1teams_me_model_policy_get_model_policy()


        asyncio.run(main())
        """
        _response = await self._raw_client.control_v1teams_me_model_policy_get_model_policy(
            request_options=request_options
        )
        return _response.data

    async def control_v1teams_me_model_policy_update_model_policy(
        self,
        *,
        org_allowlist: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ModelPolicyResponse:
        """
        Parameters
        ----------
        org_allowlist : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ModelPolicyResponse
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.control_v1teams_me_model_policy_update_model_policy()


        asyncio.run(main())
        """
        _response = await self._raw_client.control_v1teams_me_model_policy_update_model_policy(
            org_allowlist=org_allowlist, request_options=request_options
        )
        return _response.data

    async def control_v1teams_me_organization_get_organization(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OrganizationResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OrganizationResponse
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.control_v1teams_me_organization_get_organization()


        asyncio.run(main())
        """
        _response = await self._raw_client.control_v1teams_me_organization_get_organization(
            request_options=request_options
        )
        return _response.data

    async def control_v1teams_me_organization_update_organization(
        self,
        *,
        name: typing.Optional[str] = OMIT,
        departments_enabled: typing.Optional[bool] = OMIT,
        zero_data_retention_enabled: typing.Optional[bool] = OMIT,
        alert_threshold_pct: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OrganizationResponse:
        """
        Parameters
        ----------
        name : typing.Optional[str]

        departments_enabled : typing.Optional[bool]

        zero_data_retention_enabled : typing.Optional[bool]

        alert_threshold_pct : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OrganizationResponse
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.control_v1teams_me_organization_update_organization()


        asyncio.run(main())
        """
        _response = await self._raw_client.control_v1teams_me_organization_update_organization(
            name=name,
            departments_enabled=departments_enabled,
            zero_data_retention_enabled=zero_data_retention_enabled,
            alert_threshold_pct=alert_threshold_pct,
            request_options=request_options,
        )
        return _response.data

    async def control_v1teams_me_spend_policy_get_spend_policy(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SpendPolicyResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SpendPolicyResponse
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.control_v1teams_me_spend_policy_get_spend_policy()


        asyncio.run(main())
        """
        _response = await self._raw_client.control_v1teams_me_spend_policy_get_spend_policy(
            request_options=request_options
        )
        return _response.data

    async def control_v1teams_me_spend_policy_update_spend_policy(
        self,
        *,
        monthly_limit_micros: typing.Optional[int] = OMIT,
        daily_limit_micros: typing.Optional[int] = OMIT,
        member_default_monthly_limit_micros: typing.Optional[int] = OMIT,
        member_default_daily_limit_micros: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SpendPolicyResponse:
        """
        Parameters
        ----------
        monthly_limit_micros : typing.Optional[int]

        daily_limit_micros : typing.Optional[int]

        member_default_monthly_limit_micros : typing.Optional[int]

        member_default_daily_limit_micros : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SpendPolicyResponse
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.control_v1teams_me_spend_policy_update_spend_policy()


        asyncio.run(main())
        """
        _response = await self._raw_client.control_v1teams_me_spend_policy_update_spend_policy(
            monthly_limit_micros=monthly_limit_micros,
            daily_limit_micros=daily_limit_micros,
            member_default_monthly_limit_micros=member_default_monthly_limit_micros,
            member_default_daily_limit_micros=member_default_daily_limit_micros,
            request_options=request_options,
        )
        return _response.data

    async def control_v1teams_me_api_keys_list_api_keys(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OrgApiKeyListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OrgApiKeyListResponse
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.control_v1teams_me_api_keys_list_api_keys()


        asyncio.run(main())
        """
        _response = await self._raw_client.control_v1teams_me_api_keys_list_api_keys(request_options=request_options)
        return _response.data

    async def control_v1teams_me_departments_department_id_restore_restore_department(
        self, department_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DepartmentItem:
        """
        Parameters
        ----------
        department_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DepartmentItem
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.control_v1teams_me_departments_department_id_restore_restore_department(
                department_id="department_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.control_v1teams_me_departments_department_id_restore_restore_department(
            department_id, request_options=request_options
        )
        return _response.data

    async def control_v1teams_me_api_keys_key_id_revoke_api_key(
        self, key_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        key_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.control_v1teams_me_api_keys_key_id_revoke_api_key(
                key_id="key_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.control_v1teams_me_api_keys_key_id_revoke_api_key(
            key_id, request_options=request_options
        )
        return _response.data

    async def control_v1teams_me_api_keys_key_id_update_api_key(
        self,
        key_id: str,
        *,
        name: typing.Optional[str] = OMIT,
        tag: typing.Optional[str] = OMIT,
        monthly_limit_micros: typing.Optional[int] = OMIT,
        daily_limit_micros: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OrgApiKeyItem:
        """
        Parameters
        ----------
        key_id : str

        name : typing.Optional[str]

        tag : typing.Optional[str]

        monthly_limit_micros : typing.Optional[int]

        daily_limit_micros : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OrgApiKeyItem
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.control_v1teams_me_api_keys_key_id_update_api_key(
                key_id="key_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.control_v1teams_me_api_keys_key_id_update_api_key(
            key_id,
            name=name,
            tag=tag,
            monthly_limit_micros=monthly_limit_micros,
            daily_limit_micros=daily_limit_micros,
            request_options=request_options,
        )
        return _response.data

    async def control_v1teams_me_invites_invite_id_revoke_invite(
        self, invite_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        invite_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.control_v1teams_me_invites_invite_id_revoke_invite(
                invite_id="invite_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.control_v1teams_me_invites_invite_id_revoke_invite(
            invite_id, request_options=request_options
        )
        return _response.data

    async def control_v1teams_me_members_user_id_spend_policy_update_member_spend_policy(
        self,
        user_id: str,
        *,
        monthly_limit_micros: typing.Optional[int] = OMIT,
        daily_limit_micros: typing.Optional[int] = OMIT,
        model_caps: typing.Optional[typing.Sequence[MemberModelCapRequest]] = OMIT,
        model_allowlist: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MemberItem:
        """
        Parameters
        ----------
        user_id : str

        monthly_limit_micros : typing.Optional[int]

        daily_limit_micros : typing.Optional[int]

        model_caps : typing.Optional[typing.Sequence[MemberModelCapRequest]]

        model_allowlist : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MemberItem
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.control_v1teams_me_members_user_id_spend_policy_update_member_spend_policy(
                user_id="user_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.control_v1teams_me_members_user_id_spend_policy_update_member_spend_policy(
            user_id,
            monthly_limit_micros=monthly_limit_micros,
            daily_limit_micros=daily_limit_micros,
            model_caps=model_caps,
            model_allowlist=model_allowlist,
            request_options=request_options,
        )
        return _response.data

    async def control_v1teams_invites_accept_accept_invite(
        self, *, token: str, request_options: typing.Optional[RequestOptions] = None
    ) -> InviteAcceptResponse:
        """
        Parameters
        ----------
        token : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InviteAcceptResponse
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.control_v1teams_invites_accept_accept_invite(
                token="token",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.control_v1teams_invites_accept_accept_invite(
            token=token, request_options=request_options
        )
        return _response.data

    async def control_v1teams_invites_token_get_invite_preview(
        self, token: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> InvitePreviewResponse:
        """
        Parameters
        ----------
        token : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InvitePreviewResponse
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.control_v1teams_invites_token_get_invite_preview(
                token="token",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.control_v1teams_invites_token_get_invite_preview(
            token, request_options=request_options
        )
        return _response.data

    async def control_v1activity_export_csv_export_activity_csv(
        self,
        *,
        limit: typing.Optional[int] = None,
        type: typing.Optional[str] = None,
        status: typing.Optional[str] = None,
        model: typing.Optional[str] = None,
        api_key_id: typing.Optional[str] = None,
        user_id: typing.Optional[str] = None,
        tag: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        limit : typing.Optional[int]
            Rows to export

        type : typing.Optional[str]

        status : typing.Optional[str]

        model : typing.Optional[str]

        api_key_id : typing.Optional[str]

        user_id : typing.Optional[str]

        tag : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.control_v1activity_export_csv_export_activity_csv()


        asyncio.run(main())
        """
        _response = await self._raw_client.control_v1activity_export_csv_export_activity_csv(
            limit=limit,
            type=type,
            status=status,
            model=model,
            api_key_id=api_key_id,
            user_id=user_id,
            tag=tag,
            request_options=request_options,
        )
        return _response.data

    async def control_v1activity_request_id_get_activity_detail(
        self, request_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ActivityItemDetail:
        """
        Parameters
        ----------
        request_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActivityItemDetail
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.control_v1activity_request_id_get_activity_detail(
                request_id="request_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.control_v1activity_request_id_get_activity_detail(
            request_id, request_options=request_options
        )
        return _response.data

    async def control_v1activity_list_activity(
        self,
        *,
        page_size: typing.Optional[int] = None,
        cursor: typing.Optional[str] = None,
        type: typing.Optional[str] = None,
        status: typing.Optional[str] = None,
        model: typing.Optional[str] = None,
        created_after: typing.Optional[str] = None,
        created_before: typing.Optional[str] = None,
        api_key_id: typing.Optional[str] = None,
        user_id: typing.Optional[str] = None,
        tag: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ActivityListResponse:
        """
        Parameters
        ----------
        page_size : typing.Optional[int]

        cursor : typing.Optional[str]
            UUIDv7 id of the last row of the previous page (keyset)

        type : typing.Optional[str]

        status : typing.Optional[str]

        model : typing.Optional[str]

        created_after : typing.Optional[str]

        created_before : typing.Optional[str]

        api_key_id : typing.Optional[str]
            Filter activity to one API key

        user_id : typing.Optional[str]
            Team admins: filter activity to one member

        tag : typing.Optional[str]
            Filter activity to keys carrying this tag

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActivityListResponse
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.control_v1activity_list_activity()


        asyncio.run(main())
        """
        _response = await self._raw_client.control_v1activity_list_activity(
            page_size=page_size,
            cursor=cursor,
            type=type,
            status=status,
            model=model,
            created_after=created_after,
            created_before=created_before,
            api_key_id=api_key_id,
            user_id=user_id,
            tag=tag,
            request_options=request_options,
        )
        return _response.data

    async def control_v1activity_models_list_models(
        self, *, user_id: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[str]:
        """
        Parameters
        ----------
        user_id : typing.Optional[str]
            Team admins: filter models to one member

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.control_v1activity_models_list_models()


        asyncio.run(main())
        """
        _response = await self._raw_client.control_v1activity_models_list_models(
            user_id=user_id, request_options=request_options
        )
        return _response.data

    async def control_v1models_custom_create_custom_model(
        self,
        *,
        model_id: str,
        architecture: CustomModelCreateRequestArchitecture,
        display_name: typing.Optional[str] = OMIT,
        modality: typing.Optional[CustomModelCreateRequestModality] = OMIT,
        architecture_detail: typing.Optional[str] = OMIT,
        artifact_type: typing.Optional[CustomModelCreateRequestArtifactType] = OMIT,
        base_model_id: typing.Optional[str] = OMIT,
        hf_repo: typing.Optional[str] = OMIT,
        hf_revision: typing.Optional[str] = OMIT,
        private_repo: typing.Optional[bool] = OMIT,
        hf_token: typing.Optional[str] = OMIT,
        notes: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CatalogModelResponse:
        """
        Parameters
        ----------
        model_id : str

        architecture : CustomModelCreateRequestArchitecture

        display_name : typing.Optional[str]

        modality : typing.Optional[CustomModelCreateRequestModality]

        architecture_detail : typing.Optional[str]

        artifact_type : typing.Optional[CustomModelCreateRequestArtifactType]

        base_model_id : typing.Optional[str]

        hf_repo : typing.Optional[str]

        hf_revision : typing.Optional[str]

        private_repo : typing.Optional[bool]

        hf_token : typing.Optional[str]

        notes : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CatalogModelResponse
            Document created, URL follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, CustomModelCreateRequestArchitecture

        client = AsyncFernApi()


        async def main() -> None:
            await client.control_v1models_custom_create_custom_model(
                model_id="model_id",
                architecture=CustomModelCreateRequestArchitecture.QWEN,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.control_v1models_custom_create_custom_model(
            model_id=model_id,
            architecture=architecture,
            display_name=display_name,
            modality=modality,
            architecture_detail=architecture_detail,
            artifact_type=artifact_type,
            base_model_id=base_model_id,
            hf_repo=hf_repo,
            hf_revision=hf_revision,
            private_repo=private_repo,
            hf_token=hf_token,
            notes=notes,
            request_options=request_options,
        )
        return _response.data

    async def control_v1models_custom_delete_custom_model(
        self, *, model_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        model_id : str
            Custom model id (e.g. org/name)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.control_v1models_custom_delete_custom_model(
                model_id="model_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.control_v1models_custom_delete_custom_model(
            model_id=model_id, request_options=request_options
        )
        return _response.data

    async def control_v1models_catalog_get_catalog(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CatalogListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CatalogListResponse
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.control_v1models_catalog_get_catalog()


        asyncio.run(main())
        """
        _response = await self._raw_client.control_v1models_catalog_get_catalog(request_options=request_options)
        return _response.data

    async def control_v1models_request_deployment_request_model_deployment(
        self,
        *,
        model_id: str,
        display_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ModelDeploymentRequestResponse:
        """
        Parameters
        ----------
        model_id : str

        display_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ModelDeploymentRequestResponse
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.control_v1models_request_deployment_request_model_deployment(
                model_id="model_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.control_v1models_request_deployment_request_model_deployment(
            model_id=model_id, display_name=display_name, request_options=request_options
        )
        return _response.data

    async def control_v1models_search_search_models(
        self,
        *,
        q: typing.Optional[str] = None,
        modality: typing.Optional[str] = None,
        status: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ModelSearchResponse:
        """
        Parameters
        ----------
        q : typing.Optional[str]
            Filter by model id, display name, or provider

        modality : typing.Optional[str]

        status : typing.Optional[str]
            One of: "available", "coming_soon", "deprecated", "all"

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ModelSearchResponse
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.control_v1models_search_search_models()


        asyncio.run(main())
        """
        _response = await self._raw_client.control_v1models_search_search_models(
            q=q, modality=modality, status=status, request_options=request_options
        )
        return _response.data

    async def control_v1deployments_list_deployments(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeploymentListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeploymentListResponse
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.control_v1deployments_list_deployments()


        asyncio.run(main())
        """
        _response = await self._raw_client.control_v1deployments_list_deployments(request_options=request_options)
        return _response.data

    async def control_v1deployments_create_deployment(
        self,
        *,
        name: str,
        model_source: DeploymentCreateRequestModelSource,
        model_id: str,
        region: typing.Optional[DeploymentCreateRequestRegion] = OMIT,
        performance: typing.Optional[DeploymentCreateRequestPerformance] = OMIT,
        min_replicas: typing.Optional[int] = OMIT,
        max_replicas: typing.Optional[int] = OMIT,
        notes: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DeploymentResponse:
        """
        Parameters
        ----------
        name : str

        model_source : DeploymentCreateRequestModelSource

        model_id : str

        region : typing.Optional[DeploymentCreateRequestRegion]

        performance : typing.Optional[DeploymentCreateRequestPerformance]

        min_replicas : typing.Optional[int]

        max_replicas : typing.Optional[int]

        notes : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeploymentResponse
            Document created, URL follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, DeploymentCreateRequestModelSource

        client = AsyncFernApi()


        async def main() -> None:
            await client.control_v1deployments_create_deployment(
                name="name",
                model_source=DeploymentCreateRequestModelSource.PLATFORM,
                model_id="model_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.control_v1deployments_create_deployment(
            name=name,
            model_source=model_source,
            model_id=model_id,
            region=region,
            performance=performance,
            min_replicas=min_replicas,
            max_replicas=max_replicas,
            notes=notes,
            request_options=request_options,
        )
        return _response.data

    async def control_v1deployments_deployment_id_delete_deployment(
        self, deployment_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        deployment_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.control_v1deployments_deployment_id_delete_deployment(
                deployment_id="deployment_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.control_v1deployments_deployment_id_delete_deployment(
            deployment_id, request_options=request_options
        )
        return _response.data

    async def v1responses_response_id_get_response(
        self, response_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResponseItem:
        """
        Parameters
        ----------
        response_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseItem
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.v1responses_response_id_get_response(
                response_id="response_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.v1responses_response_id_get_response(
            response_id, request_options=request_options
        )
        return _response.data

    async def v1responses_response_id_cancel_response(
        self, response_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResponseItem:
        """
        Parameters
        ----------
        response_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseItem
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.v1responses_response_id_cancel_response(
                response_id="response_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.v1responses_response_id_cancel_response(
            response_id, request_options=request_options
        )
        return _response.data

    async def v1responses_list_responses(
        self,
        *,
        limit: typing.Optional[int] = None,
        stream_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResponseList:
        """
        Parameters
        ----------
        limit : typing.Optional[int]

        stream_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseList
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.v1responses_list_responses()


        asyncio.run(main())
        """
        _response = await self._raw_client.v1responses_list_responses(
            limit=limit, stream_id=stream_id, request_options=request_options
        )
        return _response.data

    async def v1responses_create_response(
        self,
        *,
        model: str,
        input: ResponseCreateRequestInput,
        instructions: typing.Optional[str] = OMIT,
        tools: typing.Optional[typing.Sequence[typing.Dict[str, typing.Any]]] = OMIT,
        tool_choice: typing.Optional[ResponseCreateRequestToolChoice] = OMIT,
        max_output_tokens: typing.Optional[int] = OMIT,
        temperature: typing.Optional[float] = OMIT,
        top_p: typing.Optional[float] = OMIT,
        include_reasoning: typing.Optional[bool] = OMIT,
        enable_thinking: typing.Optional[bool] = OMIT,
        reasoning: typing.Optional[ReasoningConfig] = OMIT,
        include: typing.Optional[typing.Sequence[str]] = OMIT,
        background: typing.Optional[bool] = OMIT,
        stream: typing.Optional[bool] = OMIT,
        text: typing.Optional[ResponseTextConfig] = OMIT,
        prompt_cache_key: typing.Optional[str] = OMIT,
        service_tier: typing.Optional[str] = OMIT,
        max_queue_wait_s: typing.Optional[int] = OMIT,
        metadata: typing.Optional[ResponseMetadata] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> V1ResponsesCreateResponseResponse:
        """
        Parameters
        ----------
        model : str
            Model identifier, e.g. "zai-org/GLM-5"

        input : ResponseCreateRequestInput
            Input for the completion. Either a plain string (shorthand for a single user message) or an array of OpenAI Responses input items.

        instructions : typing.Optional[str]
            Developer instructions (system prompt).

        tools : typing.Optional[typing.Sequence[typing.Dict[str, typing.Any]]]

        tool_choice : typing.Optional[ResponseCreateRequestToolChoice]

        max_output_tokens : typing.Optional[int]

        temperature : typing.Optional[float]

        top_p : typing.Optional[float]

        include_reasoning : typing.Optional[bool]

        enable_thinking : typing.Optional[bool]

        reasoning : typing.Optional[ReasoningConfig]

        include : typing.Optional[typing.Sequence[str]]
            Ignored. Every value OpenAI defines here (web search, code interpreter, computer use, file search, logprobs, encrypted reasoning) depends on a feature this API does not implement, so the requested extra data is never present in the response regardless. Silently ignored rather than rejected: upstream routers such as requesty.ai count a 400 as a failed request against our reliability, while an ignored `include` degrades gracefully — the caller simply gets none of the extra data they would not have received anyway.

        background : typing.Optional[bool]

        stream : typing.Optional[bool]

        text : typing.Optional[ResponseTextConfig]

        prompt_cache_key : typing.Optional[str]
            Stable identifier for a sequence of requests that share a long prefix (a chat session, an agent loop). Requests with the same key are routed to the same worker while it stays warm, so the shared prefix is served from its prompt cache. Without it, placement is inferred from the input text.

        service_tier : typing.Optional[str]
            Processing tier for the request. `"flex"` selects flex processing (beta) on flex-enabled accounts: discounted tokens in exchange for lower scheduling priority and best-effort completion — the request may queue significantly longer than default-tier requests, so raise your client timeout accordingly, or use `background: true` and poll. All other accepted values (`auto`, `default`, `scale`, `priority`) are served at the default tier. Responses echo the tier actually served in `service_tier`.

        max_queue_wait_s : typing.Optional[int]
            Maximum projected wait behind already-queued work, in seconds (pending time already spent counts against it). Your own prompt's prefill time is not counted — the bound is on congestion, not prompt size. Admission control, best effort — an admitted request is served to completion. Incompatible with `background: true` (background rows queue by design); flex-tier requests count their deliberate dispatch hold against the bound.

        metadata : typing.Optional[ResponseMetadata]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        V1ResponsesCreateResponseResponse
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.v1responses_create_response(
                model="model",
                input="input",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.v1responses_create_response(
            model=model,
            input=input,
            instructions=instructions,
            tools=tools,
            tool_choice=tool_choice,
            max_output_tokens=max_output_tokens,
            temperature=temperature,
            top_p=top_p,
            include_reasoning=include_reasoning,
            enable_thinking=enable_thinking,
            reasoning=reasoning,
            include=include,
            background=background,
            stream=stream,
            text=text,
            prompt_cache_key=prompt_cache_key,
            service_tier=service_tier,
            max_queue_wait_s=max_queue_wait_s,
            metadata=metadata,
            request_options=request_options,
        )
        return _response.data

    async def v1responses_events_list_response_events(
        self,
        *,
        stream_id: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        starting_after: typing.Optional[str] = None,
        ending_before: typing.Optional[str] = None,
        wait_ms: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StreamEventListResponse:
        """
        Parameters
        ----------
        stream_id : typing.Optional[str]

        limit : typing.Optional[int]

        starting_after : typing.Optional[str]

        ending_before : typing.Optional[str]

        wait_ms : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StreamEventListResponse
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.v1responses_events_list_response_events()


        asyncio.run(main())
        """
        _response = await self._raw_client.v1responses_events_list_response_events(
            stream_id=stream_id,
            limit=limit,
            starting_after=starting_after,
            ending_before=ending_before,
            wait_ms=wait_ms,
            request_options=request_options,
        )
        return _response.data

    async def v1chat_completions_create_chat_completion(
        self,
        *,
        model: str,
        messages: typing.Sequence[ChatMessage],
        temperature: typing.Optional[float] = OMIT,
        top_p: typing.Optional[float] = OMIT,
        presence_penalty: typing.Optional[float] = OMIT,
        frequency_penalty: typing.Optional[float] = OMIT,
        max_tokens: typing.Optional[int] = OMIT,
        max_completion_tokens: typing.Optional[int] = OMIT,
        top_k: typing.Optional[int] = OMIT,
        min_p: typing.Optional[float] = OMIT,
        repetition_penalty: typing.Optional[float] = OMIT,
        stop: typing.Optional[ChatCompletionCreateRequestStop] = OMIT,
        seed: typing.Optional[int] = OMIT,
        stream: typing.Optional[bool] = OMIT,
        stream_options: typing.Optional[StreamOptions] = OMIT,
        tools: typing.Optional[typing.Sequence[typing.Dict[str, typing.Any]]] = OMIT,
        tool_choice: typing.Optional[ChatCompletionCreateRequestToolChoice] = OMIT,
        response_format: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        reasoning_effort: typing.Optional[ChatCompletionCreateRequestReasoningEffort] = OMIT,
        enable_thinking: typing.Optional[bool] = OMIT,
        prompt_cache_key: typing.Optional[str] = OMIT,
        service_tier: typing.Optional[str] = OMIT,
        max_queue_wait_s: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> V1ChatCompletionsCreateChatCompletionResponse:
        """
        Parameters
        ----------
        model : str

        messages : typing.Sequence[ChatMessage]

        temperature : typing.Optional[float]

        top_p : typing.Optional[float]

        presence_penalty : typing.Optional[float]

        frequency_penalty : typing.Optional[float]

        max_tokens : typing.Optional[int]

        max_completion_tokens : typing.Optional[int]

        top_k : typing.Optional[int]

        min_p : typing.Optional[float]

        repetition_penalty : typing.Optional[float]

        stop : typing.Optional[ChatCompletionCreateRequestStop]

        seed : typing.Optional[int]

        stream : typing.Optional[bool]

        stream_options : typing.Optional[StreamOptions]

        tools : typing.Optional[typing.Sequence[typing.Dict[str, typing.Any]]]

        tool_choice : typing.Optional[ChatCompletionCreateRequestToolChoice]

        response_format : typing.Optional[typing.Dict[str, typing.Any]]

        reasoning_effort : typing.Optional[ChatCompletionCreateRequestReasoningEffort]

        enable_thinking : typing.Optional[bool]

        prompt_cache_key : typing.Optional[str]
            Stable identifier for a sequence of requests that share a long prefix (a chat session, an agent loop). Requests with the same key are routed to the same worker while it stays warm, so the shared prefix is served from its prompt cache. Without it, placement is inferred from the message text.

        service_tier : typing.Optional[str]
            Processing tier for the request. `"flex"` selects flex processing (beta) on flex-enabled accounts: discounted tokens in exchange for lower scheduling priority and best-effort completion — the request may queue significantly longer than default-tier requests, so raise your client timeout accordingly. A flex request that cannot complete in time fails with 408 (OpenAI SDKs retry it automatically). All other accepted values (`auto`, `default`, `scale`, `priority`) are served at the default tier. Responses echo the tier actually served in `service_tier`.

        max_queue_wait_s : typing.Optional[int]
            Maximum projected wait behind already-queued work, in seconds (pending time already spent counts against it). Your own prompt's prefill time is not counted — the bound is on congestion, not prompt size. Admission control, best effort — an admitted request is served to completion. Flex-tier requests count their deliberate dispatch hold against the bound.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        V1ChatCompletionsCreateChatCompletionResponse
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, ChatMessage

        client = AsyncFernApi()


        async def main() -> None:
            await client.v1chat_completions_create_chat_completion(
                model="model",
                messages=[
                    ChatMessage(
                        role="role",
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.v1chat_completions_create_chat_completion(
            model=model,
            messages=messages,
            temperature=temperature,
            top_p=top_p,
            presence_penalty=presence_penalty,
            frequency_penalty=frequency_penalty,
            max_tokens=max_tokens,
            max_completion_tokens=max_completion_tokens,
            top_k=top_k,
            min_p=min_p,
            repetition_penalty=repetition_penalty,
            stop=stop,
            seed=seed,
            stream=stream,
            stream_options=stream_options,
            tools=tools,
            tool_choice=tool_choice,
            response_format=response_format,
            reasoning_effort=reasoning_effort,
            enable_thinking=enable_thinking,
            prompt_cache_key=prompt_cache_key,
            service_tier=service_tier,
            max_queue_wait_s=max_queue_wait_s,
            request_options=request_options,
        )
        return _response.data

    async def v1embeddings_create_embedding(
        self,
        *,
        model: str,
        input: CreateEmbeddingRequestInput,
        encoding_format: typing.Optional[CreateEmbeddingRequestEncodingFormat] = OMIT,
        dimensions: typing.Optional[int] = OMIT,
        user: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        model : str

        input : CreateEmbeddingRequestInput

        encoding_format : typing.Optional[CreateEmbeddingRequestEncodingFormat]

        dimensions : typing.Optional[int]

        user : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.v1embeddings_create_embedding(
                model="model",
                input="input",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.v1embeddings_create_embedding(
            model=model,
            input=input,
            encoding_format=encoding_format,
            dimensions=dimensions,
            user=user,
            request_options=request_options,
        )
        return _response.data

    async def v1messages_create_message(
        self,
        *,
        model: str,
        max_tokens: int,
        messages: typing.Sequence[AnthropicMessage],
        beta: typing.Optional[bool] = None,
        system: typing.Optional[AnthropicMessagesCreateRequestSystem] = OMIT,
        stop_sequences: typing.Optional[typing.Sequence[str]] = OMIT,
        stream: typing.Optional[bool] = OMIT,
        temperature: typing.Optional[float] = OMIT,
        top_p: typing.Optional[float] = OMIT,
        top_k: typing.Optional[int] = OMIT,
        tools: typing.Optional[typing.Sequence[typing.Dict[str, typing.Any]]] = OMIT,
        tool_choice: typing.Optional[AnthropicMessagesCreateRequestToolChoice] = OMIT,
        thinking: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        enable_thinking: typing.Optional[bool] = OMIT,
        max_queue_wait_s: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> V1MessagesCreateMessageResponse:
        """
        Parameters
        ----------
        model : str

        max_tokens : int

        messages : typing.Sequence[AnthropicMessage]

        beta : typing.Optional[bool]

        system : typing.Optional[AnthropicMessagesCreateRequestSystem]

        stop_sequences : typing.Optional[typing.Sequence[str]]

        stream : typing.Optional[bool]

        temperature : typing.Optional[float]

        top_p : typing.Optional[float]

        top_k : typing.Optional[int]

        tools : typing.Optional[typing.Sequence[typing.Dict[str, typing.Any]]]

        tool_choice : typing.Optional[AnthropicMessagesCreateRequestToolChoice]

        thinking : typing.Optional[typing.Dict[str, typing.Any]]

        enable_thinking : typing.Optional[bool]

        max_queue_wait_s : typing.Optional[int]
            Maximum projected wait behind already-queued work, in seconds (pending time already spent counts against it). Your own prompt's prefill time is not counted — the bound is on congestion, not prompt size. Admission control, best effort — an admitted request is served to completion.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        V1MessagesCreateMessageResponse
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AnthropicMessage, AnthropicMessageRole, AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.v1messages_create_message(
                model="model",
                max_tokens=1,
                messages=[
                    AnthropicMessage(
                        role=AnthropicMessageRole.USER,
                        content="content",
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.v1messages_create_message(
            model=model,
            max_tokens=max_tokens,
            messages=messages,
            beta=beta,
            system=system,
            stop_sequences=stop_sequences,
            stream=stream,
            temperature=temperature,
            top_p=top_p,
            top_k=top_k,
            tools=tools,
            tool_choice=tool_choice,
            thinking=thinking,
            enable_thinking=enable_thinking,
            max_queue_wait_s=max_queue_wait_s,
            request_options=request_options,
        )
        return _response.data

    async def v1models_list_models(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> V1ModelsListModelsResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        V1ModelsListModelsResponse
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.v1models_list_models()


        asyncio.run(main())
        """
        _response = await self._raw_client.v1models_list_models(request_options=request_options)
        return _response.data

    async def v1streams_list_streams(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> StreamListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StreamListResponse
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.v1streams_list_streams()


        asyncio.run(main())
        """
        _response = await self._raw_client.v1streams_list_streams(request_options=request_options)
        return _response.data

    async def v1streams_create_stream(
        self,
        *,
        name: str,
        window: typing.Optional[StreamCreateRequestWindow] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StreamDetailResponse:
        """
        Parameters
        ----------
        name : str

        window : typing.Optional[StreamCreateRequestWindow]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StreamDetailResponse
            Document created, URL follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.v1streams_create_stream(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.v1streams_create_stream(
            name=name, window=window, request_options=request_options
        )
        return _response.data

    async def v1streams_stream_id_get_stream(
        self, stream_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> StreamDetailResponse:
        """
        Parameters
        ----------
        stream_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StreamDetailResponse
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.v1streams_stream_id_get_stream(
                stream_id="stream_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.v1streams_stream_id_get_stream(stream_id, request_options=request_options)
        return _response.data

    async def v1streams_stream_id_patch_stream(
        self,
        stream_id: str,
        *,
        name: typing.Optional[str] = OMIT,
        status: typing.Optional[StreamPatchRequestStatus] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StreamDetailResponse:
        """
        Parameters
        ----------
        stream_id : str

        name : typing.Optional[str]

        status : typing.Optional[StreamPatchRequestStatus]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StreamDetailResponse
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.v1streams_stream_id_patch_stream(
                stream_id="stream_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.v1streams_stream_id_patch_stream(
            stream_id, name=name, status=status, request_options=request_options
        )
        return _response.data

    async def control_v1usage_by_department_get_by_department(
        self,
        *,
        days: typing.Optional[int] = None,
        month: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UsageByDepartmentResponse:
        """
        Parameters
        ----------
        days : typing.Optional[int]
            Rolling window

        month : typing.Optional[str]
            Calendar month YYYY-MM; overrides `days`

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UsageByDepartmentResponse
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.control_v1usage_by_department_get_by_department()


        asyncio.run(main())
        """
        _response = await self._raw_client.control_v1usage_by_department_get_by_department(
            days=days, month=month, request_options=request_options
        )
        return _response.data

    async def control_v1usage_by_department_csv_get_by_department_csv(
        self,
        *,
        days: typing.Optional[int] = None,
        month: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        days : typing.Optional[int]
            Rolling window

        month : typing.Optional[str]
            Calendar month YYYY-MM; overrides `days`

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.control_v1usage_by_department_csv_get_by_department_csv()


        asyncio.run(main())
        """
        _response = await self._raw_client.control_v1usage_by_department_csv_get_by_department_csv(
            days=days, month=month, request_options=request_options
        )
        return _response.data

    async def control_v1usage_by_key_get_by_key(
        self,
        *,
        days: typing.Optional[int] = None,
        month: typing.Optional[str] = None,
        tag: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UsageByKeyResponse:
        """
        Parameters
        ----------
        days : typing.Optional[int]
            Rolling window

        month : typing.Optional[str]
            Calendar month YYYY-MM; overrides `days`

        tag : typing.Optional[str]
            Filter to one key tag

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UsageByKeyResponse
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.control_v1usage_by_key_get_by_key()


        asyncio.run(main())
        """
        _response = await self._raw_client.control_v1usage_by_key_get_by_key(
            days=days, month=month, tag=tag, request_options=request_options
        )
        return _response.data

    async def control_v1usage_by_key_csv_get_by_key_csv(
        self,
        *,
        days: typing.Optional[int] = None,
        month: typing.Optional[str] = None,
        tag: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        days : typing.Optional[int]
            Rolling window

        month : typing.Optional[str]
            Calendar month YYYY-MM; overrides `days`

        tag : typing.Optional[str]
            Filter to one key tag

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.control_v1usage_by_key_csv_get_by_key_csv()


        asyncio.run(main())
        """
        _response = await self._raw_client.control_v1usage_by_key_csv_get_by_key_csv(
            days=days, month=month, tag=tag, request_options=request_options
        )
        return _response.data

    async def control_v1usage_by_member_get_by_member(
        self,
        *,
        days: typing.Optional[int] = None,
        month: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UsageByMemberResponse:
        """
        Parameters
        ----------
        days : typing.Optional[int]
            Rolling window

        month : typing.Optional[str]
            Calendar month YYYY-MM; overrides `days`

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UsageByMemberResponse
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.control_v1usage_by_member_get_by_member()


        asyncio.run(main())
        """
        _response = await self._raw_client.control_v1usage_by_member_get_by_member(
            days=days, month=month, request_options=request_options
        )
        return _response.data

    async def control_v1usage_by_member_csv_get_by_member_csv(
        self,
        *,
        days: typing.Optional[int] = None,
        month: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        days : typing.Optional[int]
            Rolling window

        month : typing.Optional[str]
            Calendar month YYYY-MM; overrides `days`

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.control_v1usage_by_member_csv_get_by_member_csv()


        asyncio.run(main())
        """
        _response = await self._raw_client.control_v1usage_by_member_csv_get_by_member_csv(
            days=days, month=month, request_options=request_options
        )
        return _response.data

    async def control_v1usage_by_model_csv_get_by_model_csv(
        self,
        *,
        days: typing.Optional[int] = None,
        user_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        days : typing.Optional[int]
            Number of days to look back

        user_id : typing.Optional[str]
            Team admins: filter usage to one member

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.control_v1usage_by_model_csv_get_by_model_csv()


        asyncio.run(main())
        """
        _response = await self._raw_client.control_v1usage_by_model_csv_get_by_model_csv(
            days=days, user_id=user_id, request_options=request_options
        )
        return _response.data

    async def control_v1usage_daily_get_daily(
        self,
        *,
        days: typing.Optional[int] = None,
        user_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UsageDailyResponse:
        """
        Parameters
        ----------
        days : typing.Optional[int]
            Number of days to look back

        user_id : typing.Optional[str]
            Team admins: filter usage to one member

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UsageDailyResponse
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.control_v1usage_daily_get_daily()


        asyncio.run(main())
        """
        _response = await self._raw_client.control_v1usage_daily_get_daily(
            days=days, user_id=user_id, request_options=request_options
        )
        return _response.data

    async def control_v1usage_summary_get_summary(
        self,
        *,
        days: typing.Optional[int] = None,
        user_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UsageSummaryResponse:
        """
        Parameters
        ----------
        days : typing.Optional[int]
            Number of days to look back

        user_id : typing.Optional[str]
            Team admins: filter usage to one member

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UsageSummaryResponse
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.control_v1usage_summary_get_summary()


        asyncio.run(main())
        """
        _response = await self._raw_client.control_v1usage_summary_get_summary(
            days=days, user_id=user_id, request_options=request_options
        )
        return _response.data

    async def public_v1webhooks_stripe_stripe_webhook(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, str]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, str]
            Document created, URL follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.public_v1webhooks_stripe_stripe_webhook()


        asyncio.run(main())
        """
        _response = await self._raw_client.public_v1webhooks_stripe_stripe_webhook(request_options=request_options)
        return _response.data


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")

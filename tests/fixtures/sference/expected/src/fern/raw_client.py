

import typing
from json.decoder import JSONDecodeError

from .core.api_error import ApiError
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.http_response import AsyncHttpResponse, HttpResponse
from .core.jsonable_encoder import encode_path_param
from .core.parse_error import ParsingError
from .core.pydantic_utilities import parse_obj_as
from .core.request_options import RequestOptions
from .core.serialization import convert_and_respect_annotation_metadata
from .errors.bad_request_error import BadRequestError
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
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawFernApi:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def v1health_health(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Dict[str, str]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Dict[str, str]]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/health",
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

    def v1health_health_head(self, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[None]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/health",
            method="HEAD",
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

    def v1health_ready_ready(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Dict[str, str]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Dict[str, str]]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/health/ready",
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

    def v1health_ready_ready_head(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/health/ready",
            method="HEAD",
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

    def control_v1auth_api_keys_list_api_keys(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiKeyListResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiKeyListResponse]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "control/v1/auth/api-keys",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiKeyListResponse,
                    parse_obj_as(
                        type_=ApiKeyListResponse,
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

    def control_v1auth_api_keys_create_api_key(
        self,
        *,
        name: str,
        tag: typing.Optional[str] = OMIT,
        monthly_limit_micros: typing.Optional[int] = OMIT,
        daily_limit_micros: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiKeyCreateResponse]:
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
        HttpResponse[ApiKeyCreateResponse]
            Document created, URL follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "control/v1/auth/api-keys",
            method="POST",
            json={
                "name": name,
                "tag": tag,
                "monthly_limit_micros": monthly_limit_micros,
                "daily_limit_micros": daily_limit_micros,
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
                    ApiKeyCreateResponse,
                    parse_obj_as(
                        type_=ApiKeyCreateResponse,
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

    def control_v1auth_forgot_password_forgot_password(
        self,
        *,
        email: str,
        captcha_token: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ForgotPasswordResponse]:
        """
        Parameters
        ----------
        email : str

        captcha_token : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ForgotPasswordResponse]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "control/v1/auth/forgot-password",
            method="POST",
            json={
                "email": email,
                "captcha_token": captcha_token,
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
                    ForgotPasswordResponse,
                    parse_obj_as(
                        type_=ForgotPasswordResponse,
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

    def control_v1auth_link_oauth_link_oauth(
        self,
        *,
        provider: OAuthCompleteRequestProvider,
        id_token: typing.Optional[str] = OMIT,
        access_token: typing.Optional[str] = OMIT,
        invite_token: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[LinkOAuthResponse]:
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
        HttpResponse[LinkOAuthResponse]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "control/v1/auth/link-oauth",
            method="POST",
            json={
                "provider": provider,
                "id_token": id_token,
                "access_token": access_token,
                "invite_token": invite_token,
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
                    LinkOAuthResponse,
                    parse_obj_as(
                        type_=LinkOAuthResponse,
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

    def control_v1auth_linked_accounts_linked_accounts(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[LinkedAccountsResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[LinkedAccountsResponse]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "control/v1/auth/linked-accounts",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    LinkedAccountsResponse,
                    parse_obj_as(
                        type_=LinkedAccountsResponse,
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

    def control_v1auth_login_login(
        self,
        *,
        username: str,
        password: str,
        captcha_token: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[LoginResponse]:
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
        HttpResponse[LoginResponse]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "control/v1/auth/login",
            method="POST",
            json={
                "username": username,
                "password": password,
                "captcha_token": captcha_token,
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
                    LoginResponse,
                    parse_obj_as(
                        type_=LoginResponse,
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

    def control_v1auth_me_me(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[UserResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UserResponse]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "control/v1/auth/me",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UserResponse,
                    parse_obj_as(
                        type_=UserResponse,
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

    def control_v1auth_oauth_complete_oauth_complete(
        self,
        *,
        provider: OAuthCompleteRequestProvider,
        id_token: typing.Optional[str] = OMIT,
        access_token: typing.Optional[str] = OMIT,
        invite_token: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[LoginResponse]:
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
        HttpResponse[LoginResponse]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "control/v1/auth/oauth/complete",
            method="POST",
            json={
                "provider": provider,
                "id_token": id_token,
                "access_token": access_token,
                "invite_token": invite_token,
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
                    LoginResponse,
                    parse_obj_as(
                        type_=LoginResponse,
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

    def control_v1auth_reset_password_reset_password(
        self, *, token: str, password: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ResetPasswordResponse]:
        """
        Parameters
        ----------
        token : str

        password : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ResetPasswordResponse]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "control/v1/auth/reset-password",
            method="POST",
            json={
                "token": token,
                "password": password,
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
                    ResetPasswordResponse,
                    parse_obj_as(
                        type_=ResetPasswordResponse,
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

    def control_v1auth_api_keys_key_id_revoke_api_key(
        self, key_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        key_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"control/v1/auth/api-keys/{encode_path_param(key_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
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
    ) -> HttpResponse[SignupResponse]:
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
        HttpResponse[SignupResponse]
            Document created, URL follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "control/v1/auth/signup",
            method="POST",
            json={
                "email": email,
                "password": password,
                "captcha_token": captcha_token,
                "invite_token": invite_token,
                "team_invite_token": team_invite_token,
                "phone_number": phone_number,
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
                    SignupResponse,
                    parse_obj_as(
                        type_=SignupResponse,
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

    def control_v1auth_linked_accounts_provider_unlink_oauth(
        self, provider: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        provider : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"control/v1/auth/linked-accounts/{encode_path_param(provider)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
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

    def control_v1auth_verify_email_verify_email(
        self, *, token: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Any]:
        """
        Parameters
        ----------
        token : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Any]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "control/v1/auth/verify-email",
            method="POST",
            json={
                "token": token,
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
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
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

    def v1auth_me_me(self, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[UserResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UserResponse]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/auth/me",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UserResponse,
                    parse_obj_as(
                        type_=UserResponse,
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

    def v1oauth_device_code_device_code(
        self,
        *,
        client_id: str,
        device_label: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[DeviceCodeResponse]:
        """
        Parameters
        ----------
        client_id : str

        device_label : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DeviceCodeResponse]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/oauth/device_code",
            method="POST",
            json={
                "client_id": client_id,
                "device_label": device_label,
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
                    DeviceCodeResponse,
                    parse_obj_as(
                        type_=DeviceCodeResponse,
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

    def v1oauth_revoke_revoke(
        self, *, token: str, client_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        token : str

        client_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/oauth/revoke",
            method="POST",
            json={
                "token": token,
                "client_id": client_id,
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

    def v1oauth_token_token(
        self,
        *,
        grant_type: str,
        client_id: str,
        device_code: typing.Optional[str] = OMIT,
        refresh_token: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[DeviceTokenResponse]:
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
        HttpResponse[DeviceTokenResponse]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/oauth/token",
            method="POST",
            json={
                "grant_type": grant_type,
                "client_id": client_id,
                "device_code": device_code,
                "refresh_token": refresh_token,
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
                    DeviceTokenResponse,
                    parse_obj_as(
                        type_=DeviceTokenResponse,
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

    def v1batches_batch_id_cancel_cancel_batch(
        self, batch_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[BatchResponse]:
        """
        Parameters
        ----------
        batch_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BatchResponse]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/batches/{encode_path_param(batch_id)}/cancel",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BatchResponse,
                    parse_obj_as(
                        type_=BatchResponse,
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

    def v1batches_list_batches(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[BatchListResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BatchListResponse]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/batches",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BatchListResponse,
                    parse_obj_as(
                        type_=BatchListResponse,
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

    def v1batches_create_batch(
        self,
        *,
        requests: typing.Sequence[InferenceRequest],
        window: typing.Optional[BatchCreateRequestWindow] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[BatchResponse]:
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
        HttpResponse[BatchResponse]
            Document created, URL follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/batches",
            method="POST",
            json={
                "window": window,
                "requests": convert_and_respect_annotation_metadata(
                    object_=requests, annotation=typing.Sequence[InferenceRequest], direction="write"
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
                    BatchResponse,
                    parse_obj_as(
                        type_=BatchResponse,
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

    def v1batches_batch_id_get_batch(
        self, batch_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[BatchResponse]:
        """
        Parameters
        ----------
        batch_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BatchResponse]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/batches/{encode_path_param(batch_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BatchResponse,
                    parse_obj_as(
                        type_=BatchResponse,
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

    def v1batches_batch_id_results_get_results(
        self, batch_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[BatchResultsResponse]:
        """
        Parameters
        ----------
        batch_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BatchResultsResponse]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/batches/{encode_path_param(batch_id)}/results",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BatchResultsResponse,
                    parse_obj_as(
                        type_=BatchResultsResponse,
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

    def v1batches_batch_id_results_jsonl_get_results_jsonl(
        self, batch_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[str]:
        """
        Parameters
        ----------
        batch_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[str]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/batches/{encode_path_param(batch_id)}/results.jsonl",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    str,
                    parse_obj_as(
                        type_=str,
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

    def control_v1billing_topups_create_topup(
        self, *, nonce: str, amount_usd: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[TopupCreateResponse]:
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
        HttpResponse[TopupCreateResponse]
            Document created, URL follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "control/v1/billing/topups",
            method="POST",
            params={
                "nonce": nonce,
            },
            json={
                "amount_usd": amount_usd,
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
                    TopupCreateResponse,
                    parse_obj_as(
                        type_=TopupCreateResponse,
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

    def control_v1billing_balance_get_balance(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[BillingBalanceResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BillingBalanceResponse]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "control/v1/billing/balance",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BillingBalanceResponse,
                    parse_obj_as(
                        type_=BillingBalanceResponse,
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

    def control_v1billing_summary_get_summary(
        self, *, days: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[BillingSummaryResponse]:
        """
        Parameters
        ----------
        days : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BillingSummaryResponse]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "control/v1/billing/summary",
            method="GET",
            params={
                "days": days,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BillingSummaryResponse,
                    parse_obj_as(
                        type_=BillingSummaryResponse,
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

    def control_v1billing_transactions_get_transactions(
        self,
        *,
        limit: typing.Optional[int] = None,
        starting_after: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[LedgerListResponse]:
        """
        Parameters
        ----------
        limit : typing.Optional[int]

        starting_after : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[LedgerListResponse]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "control/v1/billing/transactions",
            method="GET",
            params={
                "limit": limit,
                "starting_after": starting_after,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    LedgerListResponse,
                    parse_obj_as(
                        type_=LedgerListResponse,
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

    def control_v1teams_me_members_list_members(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[MemberListResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[MemberListResponse]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "control/v1/teams/me/members",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    MemberListResponse,
                    parse_obj_as(
                        type_=MemberListResponse,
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

    def control_v1teams_me_members_add_member(
        self, *, email: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[TeamMemberItem]:
        """
        Parameters
        ----------
        email : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[TeamMemberItem]
            Document created, URL follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "control/v1/teams/me/members",
            method="POST",
            json={
                "email": email,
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
                    TeamMemberItem,
                    parse_obj_as(
                        type_=TeamMemberItem,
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

    def control_v1teams_me_get_me(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[TeamMeResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[TeamMeResponse]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "control/v1/teams/me",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TeamMeResponse,
                    parse_obj_as(
                        type_=TeamMeResponse,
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

    def control_v1teams_me_update_me(
        self,
        *,
        zero_data_retention_enabled: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[TeamMeResponse]:
        """
        Parameters
        ----------
        zero_data_retention_enabled : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[TeamMeResponse]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "control/v1/teams/me",
            method="PATCH",
            json={
                "zero_data_retention_enabled": zero_data_retention_enabled,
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
                    TeamMeResponse,
                    parse_obj_as(
                        type_=TeamMeResponse,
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

    def control_v1teams_me_members_user_id_remove_member(
        self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        user_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"control/v1/teams/me/members/{encode_path_param(user_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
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

    def control_v1teams_me_members_user_id_update_member(
        self,
        user_id: str,
        *,
        role: typing.Optional[MemberUpdateRequestRole] = OMIT,
        department_id: typing.Optional[str] = OMIT,
        is_department_head: typing.Optional[bool] = OMIT,
        is_active: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[MemberItem]:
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
        HttpResponse[MemberItem]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            f"control/v1/teams/me/members/{encode_path_param(user_id)}",
            method="PATCH",
            json={
                "role": role,
                "department_id": department_id,
                "is_department_head": is_department_head,
                "is_active": is_active,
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
                    MemberItem,
                    parse_obj_as(
                        type_=MemberItem,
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

    def control_v1teams_me_departments_list_departments(
        self, *, include_deleted: typing.Optional[bool] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[DepartmentListResponse]:
        """
        Parameters
        ----------
        include_deleted : typing.Optional[bool]
            Include soft-deleted departments

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DepartmentListResponse]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "control/v1/teams/me/departments",
            method="GET",
            params={
                "include_deleted": include_deleted,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DepartmentListResponse,
                    parse_obj_as(
                        type_=DepartmentListResponse,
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

    def control_v1teams_me_departments_create_department(
        self, *, name: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[DepartmentItem]:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DepartmentItem]
            Document created, URL follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "control/v1/teams/me/departments",
            method="POST",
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
                    DepartmentItem,
                    parse_obj_as(
                        type_=DepartmentItem,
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

    def control_v1teams_me_invites_list_invites(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[InviteListResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[InviteListResponse]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "control/v1/teams/me/invites",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    InviteListResponse,
                    parse_obj_as(
                        type_=InviteListResponse,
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

    def control_v1teams_me_invites_create_invite(
        self,
        *,
        email: str,
        department_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[InviteItem]:
        """
        Parameters
        ----------
        email : str

        department_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[InviteItem]
            Document created, URL follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "control/v1/teams/me/invites",
            method="POST",
            json={
                "email": email,
                "department_id": department_id,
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
                    InviteItem,
                    parse_obj_as(
                        type_=InviteItem,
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

    def control_v1teams_me_departments_department_id_delete_department(
        self, department_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        department_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"control/v1/teams/me/departments/{encode_path_param(department_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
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
    ) -> HttpResponse[DepartmentItem]:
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
        HttpResponse[DepartmentItem]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            f"control/v1/teams/me/departments/{encode_path_param(department_id)}",
            method="PATCH",
            json={
                "name": name,
                "monthly_limit_micros": monthly_limit_micros,
                "daily_limit_micros": daily_limit_micros,
                "member_default_monthly_limit_micros": member_default_monthly_limit_micros,
                "member_default_daily_limit_micros": member_default_daily_limit_micros,
                "model_allowlist": model_allowlist,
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
                    DepartmentItem,
                    parse_obj_as(
                        type_=DepartmentItem,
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

    def control_v1teams_me_audit_log_get_audit_log(
        self,
        *,
        action: typing.Optional[str] = None,
        q: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[AuditLogResponse]:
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
        HttpResponse[AuditLogResponse]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "control/v1/teams/me/audit-log",
            method="GET",
            params={
                "action": action,
                "q": q,
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AuditLogResponse,
                    parse_obj_as(
                        type_=AuditLogResponse,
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

    def control_v1teams_me_model_policy_get_model_policy(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ModelPolicyResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ModelPolicyResponse]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "control/v1/teams/me/model-policy",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ModelPolicyResponse,
                    parse_obj_as(
                        type_=ModelPolicyResponse,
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

    def control_v1teams_me_model_policy_update_model_policy(
        self,
        *,
        org_allowlist: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ModelPolicyResponse]:
        """
        Parameters
        ----------
        org_allowlist : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ModelPolicyResponse]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "control/v1/teams/me/model-policy",
            method="PUT",
            json={
                "org_allowlist": org_allowlist,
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
                    ModelPolicyResponse,
                    parse_obj_as(
                        type_=ModelPolicyResponse,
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

    def control_v1teams_me_organization_get_organization(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[OrganizationResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[OrganizationResponse]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "control/v1/teams/me/organization",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OrganizationResponse,
                    parse_obj_as(
                        type_=OrganizationResponse,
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

    def control_v1teams_me_organization_update_organization(
        self,
        *,
        name: typing.Optional[str] = OMIT,
        departments_enabled: typing.Optional[bool] = OMIT,
        zero_data_retention_enabled: typing.Optional[bool] = OMIT,
        alert_threshold_pct: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[OrganizationResponse]:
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
        HttpResponse[OrganizationResponse]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "control/v1/teams/me/organization",
            method="PATCH",
            json={
                "name": name,
                "departments_enabled": departments_enabled,
                "zero_data_retention_enabled": zero_data_retention_enabled,
                "alert_threshold_pct": alert_threshold_pct,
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
                    OrganizationResponse,
                    parse_obj_as(
                        type_=OrganizationResponse,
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

    def control_v1teams_me_spend_policy_get_spend_policy(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SpendPolicyResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SpendPolicyResponse]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "control/v1/teams/me/spend-policy",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SpendPolicyResponse,
                    parse_obj_as(
                        type_=SpendPolicyResponse,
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

    def control_v1teams_me_spend_policy_update_spend_policy(
        self,
        *,
        monthly_limit_micros: typing.Optional[int] = OMIT,
        daily_limit_micros: typing.Optional[int] = OMIT,
        member_default_monthly_limit_micros: typing.Optional[int] = OMIT,
        member_default_daily_limit_micros: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SpendPolicyResponse]:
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
        HttpResponse[SpendPolicyResponse]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "control/v1/teams/me/spend-policy",
            method="PUT",
            json={
                "monthly_limit_micros": monthly_limit_micros,
                "daily_limit_micros": daily_limit_micros,
                "member_default_monthly_limit_micros": member_default_monthly_limit_micros,
                "member_default_daily_limit_micros": member_default_daily_limit_micros,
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
                    SpendPolicyResponse,
                    parse_obj_as(
                        type_=SpendPolicyResponse,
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

    def control_v1teams_me_api_keys_list_api_keys(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[OrgApiKeyListResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[OrgApiKeyListResponse]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "control/v1/teams/me/api-keys",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OrgApiKeyListResponse,
                    parse_obj_as(
                        type_=OrgApiKeyListResponse,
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

    def control_v1teams_me_departments_department_id_restore_restore_department(
        self, department_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[DepartmentItem]:
        """
        Parameters
        ----------
        department_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DepartmentItem]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            f"control/v1/teams/me/departments/{encode_path_param(department_id)}/restore",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DepartmentItem,
                    parse_obj_as(
                        type_=DepartmentItem,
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

    def control_v1teams_me_api_keys_key_id_revoke_api_key(
        self, key_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        key_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"control/v1/teams/me/api-keys/{encode_path_param(key_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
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

    def control_v1teams_me_api_keys_key_id_update_api_key(
        self,
        key_id: str,
        *,
        name: typing.Optional[str] = OMIT,
        tag: typing.Optional[str] = OMIT,
        monthly_limit_micros: typing.Optional[int] = OMIT,
        daily_limit_micros: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[OrgApiKeyItem]:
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
        HttpResponse[OrgApiKeyItem]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            f"control/v1/teams/me/api-keys/{encode_path_param(key_id)}",
            method="PATCH",
            json={
                "name": name,
                "tag": tag,
                "monthly_limit_micros": monthly_limit_micros,
                "daily_limit_micros": daily_limit_micros,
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
                    OrgApiKeyItem,
                    parse_obj_as(
                        type_=OrgApiKeyItem,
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

    def control_v1teams_me_invites_invite_id_revoke_invite(
        self, invite_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        invite_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"control/v1/teams/me/invites/{encode_path_param(invite_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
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

    def control_v1teams_me_members_user_id_spend_policy_update_member_spend_policy(
        self,
        user_id: str,
        *,
        monthly_limit_micros: typing.Optional[int] = OMIT,
        daily_limit_micros: typing.Optional[int] = OMIT,
        model_caps: typing.Optional[typing.Sequence[MemberModelCapRequest]] = OMIT,
        model_allowlist: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[MemberItem]:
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
        HttpResponse[MemberItem]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            f"control/v1/teams/me/members/{encode_path_param(user_id)}/spend-policy",
            method="PUT",
            json={
                "monthly_limit_micros": monthly_limit_micros,
                "daily_limit_micros": daily_limit_micros,
                "model_caps": convert_and_respect_annotation_metadata(
                    object_=model_caps, annotation=typing.Sequence[MemberModelCapRequest], direction="write"
                ),
                "model_allowlist": model_allowlist,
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
                    MemberItem,
                    parse_obj_as(
                        type_=MemberItem,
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

    def control_v1teams_invites_accept_accept_invite(
        self, *, token: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[InviteAcceptResponse]:
        """
        Parameters
        ----------
        token : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[InviteAcceptResponse]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "control/v1/teams/invites/accept",
            method="POST",
            json={
                "token": token,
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
                    InviteAcceptResponse,
                    parse_obj_as(
                        type_=InviteAcceptResponse,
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

    def control_v1teams_invites_token_get_invite_preview(
        self, token: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[InvitePreviewResponse]:
        """
        Parameters
        ----------
        token : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[InvitePreviewResponse]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            f"control/v1/teams/invites/{encode_path_param(token)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    InvitePreviewResponse,
                    parse_obj_as(
                        type_=InvitePreviewResponse,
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
    ) -> HttpResponse[str]:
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
        HttpResponse[str]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "control/v1/activity/export.csv",
            method="GET",
            params={
                "limit": limit,
                "type": type,
                "status": status,
                "model": model,
                "api_key_id": api_key_id,
                "user_id": user_id,
                "tag": tag,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=_response.text)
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

    def control_v1activity_request_id_get_activity_detail(
        self, request_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ActivityItemDetail]:
        """
        Parameters
        ----------
        request_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ActivityItemDetail]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            f"control/v1/activity/{encode_path_param(request_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ActivityItemDetail,
                    parse_obj_as(
                        type_=ActivityItemDetail,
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
    ) -> HttpResponse[ActivityListResponse]:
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
        HttpResponse[ActivityListResponse]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "control/v1/activity",
            method="GET",
            params={
                "page_size": page_size,
                "cursor": cursor,
                "type": type,
                "status": status,
                "model": model,
                "created_after": created_after,
                "created_before": created_before,
                "api_key_id": api_key_id,
                "user_id": user_id,
                "tag": tag,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ActivityListResponse,
                    parse_obj_as(
                        type_=ActivityListResponse,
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

    def control_v1activity_models_list_models(
        self, *, user_id: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[str]]:
        """
        Parameters
        ----------
        user_id : typing.Optional[str]
            Team admins: filter models to one member

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[str]]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "control/v1/activity/models",
            method="GET",
            params={
                "user_id": user_id,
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
    ) -> HttpResponse[CatalogModelResponse]:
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
        HttpResponse[CatalogModelResponse]
            Document created, URL follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "control/v1/models/custom",
            method="POST",
            json={
                "model_id": model_id,
                "display_name": display_name,
                "modality": modality,
                "architecture": architecture,
                "architecture_detail": architecture_detail,
                "artifact_type": artifact_type,
                "base_model_id": base_model_id,
                "hf_repo": hf_repo,
                "hf_revision": hf_revision,
                "private_repo": private_repo,
                "hf_token": hf_token,
                "notes": notes,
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
                    CatalogModelResponse,
                    parse_obj_as(
                        type_=CatalogModelResponse,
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

    def control_v1models_custom_delete_custom_model(
        self, *, model_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        model_id : str
            Custom model id (e.g. org/name)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "control/v1/models/custom",
            method="DELETE",
            params={
                "model_id": model_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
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

    def control_v1models_catalog_get_catalog(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[CatalogListResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CatalogListResponse]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "control/v1/models/catalog",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CatalogListResponse,
                    parse_obj_as(
                        type_=CatalogListResponse,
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

    def control_v1models_request_deployment_request_model_deployment(
        self,
        *,
        model_id: str,
        display_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ModelDeploymentRequestResponse]:
        """
        Parameters
        ----------
        model_id : str

        display_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ModelDeploymentRequestResponse]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "control/v1/models/request-deployment",
            method="POST",
            json={
                "model_id": model_id,
                "display_name": display_name,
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
                    ModelDeploymentRequestResponse,
                    parse_obj_as(
                        type_=ModelDeploymentRequestResponse,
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

    def control_v1models_search_search_models(
        self,
        *,
        q: typing.Optional[str] = None,
        modality: typing.Optional[str] = None,
        status: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ModelSearchResponse]:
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
        HttpResponse[ModelSearchResponse]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "control/v1/models/search",
            method="GET",
            params={
                "q": q,
                "modality": modality,
                "status": status,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ModelSearchResponse,
                    parse_obj_as(
                        type_=ModelSearchResponse,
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

    def control_v1deployments_list_deployments(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[DeploymentListResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DeploymentListResponse]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "control/v1/deployments",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DeploymentListResponse,
                    parse_obj_as(
                        type_=DeploymentListResponse,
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
    ) -> HttpResponse[DeploymentResponse]:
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
        HttpResponse[DeploymentResponse]
            Document created, URL follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "control/v1/deployments",
            method="POST",
            json={
                "name": name,
                "model_source": model_source,
                "model_id": model_id,
                "region": region,
                "performance": performance,
                "min_replicas": min_replicas,
                "max_replicas": max_replicas,
                "notes": notes,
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
                    DeploymentResponse,
                    parse_obj_as(
                        type_=DeploymentResponse,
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

    def control_v1deployments_deployment_id_delete_deployment(
        self, deployment_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        deployment_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"control/v1/deployments/{encode_path_param(deployment_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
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

    def v1responses_response_id_get_response(
        self, response_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ResponseItem]:
        """
        Parameters
        ----------
        response_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ResponseItem]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/responses/{encode_path_param(response_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ResponseItem,
                    parse_obj_as(
                        type_=ResponseItem,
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

    def v1responses_response_id_cancel_response(
        self, response_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ResponseItem]:
        """
        Parameters
        ----------
        response_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ResponseItem]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/responses/{encode_path_param(response_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ResponseItem,
                    parse_obj_as(
                        type_=ResponseItem,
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

    def v1responses_list_responses(
        self,
        *,
        limit: typing.Optional[int] = None,
        stream_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ResponseList]:
        """
        Parameters
        ----------
        limit : typing.Optional[int]

        stream_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ResponseList]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/responses",
            method="GET",
            params={
                "limit": limit,
                "stream_id": stream_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ResponseList,
                    parse_obj_as(
                        type_=ResponseList,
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
    ) -> HttpResponse[V1ResponsesCreateResponseResponse]:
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
        HttpResponse[V1ResponsesCreateResponseResponse]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/responses",
            method="POST",
            json={
                "model": model,
                "input": convert_and_respect_annotation_metadata(
                    object_=input, annotation=ResponseCreateRequestInput, direction="write"
                ),
                "instructions": instructions,
                "tools": tools,
                "tool_choice": convert_and_respect_annotation_metadata(
                    object_=tool_choice, annotation=typing.Optional[ResponseCreateRequestToolChoice], direction="write"
                ),
                "max_output_tokens": max_output_tokens,
                "temperature": temperature,
                "top_p": top_p,
                "include_reasoning": include_reasoning,
                "enable_thinking": enable_thinking,
                "reasoning": convert_and_respect_annotation_metadata(
                    object_=reasoning, annotation=typing.Optional[ReasoningConfig], direction="write"
                ),
                "include": include,
                "background": background,
                "stream": stream,
                "text": convert_and_respect_annotation_metadata(
                    object_=text, annotation=typing.Optional[ResponseTextConfig], direction="write"
                ),
                "prompt_cache_key": prompt_cache_key,
                "service_tier": service_tier,
                "max_queue_wait_s": max_queue_wait_s,
                "metadata": convert_and_respect_annotation_metadata(
                    object_=metadata, annotation=ResponseMetadata, direction="write"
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
                    V1ResponsesCreateResponseResponse,
                    parse_obj_as(
                        type_=V1ResponsesCreateResponseResponse,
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

    def v1responses_events_list_response_events(
        self,
        *,
        stream_id: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        starting_after: typing.Optional[str] = None,
        ending_before: typing.Optional[str] = None,
        wait_ms: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[StreamEventListResponse]:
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
        HttpResponse[StreamEventListResponse]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/responses/events",
            method="GET",
            params={
                "stream_id": stream_id,
                "limit": limit,
                "starting_after": starting_after,
                "ending_before": ending_before,
                "wait_ms": wait_ms,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    StreamEventListResponse,
                    parse_obj_as(
                        type_=StreamEventListResponse,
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
    ) -> HttpResponse[V1ChatCompletionsCreateChatCompletionResponse]:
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
        HttpResponse[V1ChatCompletionsCreateChatCompletionResponse]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/chat/completions",
            method="POST",
            json={
                "model": model,
                "messages": convert_and_respect_annotation_metadata(
                    object_=messages, annotation=typing.Sequence[ChatMessage], direction="write"
                ),
                "temperature": temperature,
                "top_p": top_p,
                "presence_penalty": presence_penalty,
                "frequency_penalty": frequency_penalty,
                "max_tokens": max_tokens,
                "max_completion_tokens": max_completion_tokens,
                "top_k": top_k,
                "min_p": min_p,
                "repetition_penalty": repetition_penalty,
                "stop": convert_and_respect_annotation_metadata(
                    object_=stop, annotation=typing.Optional[ChatCompletionCreateRequestStop], direction="write"
                ),
                "seed": seed,
                "stream": stream,
                "stream_options": convert_and_respect_annotation_metadata(
                    object_=stream_options, annotation=typing.Optional[StreamOptions], direction="write"
                ),
                "tools": tools,
                "tool_choice": convert_and_respect_annotation_metadata(
                    object_=tool_choice,
                    annotation=typing.Optional[ChatCompletionCreateRequestToolChoice],
                    direction="write",
                ),
                "response_format": response_format,
                "reasoning_effort": convert_and_respect_annotation_metadata(
                    object_=reasoning_effort,
                    annotation=typing.Optional[ChatCompletionCreateRequestReasoningEffort],
                    direction="write",
                ),
                "enable_thinking": enable_thinking,
                "prompt_cache_key": prompt_cache_key,
                "service_tier": service_tier,
                "max_queue_wait_s": max_queue_wait_s,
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
                    V1ChatCompletionsCreateChatCompletionResponse,
                    parse_obj_as(
                        type_=V1ChatCompletionsCreateChatCompletionResponse,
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

    def v1embeddings_create_embedding(
        self,
        *,
        model: str,
        input: CreateEmbeddingRequestInput,
        encoding_format: typing.Optional[CreateEmbeddingRequestEncodingFormat] = OMIT,
        dimensions: typing.Optional[int] = OMIT,
        user: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.Dict[str, typing.Any]]:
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
        HttpResponse[typing.Dict[str, typing.Any]]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/embeddings",
            method="POST",
            json={
                "model": model,
                "input": convert_and_respect_annotation_metadata(
                    object_=input, annotation=CreateEmbeddingRequestInput, direction="write"
                ),
                "encoding_format": encoding_format,
                "dimensions": dimensions,
                "user": user,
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
                    typing.Dict[str, typing.Any],
                    parse_obj_as(
                        type_=typing.Dict[str, typing.Any],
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
    ) -> HttpResponse[V1MessagesCreateMessageResponse]:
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
        HttpResponse[V1MessagesCreateMessageResponse]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/messages",
            method="POST",
            params={
                "beta": beta,
            },
            json={
                "model": model,
                "max_tokens": max_tokens,
                "messages": convert_and_respect_annotation_metadata(
                    object_=messages, annotation=typing.Sequence[AnthropicMessage], direction="write"
                ),
                "system": convert_and_respect_annotation_metadata(
                    object_=system, annotation=typing.Optional[AnthropicMessagesCreateRequestSystem], direction="write"
                ),
                "stop_sequences": stop_sequences,
                "stream": stream,
                "temperature": temperature,
                "top_p": top_p,
                "top_k": top_k,
                "tools": tools,
                "tool_choice": convert_and_respect_annotation_metadata(
                    object_=tool_choice,
                    annotation=typing.Optional[AnthropicMessagesCreateRequestToolChoice],
                    direction="write",
                ),
                "thinking": thinking,
                "enable_thinking": enable_thinking,
                "max_queue_wait_s": max_queue_wait_s,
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
                    V1MessagesCreateMessageResponse,
                    parse_obj_as(
                        type_=V1MessagesCreateMessageResponse,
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

    def v1models_list_models(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[V1ModelsListModelsResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[V1ModelsListModelsResponse]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/models",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    V1ModelsListModelsResponse,
                    parse_obj_as(
                        type_=V1ModelsListModelsResponse,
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

    def v1streams_list_streams(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[StreamListResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[StreamListResponse]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/streams",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    StreamListResponse,
                    parse_obj_as(
                        type_=StreamListResponse,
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

    def v1streams_create_stream(
        self,
        *,
        name: str,
        window: typing.Optional[StreamCreateRequestWindow] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[StreamDetailResponse]:
        """
        Parameters
        ----------
        name : str

        window : typing.Optional[StreamCreateRequestWindow]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[StreamDetailResponse]
            Document created, URL follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/streams",
            method="POST",
            json={
                "name": name,
                "window": window,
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
                    StreamDetailResponse,
                    parse_obj_as(
                        type_=StreamDetailResponse,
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

    def v1streams_stream_id_get_stream(
        self, stream_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[StreamDetailResponse]:
        """
        Parameters
        ----------
        stream_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[StreamDetailResponse]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/streams/{encode_path_param(stream_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    StreamDetailResponse,
                    parse_obj_as(
                        type_=StreamDetailResponse,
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

    def v1streams_stream_id_patch_stream(
        self,
        stream_id: str,
        *,
        name: typing.Optional[str] = OMIT,
        status: typing.Optional[StreamPatchRequestStatus] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[StreamDetailResponse]:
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
        HttpResponse[StreamDetailResponse]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/streams/{encode_path_param(stream_id)}",
            method="PATCH",
            json={
                "name": name,
                "status": status,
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
                    StreamDetailResponse,
                    parse_obj_as(
                        type_=StreamDetailResponse,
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

    def control_v1usage_by_department_get_by_department(
        self,
        *,
        days: typing.Optional[int] = None,
        month: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[UsageByDepartmentResponse]:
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
        HttpResponse[UsageByDepartmentResponse]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "control/v1/usage/by-department",
            method="GET",
            params={
                "days": days,
                "month": month,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UsageByDepartmentResponse,
                    parse_obj_as(
                        type_=UsageByDepartmentResponse,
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

    def control_v1usage_by_department_csv_get_by_department_csv(
        self,
        *,
        days: typing.Optional[int] = None,
        month: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[str]:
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
        HttpResponse[str]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "control/v1/usage/by-department.csv",
            method="GET",
            params={
                "days": days,
                "month": month,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=_response.text)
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

    def control_v1usage_by_key_get_by_key(
        self,
        *,
        days: typing.Optional[int] = None,
        month: typing.Optional[str] = None,
        tag: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[UsageByKeyResponse]:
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
        HttpResponse[UsageByKeyResponse]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "control/v1/usage/by-key",
            method="GET",
            params={
                "days": days,
                "month": month,
                "tag": tag,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UsageByKeyResponse,
                    parse_obj_as(
                        type_=UsageByKeyResponse,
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

    def control_v1usage_by_key_csv_get_by_key_csv(
        self,
        *,
        days: typing.Optional[int] = None,
        month: typing.Optional[str] = None,
        tag: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[str]:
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
        HttpResponse[str]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "control/v1/usage/by-key.csv",
            method="GET",
            params={
                "days": days,
                "month": month,
                "tag": tag,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=_response.text)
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

    def control_v1usage_by_member_get_by_member(
        self,
        *,
        days: typing.Optional[int] = None,
        month: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[UsageByMemberResponse]:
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
        HttpResponse[UsageByMemberResponse]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "control/v1/usage/by-member",
            method="GET",
            params={
                "days": days,
                "month": month,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UsageByMemberResponse,
                    parse_obj_as(
                        type_=UsageByMemberResponse,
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

    def control_v1usage_by_member_csv_get_by_member_csv(
        self,
        *,
        days: typing.Optional[int] = None,
        month: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[str]:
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
        HttpResponse[str]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "control/v1/usage/by-member.csv",
            method="GET",
            params={
                "days": days,
                "month": month,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=_response.text)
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

    def control_v1usage_by_model_csv_get_by_model_csv(
        self,
        *,
        days: typing.Optional[int] = None,
        user_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[str]:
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
        HttpResponse[str]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "control/v1/usage/by-model.csv",
            method="GET",
            params={
                "days": days,
                "user_id": user_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=_response.text)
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

    def control_v1usage_daily_get_daily(
        self,
        *,
        days: typing.Optional[int] = None,
        user_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[UsageDailyResponse]:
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
        HttpResponse[UsageDailyResponse]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "control/v1/usage/daily",
            method="GET",
            params={
                "days": days,
                "user_id": user_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UsageDailyResponse,
                    parse_obj_as(
                        type_=UsageDailyResponse,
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

    def control_v1usage_summary_get_summary(
        self,
        *,
        days: typing.Optional[int] = None,
        user_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[UsageSummaryResponse]:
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
        HttpResponse[UsageSummaryResponse]
            Request fulfilled, document follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "control/v1/usage/summary",
            method="GET",
            params={
                "days": days,
                "user_id": user_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UsageSummaryResponse,
                    parse_obj_as(
                        type_=UsageSummaryResponse,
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

    def public_v1webhooks_stripe_stripe_webhook(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Dict[str, str]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Dict[str, str]]
            Document created, URL follows
        """
        _response = self._client_wrapper.httpx_client.request(
            "public/v1/webhooks/stripe",
            method="POST",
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


class AsyncRawFernApi:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def v1health_health(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Dict[str, str]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Dict[str, str]]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/health",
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

    async def v1health_health_head(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/health",
            method="HEAD",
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

    async def v1health_ready_ready(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Dict[str, str]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Dict[str, str]]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/health/ready",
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

    async def v1health_ready_ready_head(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/health/ready",
            method="HEAD",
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

    async def control_v1auth_api_keys_list_api_keys(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiKeyListResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiKeyListResponse]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "control/v1/auth/api-keys",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiKeyListResponse,
                    parse_obj_as(
                        type_=ApiKeyListResponse,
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

    async def control_v1auth_api_keys_create_api_key(
        self,
        *,
        name: str,
        tag: typing.Optional[str] = OMIT,
        monthly_limit_micros: typing.Optional[int] = OMIT,
        daily_limit_micros: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiKeyCreateResponse]:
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
        AsyncHttpResponse[ApiKeyCreateResponse]
            Document created, URL follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "control/v1/auth/api-keys",
            method="POST",
            json={
                "name": name,
                "tag": tag,
                "monthly_limit_micros": monthly_limit_micros,
                "daily_limit_micros": daily_limit_micros,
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
                    ApiKeyCreateResponse,
                    parse_obj_as(
                        type_=ApiKeyCreateResponse,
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

    async def control_v1auth_forgot_password_forgot_password(
        self,
        *,
        email: str,
        captcha_token: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ForgotPasswordResponse]:
        """
        Parameters
        ----------
        email : str

        captcha_token : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ForgotPasswordResponse]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "control/v1/auth/forgot-password",
            method="POST",
            json={
                "email": email,
                "captcha_token": captcha_token,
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
                    ForgotPasswordResponse,
                    parse_obj_as(
                        type_=ForgotPasswordResponse,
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

    async def control_v1auth_link_oauth_link_oauth(
        self,
        *,
        provider: OAuthCompleteRequestProvider,
        id_token: typing.Optional[str] = OMIT,
        access_token: typing.Optional[str] = OMIT,
        invite_token: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[LinkOAuthResponse]:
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
        AsyncHttpResponse[LinkOAuthResponse]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "control/v1/auth/link-oauth",
            method="POST",
            json={
                "provider": provider,
                "id_token": id_token,
                "access_token": access_token,
                "invite_token": invite_token,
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
                    LinkOAuthResponse,
                    parse_obj_as(
                        type_=LinkOAuthResponse,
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

    async def control_v1auth_linked_accounts_linked_accounts(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[LinkedAccountsResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[LinkedAccountsResponse]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "control/v1/auth/linked-accounts",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    LinkedAccountsResponse,
                    parse_obj_as(
                        type_=LinkedAccountsResponse,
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

    async def control_v1auth_login_login(
        self,
        *,
        username: str,
        password: str,
        captcha_token: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[LoginResponse]:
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
        AsyncHttpResponse[LoginResponse]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "control/v1/auth/login",
            method="POST",
            json={
                "username": username,
                "password": password,
                "captcha_token": captcha_token,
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
                    LoginResponse,
                    parse_obj_as(
                        type_=LoginResponse,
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

    async def control_v1auth_me_me(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[UserResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UserResponse]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "control/v1/auth/me",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UserResponse,
                    parse_obj_as(
                        type_=UserResponse,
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

    async def control_v1auth_oauth_complete_oauth_complete(
        self,
        *,
        provider: OAuthCompleteRequestProvider,
        id_token: typing.Optional[str] = OMIT,
        access_token: typing.Optional[str] = OMIT,
        invite_token: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[LoginResponse]:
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
        AsyncHttpResponse[LoginResponse]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "control/v1/auth/oauth/complete",
            method="POST",
            json={
                "provider": provider,
                "id_token": id_token,
                "access_token": access_token,
                "invite_token": invite_token,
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
                    LoginResponse,
                    parse_obj_as(
                        type_=LoginResponse,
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

    async def control_v1auth_reset_password_reset_password(
        self, *, token: str, password: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ResetPasswordResponse]:
        """
        Parameters
        ----------
        token : str

        password : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ResetPasswordResponse]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "control/v1/auth/reset-password",
            method="POST",
            json={
                "token": token,
                "password": password,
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
                    ResetPasswordResponse,
                    parse_obj_as(
                        type_=ResetPasswordResponse,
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

    async def control_v1auth_api_keys_key_id_revoke_api_key(
        self, key_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        key_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"control/v1/auth/api-keys/{encode_path_param(key_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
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
    ) -> AsyncHttpResponse[SignupResponse]:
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
        AsyncHttpResponse[SignupResponse]
            Document created, URL follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "control/v1/auth/signup",
            method="POST",
            json={
                "email": email,
                "password": password,
                "captcha_token": captcha_token,
                "invite_token": invite_token,
                "team_invite_token": team_invite_token,
                "phone_number": phone_number,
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
                    SignupResponse,
                    parse_obj_as(
                        type_=SignupResponse,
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

    async def control_v1auth_linked_accounts_provider_unlink_oauth(
        self, provider: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        provider : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"control/v1/auth/linked-accounts/{encode_path_param(provider)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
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

    async def control_v1auth_verify_email_verify_email(
        self, *, token: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Any]:
        """
        Parameters
        ----------
        token : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Any]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "control/v1/auth/verify-email",
            method="POST",
            json={
                "token": token,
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
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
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

    async def v1auth_me_me(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[UserResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UserResponse]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/auth/me",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UserResponse,
                    parse_obj_as(
                        type_=UserResponse,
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

    async def v1oauth_device_code_device_code(
        self,
        *,
        client_id: str,
        device_label: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[DeviceCodeResponse]:
        """
        Parameters
        ----------
        client_id : str

        device_label : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DeviceCodeResponse]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/oauth/device_code",
            method="POST",
            json={
                "client_id": client_id,
                "device_label": device_label,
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
                    DeviceCodeResponse,
                    parse_obj_as(
                        type_=DeviceCodeResponse,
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

    async def v1oauth_revoke_revoke(
        self, *, token: str, client_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        token : str

        client_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/oauth/revoke",
            method="POST",
            json={
                "token": token,
                "client_id": client_id,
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

    async def v1oauth_token_token(
        self,
        *,
        grant_type: str,
        client_id: str,
        device_code: typing.Optional[str] = OMIT,
        refresh_token: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[DeviceTokenResponse]:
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
        AsyncHttpResponse[DeviceTokenResponse]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/oauth/token",
            method="POST",
            json={
                "grant_type": grant_type,
                "client_id": client_id,
                "device_code": device_code,
                "refresh_token": refresh_token,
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
                    DeviceTokenResponse,
                    parse_obj_as(
                        type_=DeviceTokenResponse,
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

    async def v1batches_batch_id_cancel_cancel_batch(
        self, batch_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[BatchResponse]:
        """
        Parameters
        ----------
        batch_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BatchResponse]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/batches/{encode_path_param(batch_id)}/cancel",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BatchResponse,
                    parse_obj_as(
                        type_=BatchResponse,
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

    async def v1batches_list_batches(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[BatchListResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BatchListResponse]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/batches",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BatchListResponse,
                    parse_obj_as(
                        type_=BatchListResponse,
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

    async def v1batches_create_batch(
        self,
        *,
        requests: typing.Sequence[InferenceRequest],
        window: typing.Optional[BatchCreateRequestWindow] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[BatchResponse]:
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
        AsyncHttpResponse[BatchResponse]
            Document created, URL follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/batches",
            method="POST",
            json={
                "window": window,
                "requests": convert_and_respect_annotation_metadata(
                    object_=requests, annotation=typing.Sequence[InferenceRequest], direction="write"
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
                    BatchResponse,
                    parse_obj_as(
                        type_=BatchResponse,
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

    async def v1batches_batch_id_get_batch(
        self, batch_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[BatchResponse]:
        """
        Parameters
        ----------
        batch_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BatchResponse]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/batches/{encode_path_param(batch_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BatchResponse,
                    parse_obj_as(
                        type_=BatchResponse,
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

    async def v1batches_batch_id_results_get_results(
        self, batch_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[BatchResultsResponse]:
        """
        Parameters
        ----------
        batch_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BatchResultsResponse]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/batches/{encode_path_param(batch_id)}/results",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BatchResultsResponse,
                    parse_obj_as(
                        type_=BatchResultsResponse,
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

    async def v1batches_batch_id_results_jsonl_get_results_jsonl(
        self, batch_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[str]:
        """
        Parameters
        ----------
        batch_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[str]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/batches/{encode_path_param(batch_id)}/results.jsonl",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    str,
                    parse_obj_as(
                        type_=str,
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

    async def control_v1billing_topups_create_topup(
        self, *, nonce: str, amount_usd: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[TopupCreateResponse]:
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
        AsyncHttpResponse[TopupCreateResponse]
            Document created, URL follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "control/v1/billing/topups",
            method="POST",
            params={
                "nonce": nonce,
            },
            json={
                "amount_usd": amount_usd,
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
                    TopupCreateResponse,
                    parse_obj_as(
                        type_=TopupCreateResponse,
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

    async def control_v1billing_balance_get_balance(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[BillingBalanceResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BillingBalanceResponse]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "control/v1/billing/balance",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BillingBalanceResponse,
                    parse_obj_as(
                        type_=BillingBalanceResponse,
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

    async def control_v1billing_summary_get_summary(
        self, *, days: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[BillingSummaryResponse]:
        """
        Parameters
        ----------
        days : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BillingSummaryResponse]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "control/v1/billing/summary",
            method="GET",
            params={
                "days": days,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BillingSummaryResponse,
                    parse_obj_as(
                        type_=BillingSummaryResponse,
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

    async def control_v1billing_transactions_get_transactions(
        self,
        *,
        limit: typing.Optional[int] = None,
        starting_after: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[LedgerListResponse]:
        """
        Parameters
        ----------
        limit : typing.Optional[int]

        starting_after : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[LedgerListResponse]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "control/v1/billing/transactions",
            method="GET",
            params={
                "limit": limit,
                "starting_after": starting_after,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    LedgerListResponse,
                    parse_obj_as(
                        type_=LedgerListResponse,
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

    async def control_v1teams_me_members_list_members(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[MemberListResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[MemberListResponse]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "control/v1/teams/me/members",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    MemberListResponse,
                    parse_obj_as(
                        type_=MemberListResponse,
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

    async def control_v1teams_me_members_add_member(
        self, *, email: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[TeamMemberItem]:
        """
        Parameters
        ----------
        email : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[TeamMemberItem]
            Document created, URL follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "control/v1/teams/me/members",
            method="POST",
            json={
                "email": email,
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
                    TeamMemberItem,
                    parse_obj_as(
                        type_=TeamMemberItem,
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

    async def control_v1teams_me_get_me(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[TeamMeResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[TeamMeResponse]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "control/v1/teams/me",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TeamMeResponse,
                    parse_obj_as(
                        type_=TeamMeResponse,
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

    async def control_v1teams_me_update_me(
        self,
        *,
        zero_data_retention_enabled: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[TeamMeResponse]:
        """
        Parameters
        ----------
        zero_data_retention_enabled : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[TeamMeResponse]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "control/v1/teams/me",
            method="PATCH",
            json={
                "zero_data_retention_enabled": zero_data_retention_enabled,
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
                    TeamMeResponse,
                    parse_obj_as(
                        type_=TeamMeResponse,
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

    async def control_v1teams_me_members_user_id_remove_member(
        self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        user_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"control/v1/teams/me/members/{encode_path_param(user_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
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

    async def control_v1teams_me_members_user_id_update_member(
        self,
        user_id: str,
        *,
        role: typing.Optional[MemberUpdateRequestRole] = OMIT,
        department_id: typing.Optional[str] = OMIT,
        is_department_head: typing.Optional[bool] = OMIT,
        is_active: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[MemberItem]:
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
        AsyncHttpResponse[MemberItem]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"control/v1/teams/me/members/{encode_path_param(user_id)}",
            method="PATCH",
            json={
                "role": role,
                "department_id": department_id,
                "is_department_head": is_department_head,
                "is_active": is_active,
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
                    MemberItem,
                    parse_obj_as(
                        type_=MemberItem,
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

    async def control_v1teams_me_departments_list_departments(
        self, *, include_deleted: typing.Optional[bool] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[DepartmentListResponse]:
        """
        Parameters
        ----------
        include_deleted : typing.Optional[bool]
            Include soft-deleted departments

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DepartmentListResponse]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "control/v1/teams/me/departments",
            method="GET",
            params={
                "include_deleted": include_deleted,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DepartmentListResponse,
                    parse_obj_as(
                        type_=DepartmentListResponse,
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

    async def control_v1teams_me_departments_create_department(
        self, *, name: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[DepartmentItem]:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DepartmentItem]
            Document created, URL follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "control/v1/teams/me/departments",
            method="POST",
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
                    DepartmentItem,
                    parse_obj_as(
                        type_=DepartmentItem,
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

    async def control_v1teams_me_invites_list_invites(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[InviteListResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[InviteListResponse]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "control/v1/teams/me/invites",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    InviteListResponse,
                    parse_obj_as(
                        type_=InviteListResponse,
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

    async def control_v1teams_me_invites_create_invite(
        self,
        *,
        email: str,
        department_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[InviteItem]:
        """
        Parameters
        ----------
        email : str

        department_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[InviteItem]
            Document created, URL follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "control/v1/teams/me/invites",
            method="POST",
            json={
                "email": email,
                "department_id": department_id,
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
                    InviteItem,
                    parse_obj_as(
                        type_=InviteItem,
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

    async def control_v1teams_me_departments_department_id_delete_department(
        self, department_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        department_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"control/v1/teams/me/departments/{encode_path_param(department_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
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
    ) -> AsyncHttpResponse[DepartmentItem]:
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
        AsyncHttpResponse[DepartmentItem]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"control/v1/teams/me/departments/{encode_path_param(department_id)}",
            method="PATCH",
            json={
                "name": name,
                "monthly_limit_micros": monthly_limit_micros,
                "daily_limit_micros": daily_limit_micros,
                "member_default_monthly_limit_micros": member_default_monthly_limit_micros,
                "member_default_daily_limit_micros": member_default_daily_limit_micros,
                "model_allowlist": model_allowlist,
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
                    DepartmentItem,
                    parse_obj_as(
                        type_=DepartmentItem,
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

    async def control_v1teams_me_audit_log_get_audit_log(
        self,
        *,
        action: typing.Optional[str] = None,
        q: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[AuditLogResponse]:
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
        AsyncHttpResponse[AuditLogResponse]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "control/v1/teams/me/audit-log",
            method="GET",
            params={
                "action": action,
                "q": q,
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AuditLogResponse,
                    parse_obj_as(
                        type_=AuditLogResponse,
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

    async def control_v1teams_me_model_policy_get_model_policy(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ModelPolicyResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ModelPolicyResponse]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "control/v1/teams/me/model-policy",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ModelPolicyResponse,
                    parse_obj_as(
                        type_=ModelPolicyResponse,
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

    async def control_v1teams_me_model_policy_update_model_policy(
        self,
        *,
        org_allowlist: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ModelPolicyResponse]:
        """
        Parameters
        ----------
        org_allowlist : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ModelPolicyResponse]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "control/v1/teams/me/model-policy",
            method="PUT",
            json={
                "org_allowlist": org_allowlist,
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
                    ModelPolicyResponse,
                    parse_obj_as(
                        type_=ModelPolicyResponse,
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

    async def control_v1teams_me_organization_get_organization(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[OrganizationResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[OrganizationResponse]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "control/v1/teams/me/organization",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OrganizationResponse,
                    parse_obj_as(
                        type_=OrganizationResponse,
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

    async def control_v1teams_me_organization_update_organization(
        self,
        *,
        name: typing.Optional[str] = OMIT,
        departments_enabled: typing.Optional[bool] = OMIT,
        zero_data_retention_enabled: typing.Optional[bool] = OMIT,
        alert_threshold_pct: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[OrganizationResponse]:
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
        AsyncHttpResponse[OrganizationResponse]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "control/v1/teams/me/organization",
            method="PATCH",
            json={
                "name": name,
                "departments_enabled": departments_enabled,
                "zero_data_retention_enabled": zero_data_retention_enabled,
                "alert_threshold_pct": alert_threshold_pct,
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
                    OrganizationResponse,
                    parse_obj_as(
                        type_=OrganizationResponse,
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

    async def control_v1teams_me_spend_policy_get_spend_policy(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SpendPolicyResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SpendPolicyResponse]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "control/v1/teams/me/spend-policy",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SpendPolicyResponse,
                    parse_obj_as(
                        type_=SpendPolicyResponse,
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

    async def control_v1teams_me_spend_policy_update_spend_policy(
        self,
        *,
        monthly_limit_micros: typing.Optional[int] = OMIT,
        daily_limit_micros: typing.Optional[int] = OMIT,
        member_default_monthly_limit_micros: typing.Optional[int] = OMIT,
        member_default_daily_limit_micros: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SpendPolicyResponse]:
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
        AsyncHttpResponse[SpendPolicyResponse]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "control/v1/teams/me/spend-policy",
            method="PUT",
            json={
                "monthly_limit_micros": monthly_limit_micros,
                "daily_limit_micros": daily_limit_micros,
                "member_default_monthly_limit_micros": member_default_monthly_limit_micros,
                "member_default_daily_limit_micros": member_default_daily_limit_micros,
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
                    SpendPolicyResponse,
                    parse_obj_as(
                        type_=SpendPolicyResponse,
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

    async def control_v1teams_me_api_keys_list_api_keys(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[OrgApiKeyListResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[OrgApiKeyListResponse]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "control/v1/teams/me/api-keys",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OrgApiKeyListResponse,
                    parse_obj_as(
                        type_=OrgApiKeyListResponse,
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

    async def control_v1teams_me_departments_department_id_restore_restore_department(
        self, department_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[DepartmentItem]:
        """
        Parameters
        ----------
        department_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DepartmentItem]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"control/v1/teams/me/departments/{encode_path_param(department_id)}/restore",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DepartmentItem,
                    parse_obj_as(
                        type_=DepartmentItem,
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

    async def control_v1teams_me_api_keys_key_id_revoke_api_key(
        self, key_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        key_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"control/v1/teams/me/api-keys/{encode_path_param(key_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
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

    async def control_v1teams_me_api_keys_key_id_update_api_key(
        self,
        key_id: str,
        *,
        name: typing.Optional[str] = OMIT,
        tag: typing.Optional[str] = OMIT,
        monthly_limit_micros: typing.Optional[int] = OMIT,
        daily_limit_micros: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[OrgApiKeyItem]:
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
        AsyncHttpResponse[OrgApiKeyItem]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"control/v1/teams/me/api-keys/{encode_path_param(key_id)}",
            method="PATCH",
            json={
                "name": name,
                "tag": tag,
                "monthly_limit_micros": monthly_limit_micros,
                "daily_limit_micros": daily_limit_micros,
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
                    OrgApiKeyItem,
                    parse_obj_as(
                        type_=OrgApiKeyItem,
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

    async def control_v1teams_me_invites_invite_id_revoke_invite(
        self, invite_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        invite_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"control/v1/teams/me/invites/{encode_path_param(invite_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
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

    async def control_v1teams_me_members_user_id_spend_policy_update_member_spend_policy(
        self,
        user_id: str,
        *,
        monthly_limit_micros: typing.Optional[int] = OMIT,
        daily_limit_micros: typing.Optional[int] = OMIT,
        model_caps: typing.Optional[typing.Sequence[MemberModelCapRequest]] = OMIT,
        model_allowlist: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[MemberItem]:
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
        AsyncHttpResponse[MemberItem]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"control/v1/teams/me/members/{encode_path_param(user_id)}/spend-policy",
            method="PUT",
            json={
                "monthly_limit_micros": monthly_limit_micros,
                "daily_limit_micros": daily_limit_micros,
                "model_caps": convert_and_respect_annotation_metadata(
                    object_=model_caps, annotation=typing.Sequence[MemberModelCapRequest], direction="write"
                ),
                "model_allowlist": model_allowlist,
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
                    MemberItem,
                    parse_obj_as(
                        type_=MemberItem,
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

    async def control_v1teams_invites_accept_accept_invite(
        self, *, token: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[InviteAcceptResponse]:
        """
        Parameters
        ----------
        token : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[InviteAcceptResponse]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "control/v1/teams/invites/accept",
            method="POST",
            json={
                "token": token,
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
                    InviteAcceptResponse,
                    parse_obj_as(
                        type_=InviteAcceptResponse,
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

    async def control_v1teams_invites_token_get_invite_preview(
        self, token: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[InvitePreviewResponse]:
        """
        Parameters
        ----------
        token : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[InvitePreviewResponse]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"control/v1/teams/invites/{encode_path_param(token)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    InvitePreviewResponse,
                    parse_obj_as(
                        type_=InvitePreviewResponse,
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
    ) -> AsyncHttpResponse[str]:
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
        AsyncHttpResponse[str]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "control/v1/activity/export.csv",
            method="GET",
            params={
                "limit": limit,
                "type": type,
                "status": status,
                "model": model,
                "api_key_id": api_key_id,
                "user_id": user_id,
                "tag": tag,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=_response.text)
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

    async def control_v1activity_request_id_get_activity_detail(
        self, request_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ActivityItemDetail]:
        """
        Parameters
        ----------
        request_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ActivityItemDetail]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"control/v1/activity/{encode_path_param(request_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ActivityItemDetail,
                    parse_obj_as(
                        type_=ActivityItemDetail,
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
    ) -> AsyncHttpResponse[ActivityListResponse]:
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
        AsyncHttpResponse[ActivityListResponse]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "control/v1/activity",
            method="GET",
            params={
                "page_size": page_size,
                "cursor": cursor,
                "type": type,
                "status": status,
                "model": model,
                "created_after": created_after,
                "created_before": created_before,
                "api_key_id": api_key_id,
                "user_id": user_id,
                "tag": tag,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ActivityListResponse,
                    parse_obj_as(
                        type_=ActivityListResponse,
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

    async def control_v1activity_models_list_models(
        self, *, user_id: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[str]]:
        """
        Parameters
        ----------
        user_id : typing.Optional[str]
            Team admins: filter models to one member

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[str]]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "control/v1/activity/models",
            method="GET",
            params={
                "user_id": user_id,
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
    ) -> AsyncHttpResponse[CatalogModelResponse]:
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
        AsyncHttpResponse[CatalogModelResponse]
            Document created, URL follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "control/v1/models/custom",
            method="POST",
            json={
                "model_id": model_id,
                "display_name": display_name,
                "modality": modality,
                "architecture": architecture,
                "architecture_detail": architecture_detail,
                "artifact_type": artifact_type,
                "base_model_id": base_model_id,
                "hf_repo": hf_repo,
                "hf_revision": hf_revision,
                "private_repo": private_repo,
                "hf_token": hf_token,
                "notes": notes,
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
                    CatalogModelResponse,
                    parse_obj_as(
                        type_=CatalogModelResponse,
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

    async def control_v1models_custom_delete_custom_model(
        self, *, model_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        model_id : str
            Custom model id (e.g. org/name)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "control/v1/models/custom",
            method="DELETE",
            params={
                "model_id": model_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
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

    async def control_v1models_catalog_get_catalog(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[CatalogListResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CatalogListResponse]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "control/v1/models/catalog",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CatalogListResponse,
                    parse_obj_as(
                        type_=CatalogListResponse,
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

    async def control_v1models_request_deployment_request_model_deployment(
        self,
        *,
        model_id: str,
        display_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ModelDeploymentRequestResponse]:
        """
        Parameters
        ----------
        model_id : str

        display_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ModelDeploymentRequestResponse]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "control/v1/models/request-deployment",
            method="POST",
            json={
                "model_id": model_id,
                "display_name": display_name,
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
                    ModelDeploymentRequestResponse,
                    parse_obj_as(
                        type_=ModelDeploymentRequestResponse,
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

    async def control_v1models_search_search_models(
        self,
        *,
        q: typing.Optional[str] = None,
        modality: typing.Optional[str] = None,
        status: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ModelSearchResponse]:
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
        AsyncHttpResponse[ModelSearchResponse]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "control/v1/models/search",
            method="GET",
            params={
                "q": q,
                "modality": modality,
                "status": status,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ModelSearchResponse,
                    parse_obj_as(
                        type_=ModelSearchResponse,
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

    async def control_v1deployments_list_deployments(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[DeploymentListResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DeploymentListResponse]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "control/v1/deployments",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DeploymentListResponse,
                    parse_obj_as(
                        type_=DeploymentListResponse,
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
    ) -> AsyncHttpResponse[DeploymentResponse]:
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
        AsyncHttpResponse[DeploymentResponse]
            Document created, URL follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "control/v1/deployments",
            method="POST",
            json={
                "name": name,
                "model_source": model_source,
                "model_id": model_id,
                "region": region,
                "performance": performance,
                "min_replicas": min_replicas,
                "max_replicas": max_replicas,
                "notes": notes,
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
                    DeploymentResponse,
                    parse_obj_as(
                        type_=DeploymentResponse,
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

    async def control_v1deployments_deployment_id_delete_deployment(
        self, deployment_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        deployment_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"control/v1/deployments/{encode_path_param(deployment_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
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

    async def v1responses_response_id_get_response(
        self, response_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ResponseItem]:
        """
        Parameters
        ----------
        response_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ResponseItem]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/responses/{encode_path_param(response_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ResponseItem,
                    parse_obj_as(
                        type_=ResponseItem,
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

    async def v1responses_response_id_cancel_response(
        self, response_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ResponseItem]:
        """
        Parameters
        ----------
        response_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ResponseItem]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/responses/{encode_path_param(response_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ResponseItem,
                    parse_obj_as(
                        type_=ResponseItem,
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

    async def v1responses_list_responses(
        self,
        *,
        limit: typing.Optional[int] = None,
        stream_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ResponseList]:
        """
        Parameters
        ----------
        limit : typing.Optional[int]

        stream_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ResponseList]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/responses",
            method="GET",
            params={
                "limit": limit,
                "stream_id": stream_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ResponseList,
                    parse_obj_as(
                        type_=ResponseList,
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
    ) -> AsyncHttpResponse[V1ResponsesCreateResponseResponse]:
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
        AsyncHttpResponse[V1ResponsesCreateResponseResponse]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/responses",
            method="POST",
            json={
                "model": model,
                "input": convert_and_respect_annotation_metadata(
                    object_=input, annotation=ResponseCreateRequestInput, direction="write"
                ),
                "instructions": instructions,
                "tools": tools,
                "tool_choice": convert_and_respect_annotation_metadata(
                    object_=tool_choice, annotation=typing.Optional[ResponseCreateRequestToolChoice], direction="write"
                ),
                "max_output_tokens": max_output_tokens,
                "temperature": temperature,
                "top_p": top_p,
                "include_reasoning": include_reasoning,
                "enable_thinking": enable_thinking,
                "reasoning": convert_and_respect_annotation_metadata(
                    object_=reasoning, annotation=typing.Optional[ReasoningConfig], direction="write"
                ),
                "include": include,
                "background": background,
                "stream": stream,
                "text": convert_and_respect_annotation_metadata(
                    object_=text, annotation=typing.Optional[ResponseTextConfig], direction="write"
                ),
                "prompt_cache_key": prompt_cache_key,
                "service_tier": service_tier,
                "max_queue_wait_s": max_queue_wait_s,
                "metadata": convert_and_respect_annotation_metadata(
                    object_=metadata, annotation=ResponseMetadata, direction="write"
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
                    V1ResponsesCreateResponseResponse,
                    parse_obj_as(
                        type_=V1ResponsesCreateResponseResponse,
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

    async def v1responses_events_list_response_events(
        self,
        *,
        stream_id: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        starting_after: typing.Optional[str] = None,
        ending_before: typing.Optional[str] = None,
        wait_ms: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[StreamEventListResponse]:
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
        AsyncHttpResponse[StreamEventListResponse]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/responses/events",
            method="GET",
            params={
                "stream_id": stream_id,
                "limit": limit,
                "starting_after": starting_after,
                "ending_before": ending_before,
                "wait_ms": wait_ms,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    StreamEventListResponse,
                    parse_obj_as(
                        type_=StreamEventListResponse,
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
    ) -> AsyncHttpResponse[V1ChatCompletionsCreateChatCompletionResponse]:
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
        AsyncHttpResponse[V1ChatCompletionsCreateChatCompletionResponse]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/chat/completions",
            method="POST",
            json={
                "model": model,
                "messages": convert_and_respect_annotation_metadata(
                    object_=messages, annotation=typing.Sequence[ChatMessage], direction="write"
                ),
                "temperature": temperature,
                "top_p": top_p,
                "presence_penalty": presence_penalty,
                "frequency_penalty": frequency_penalty,
                "max_tokens": max_tokens,
                "max_completion_tokens": max_completion_tokens,
                "top_k": top_k,
                "min_p": min_p,
                "repetition_penalty": repetition_penalty,
                "stop": convert_and_respect_annotation_metadata(
                    object_=stop, annotation=typing.Optional[ChatCompletionCreateRequestStop], direction="write"
                ),
                "seed": seed,
                "stream": stream,
                "stream_options": convert_and_respect_annotation_metadata(
                    object_=stream_options, annotation=typing.Optional[StreamOptions], direction="write"
                ),
                "tools": tools,
                "tool_choice": convert_and_respect_annotation_metadata(
                    object_=tool_choice,
                    annotation=typing.Optional[ChatCompletionCreateRequestToolChoice],
                    direction="write",
                ),
                "response_format": response_format,
                "reasoning_effort": convert_and_respect_annotation_metadata(
                    object_=reasoning_effort,
                    annotation=typing.Optional[ChatCompletionCreateRequestReasoningEffort],
                    direction="write",
                ),
                "enable_thinking": enable_thinking,
                "prompt_cache_key": prompt_cache_key,
                "service_tier": service_tier,
                "max_queue_wait_s": max_queue_wait_s,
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
                    V1ChatCompletionsCreateChatCompletionResponse,
                    parse_obj_as(
                        type_=V1ChatCompletionsCreateChatCompletionResponse,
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

    async def v1embeddings_create_embedding(
        self,
        *,
        model: str,
        input: CreateEmbeddingRequestInput,
        encoding_format: typing.Optional[CreateEmbeddingRequestEncodingFormat] = OMIT,
        dimensions: typing.Optional[int] = OMIT,
        user: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.Dict[str, typing.Any]]:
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
        AsyncHttpResponse[typing.Dict[str, typing.Any]]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/embeddings",
            method="POST",
            json={
                "model": model,
                "input": convert_and_respect_annotation_metadata(
                    object_=input, annotation=CreateEmbeddingRequestInput, direction="write"
                ),
                "encoding_format": encoding_format,
                "dimensions": dimensions,
                "user": user,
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
                    typing.Dict[str, typing.Any],
                    parse_obj_as(
                        type_=typing.Dict[str, typing.Any],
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
    ) -> AsyncHttpResponse[V1MessagesCreateMessageResponse]:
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
        AsyncHttpResponse[V1MessagesCreateMessageResponse]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/messages",
            method="POST",
            params={
                "beta": beta,
            },
            json={
                "model": model,
                "max_tokens": max_tokens,
                "messages": convert_and_respect_annotation_metadata(
                    object_=messages, annotation=typing.Sequence[AnthropicMessage], direction="write"
                ),
                "system": convert_and_respect_annotation_metadata(
                    object_=system, annotation=typing.Optional[AnthropicMessagesCreateRequestSystem], direction="write"
                ),
                "stop_sequences": stop_sequences,
                "stream": stream,
                "temperature": temperature,
                "top_p": top_p,
                "top_k": top_k,
                "tools": tools,
                "tool_choice": convert_and_respect_annotation_metadata(
                    object_=tool_choice,
                    annotation=typing.Optional[AnthropicMessagesCreateRequestToolChoice],
                    direction="write",
                ),
                "thinking": thinking,
                "enable_thinking": enable_thinking,
                "max_queue_wait_s": max_queue_wait_s,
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
                    V1MessagesCreateMessageResponse,
                    parse_obj_as(
                        type_=V1MessagesCreateMessageResponse,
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

    async def v1models_list_models(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[V1ModelsListModelsResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[V1ModelsListModelsResponse]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/models",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    V1ModelsListModelsResponse,
                    parse_obj_as(
                        type_=V1ModelsListModelsResponse,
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

    async def v1streams_list_streams(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[StreamListResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[StreamListResponse]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/streams",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    StreamListResponse,
                    parse_obj_as(
                        type_=StreamListResponse,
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

    async def v1streams_create_stream(
        self,
        *,
        name: str,
        window: typing.Optional[StreamCreateRequestWindow] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[StreamDetailResponse]:
        """
        Parameters
        ----------
        name : str

        window : typing.Optional[StreamCreateRequestWindow]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[StreamDetailResponse]
            Document created, URL follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/streams",
            method="POST",
            json={
                "name": name,
                "window": window,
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
                    StreamDetailResponse,
                    parse_obj_as(
                        type_=StreamDetailResponse,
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

    async def v1streams_stream_id_get_stream(
        self, stream_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[StreamDetailResponse]:
        """
        Parameters
        ----------
        stream_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[StreamDetailResponse]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/streams/{encode_path_param(stream_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    StreamDetailResponse,
                    parse_obj_as(
                        type_=StreamDetailResponse,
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

    async def v1streams_stream_id_patch_stream(
        self,
        stream_id: str,
        *,
        name: typing.Optional[str] = OMIT,
        status: typing.Optional[StreamPatchRequestStatus] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[StreamDetailResponse]:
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
        AsyncHttpResponse[StreamDetailResponse]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/streams/{encode_path_param(stream_id)}",
            method="PATCH",
            json={
                "name": name,
                "status": status,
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
                    StreamDetailResponse,
                    parse_obj_as(
                        type_=StreamDetailResponse,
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

    async def control_v1usage_by_department_get_by_department(
        self,
        *,
        days: typing.Optional[int] = None,
        month: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[UsageByDepartmentResponse]:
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
        AsyncHttpResponse[UsageByDepartmentResponse]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "control/v1/usage/by-department",
            method="GET",
            params={
                "days": days,
                "month": month,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UsageByDepartmentResponse,
                    parse_obj_as(
                        type_=UsageByDepartmentResponse,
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

    async def control_v1usage_by_department_csv_get_by_department_csv(
        self,
        *,
        days: typing.Optional[int] = None,
        month: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[str]:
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
        AsyncHttpResponse[str]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "control/v1/usage/by-department.csv",
            method="GET",
            params={
                "days": days,
                "month": month,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=_response.text)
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

    async def control_v1usage_by_key_get_by_key(
        self,
        *,
        days: typing.Optional[int] = None,
        month: typing.Optional[str] = None,
        tag: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[UsageByKeyResponse]:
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
        AsyncHttpResponse[UsageByKeyResponse]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "control/v1/usage/by-key",
            method="GET",
            params={
                "days": days,
                "month": month,
                "tag": tag,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UsageByKeyResponse,
                    parse_obj_as(
                        type_=UsageByKeyResponse,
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

    async def control_v1usage_by_key_csv_get_by_key_csv(
        self,
        *,
        days: typing.Optional[int] = None,
        month: typing.Optional[str] = None,
        tag: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[str]:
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
        AsyncHttpResponse[str]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "control/v1/usage/by-key.csv",
            method="GET",
            params={
                "days": days,
                "month": month,
                "tag": tag,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=_response.text)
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

    async def control_v1usage_by_member_get_by_member(
        self,
        *,
        days: typing.Optional[int] = None,
        month: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[UsageByMemberResponse]:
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
        AsyncHttpResponse[UsageByMemberResponse]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "control/v1/usage/by-member",
            method="GET",
            params={
                "days": days,
                "month": month,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UsageByMemberResponse,
                    parse_obj_as(
                        type_=UsageByMemberResponse,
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

    async def control_v1usage_by_member_csv_get_by_member_csv(
        self,
        *,
        days: typing.Optional[int] = None,
        month: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[str]:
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
        AsyncHttpResponse[str]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "control/v1/usage/by-member.csv",
            method="GET",
            params={
                "days": days,
                "month": month,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=_response.text)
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

    async def control_v1usage_by_model_csv_get_by_model_csv(
        self,
        *,
        days: typing.Optional[int] = None,
        user_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[str]:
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
        AsyncHttpResponse[str]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "control/v1/usage/by-model.csv",
            method="GET",
            params={
                "days": days,
                "user_id": user_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=_response.text)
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

    async def control_v1usage_daily_get_daily(
        self,
        *,
        days: typing.Optional[int] = None,
        user_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[UsageDailyResponse]:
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
        AsyncHttpResponse[UsageDailyResponse]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "control/v1/usage/daily",
            method="GET",
            params={
                "days": days,
                "user_id": user_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UsageDailyResponse,
                    parse_obj_as(
                        type_=UsageDailyResponse,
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

    async def control_v1usage_summary_get_summary(
        self,
        *,
        days: typing.Optional[int] = None,
        user_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[UsageSummaryResponse]:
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
        AsyncHttpResponse[UsageSummaryResponse]
            Request fulfilled, document follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "control/v1/usage/summary",
            method="GET",
            params={
                "days": days,
                "user_id": user_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UsageSummaryResponse,
                    parse_obj_as(
                        type_=UsageSummaryResponse,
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

    async def public_v1webhooks_stripe_stripe_webhook(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Dict[str, str]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Dict[str, str]]
            Document created, URL follows
        """
        _response = await self._client_wrapper.httpx_client.request(
            "public/v1/webhooks/stripe",
            method="POST",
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

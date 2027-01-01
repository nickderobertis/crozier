

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..types.draft_review_and_validation_response import DraftReviewAndValidationResponse
from ..types.policy_and_validation_response import PolicyAndValidationResponse
from ..types.policy_rule import PolicyRule
from ..types.publish_result import PublishResult
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawPolicyEditorBetaClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_the_active_policy_and_its_validation(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[PolicyAndValidationResponse]:
        """
        Returns the active policy and its validation. </br>
        **Note:** These endpoints are currently in beta and might be subject to changes.
        If you want to participate and learn more about the Fireblocks TAP, please contact your Fireblocks Customer Success Manager or send an email to CSM@fireblocks.com.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PolicyAndValidationResponse]
            A policy object
        """
        _response = self._client_wrapper.httpx_client.request(
            "tap/active_policy",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PolicyAndValidationResponse,
                    parse_obj_as(
                        type_=PolicyAndValidationResponse,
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

    def get_the_active_draft(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[DraftReviewAndValidationResponse]:
        """
        Returns the active draft and its validation. </br>
        **Note:** These endpoints are currently in beta and might be subject to changes.
        If you want to participate and learn more about the Fireblocks TAP, please contact your Fireblocks Customer Success Manager or send an email to CSM@fireblocks.com.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DraftReviewAndValidationResponse]
            A draft validation response object
        """
        _response = self._client_wrapper.httpx_client.request(
            "tap/draft",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DraftReviewAndValidationResponse,
                    parse_obj_as(
                        type_=DraftReviewAndValidationResponse,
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

    def send_publish_request_for_a_certain_draft_id(
        self, *, draft_id: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[PublishResult]:
        """
        Send publish request of certain draft id and returns the response. </br>
        **Note:** These endpoints are currently in beta and might be subject to changes.
        If you want to participate and learn more about the Fireblocks TAP, please contact your Fireblocks Customer Success Manager or send an email to CSM@fireblocks.com.

        Parameters
        ----------
        draft_id : typing.Optional[str]
            draft unique identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PublishResult]
            A policy publish result object
        """
        _response = self._client_wrapper.httpx_client.request(
            "tap/draft",
            method="POST",
            json={
                "draftId": draft_id,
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
                    PublishResult,
                    parse_obj_as(
                        type_=PublishResult,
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

    def update_the_draft_with_a_new_set_of_rules(
        self,
        *,
        rules: typing.Optional[typing.Sequence[PolicyRule]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[DraftReviewAndValidationResponse]:
        """
        Update the draft and return its validation. </br>
        **Note:** These endpoints are currently in beta and might be subject to changes.
        If you want to participate and learn more about the Fireblocks TAP, please contact your Fireblocks Customer Success Manager or send an email to CSM@fireblocks.com.

        Parameters
        ----------
        rules : typing.Optional[typing.Sequence[PolicyRule]]
            rules to update the draft with

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DraftReviewAndValidationResponse]
            A draft validation response object
        """
        _response = self._client_wrapper.httpx_client.request(
            "tap/draft",
            method="PUT",
            json={
                "rules": convert_and_respect_annotation_metadata(
                    object_=rules, annotation=typing.Sequence[PolicyRule], direction="write"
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
                    DraftReviewAndValidationResponse,
                    parse_obj_as(
                        type_=DraftReviewAndValidationResponse,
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

    def send_publish_request_for_a_set_of_policy_rules(
        self,
        *,
        rules: typing.Optional[typing.Sequence[PolicyRule]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PublishResult]:
        """
        Send publish request of set of policy rules and returns the response. </br>
        **Note:** These endpoints are currently in beta and might be subject to changes.
        If you want to participate and learn more about the Fireblocks TAP, please contact your Fireblocks Customer Success Manager or send an email to CSM@fireblocks.com.

        Parameters
        ----------
        rules : typing.Optional[typing.Sequence[PolicyRule]]
            Policy rules to publish

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PublishResult]
            A policy publish result object
        """
        _response = self._client_wrapper.httpx_client.request(
            "tap/publish",
            method="POST",
            json={
                "rules": convert_and_respect_annotation_metadata(
                    object_=rules, annotation=typing.Sequence[PolicyRule], direction="write"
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
                    PublishResult,
                    parse_obj_as(
                        type_=PublishResult,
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


class AsyncRawPolicyEditorBetaClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_the_active_policy_and_its_validation(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[PolicyAndValidationResponse]:
        """
        Returns the active policy and its validation. </br>
        **Note:** These endpoints are currently in beta and might be subject to changes.
        If you want to participate and learn more about the Fireblocks TAP, please contact your Fireblocks Customer Success Manager or send an email to CSM@fireblocks.com.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PolicyAndValidationResponse]
            A policy object
        """
        _response = await self._client_wrapper.httpx_client.request(
            "tap/active_policy",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PolicyAndValidationResponse,
                    parse_obj_as(
                        type_=PolicyAndValidationResponse,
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

    async def get_the_active_draft(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[DraftReviewAndValidationResponse]:
        """
        Returns the active draft and its validation. </br>
        **Note:** These endpoints are currently in beta and might be subject to changes.
        If you want to participate and learn more about the Fireblocks TAP, please contact your Fireblocks Customer Success Manager or send an email to CSM@fireblocks.com.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DraftReviewAndValidationResponse]
            A draft validation response object
        """
        _response = await self._client_wrapper.httpx_client.request(
            "tap/draft",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DraftReviewAndValidationResponse,
                    parse_obj_as(
                        type_=DraftReviewAndValidationResponse,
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

    async def send_publish_request_for_a_certain_draft_id(
        self, *, draft_id: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[PublishResult]:
        """
        Send publish request of certain draft id and returns the response. </br>
        **Note:** These endpoints are currently in beta and might be subject to changes.
        If you want to participate and learn more about the Fireblocks TAP, please contact your Fireblocks Customer Success Manager or send an email to CSM@fireblocks.com.

        Parameters
        ----------
        draft_id : typing.Optional[str]
            draft unique identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PublishResult]
            A policy publish result object
        """
        _response = await self._client_wrapper.httpx_client.request(
            "tap/draft",
            method="POST",
            json={
                "draftId": draft_id,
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
                    PublishResult,
                    parse_obj_as(
                        type_=PublishResult,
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

    async def update_the_draft_with_a_new_set_of_rules(
        self,
        *,
        rules: typing.Optional[typing.Sequence[PolicyRule]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[DraftReviewAndValidationResponse]:
        """
        Update the draft and return its validation. </br>
        **Note:** These endpoints are currently in beta and might be subject to changes.
        If you want to participate and learn more about the Fireblocks TAP, please contact your Fireblocks Customer Success Manager or send an email to CSM@fireblocks.com.

        Parameters
        ----------
        rules : typing.Optional[typing.Sequence[PolicyRule]]
            rules to update the draft with

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DraftReviewAndValidationResponse]
            A draft validation response object
        """
        _response = await self._client_wrapper.httpx_client.request(
            "tap/draft",
            method="PUT",
            json={
                "rules": convert_and_respect_annotation_metadata(
                    object_=rules, annotation=typing.Sequence[PolicyRule], direction="write"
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
                    DraftReviewAndValidationResponse,
                    parse_obj_as(
                        type_=DraftReviewAndValidationResponse,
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

    async def send_publish_request_for_a_set_of_policy_rules(
        self,
        *,
        rules: typing.Optional[typing.Sequence[PolicyRule]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PublishResult]:
        """
        Send publish request of set of policy rules and returns the response. </br>
        **Note:** These endpoints are currently in beta and might be subject to changes.
        If you want to participate and learn more about the Fireblocks TAP, please contact your Fireblocks Customer Success Manager or send an email to CSM@fireblocks.com.

        Parameters
        ----------
        rules : typing.Optional[typing.Sequence[PolicyRule]]
            Policy rules to publish

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PublishResult]
            A policy publish result object
        """
        _response = await self._client_wrapper.httpx_client.request(
            "tap/publish",
            method="POST",
            json={
                "rules": convert_and_respect_annotation_metadata(
                    object_=rules, annotation=typing.Sequence[PolicyRule], direction="write"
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
                    PublishResult,
                    parse_obj_as(
                        type_=PublishResult,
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

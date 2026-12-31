

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.feature_flags_snapshot import FeatureFlagsSnapshot
from ..types.focus import Focus
from ..types.focus_audience import FocusAudience
from ..types.focus_workflow import FocusWorkflow
from .types.post_api_feature_flags_overrides_request_value import PostApiFeatureFlagsOverridesRequestValue
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawFocusFlagsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def read_focus_state_audience_goals(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Focus]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Focus]
            Current focus.
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/focus",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Focus,
                    parse_obj_as(
                        type_=Focus,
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

    def write_focus_state(
        self,
        *,
        audience: FocusAudience,
        monitor: typing.Optional[bool] = OMIT,
        cleanup: typing.Optional[bool] = OMIT,
        minimal: typing.Optional[bool] = OMIT,
        accessibility: typing.Optional[bool] = OMIT,
        workflow: typing.Optional[FocusWorkflow] = OMIT,
        child_age_band: typing.Optional[str] = OMIT,
        ai_configured: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        audience : FocusAudience

        monitor : typing.Optional[bool]

        cleanup : typing.Optional[bool]

        minimal : typing.Optional[bool]
            Mutually exclusive with `monitor` and `cleanup`.

        accessibility : typing.Optional[bool]
            Modifier — combines with any primary goal.

        workflow : typing.Optional[FocusWorkflow]
            Inferred from audience + goals when omitted on write, collapsing to
            `custom` where the answer is ambiguous. `other_handoff` is what
            unlocks audit-bundle export.

        child_age_band : typing.Optional[str]
            Guardian-only age band. Empty string or null clears it.

        ai_configured : typing.Optional[bool]
            Derived from `ai_provider`. Read-only.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/focus",
            method="POST",
            json={
                "audience": audience,
                "monitor": monitor,
                "cleanup": cleanup,
                "minimal": minimal,
                "accessibility": accessibility,
                "workflow": workflow,
                "childAgeBand": child_age_band,
                "aiConfigured": ai_configured,
            },
            request_options=request_options,
            omit=OMIT,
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

    def resolved_feature_flags(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[FeatureFlagsSnapshot]:
        """
        Returns the resolved value of every flag the current build knows about.
        Resolution order is: hard default → audience → goals → accessibility →
        runtime checks (Tauri, dependencies) → user override.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[FeatureFlagsSnapshot]
            Resolved flag map.
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/feature-flags",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FeatureFlagsSnapshot,
                    parse_obj_as(
                        type_=FeatureFlagsSnapshot,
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

    def bulk_set_feature_flag_overrides(
        self,
        *,
        request: typing.Dict[str, PostApiFeatureFlagsOverridesRequestValue],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        request : typing.Dict[str, PostApiFeatureFlagsOverridesRequestValue]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/feature-flags/overrides",
            method="POST",
            json=request,
            request_options=request_options,
            omit=OMIT,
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

    def clear_every_override(self, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[None]:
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
            "api/feature-flags/overrides",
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

    def clear_one_feature_flag_override(
        self, key: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        key : str
            The flag key, URL-encoded (e.g. `flag.detail.timeline.wayback_rows`).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/feature-flags/overrides/{encode_path_param(key)}",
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


class AsyncRawFocusFlagsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def read_focus_state_audience_goals(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Focus]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Focus]
            Current focus.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/focus",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Focus,
                    parse_obj_as(
                        type_=Focus,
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

    async def write_focus_state(
        self,
        *,
        audience: FocusAudience,
        monitor: typing.Optional[bool] = OMIT,
        cleanup: typing.Optional[bool] = OMIT,
        minimal: typing.Optional[bool] = OMIT,
        accessibility: typing.Optional[bool] = OMIT,
        workflow: typing.Optional[FocusWorkflow] = OMIT,
        child_age_band: typing.Optional[str] = OMIT,
        ai_configured: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        audience : FocusAudience

        monitor : typing.Optional[bool]

        cleanup : typing.Optional[bool]

        minimal : typing.Optional[bool]
            Mutually exclusive with `monitor` and `cleanup`.

        accessibility : typing.Optional[bool]
            Modifier — combines with any primary goal.

        workflow : typing.Optional[FocusWorkflow]
            Inferred from audience + goals when omitted on write, collapsing to
            `custom` where the answer is ambiguous. `other_handoff` is what
            unlocks audit-bundle export.

        child_age_band : typing.Optional[str]
            Guardian-only age band. Empty string or null clears it.

        ai_configured : typing.Optional[bool]
            Derived from `ai_provider`. Read-only.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/focus",
            method="POST",
            json={
                "audience": audience,
                "monitor": monitor,
                "cleanup": cleanup,
                "minimal": minimal,
                "accessibility": accessibility,
                "workflow": workflow,
                "childAgeBand": child_age_band,
                "aiConfigured": ai_configured,
            },
            request_options=request_options,
            omit=OMIT,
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

    async def resolved_feature_flags(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[FeatureFlagsSnapshot]:
        """
        Returns the resolved value of every flag the current build knows about.
        Resolution order is: hard default → audience → goals → accessibility →
        runtime checks (Tauri, dependencies) → user override.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[FeatureFlagsSnapshot]
            Resolved flag map.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/feature-flags",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FeatureFlagsSnapshot,
                    parse_obj_as(
                        type_=FeatureFlagsSnapshot,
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

    async def bulk_set_feature_flag_overrides(
        self,
        *,
        request: typing.Dict[str, PostApiFeatureFlagsOverridesRequestValue],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        request : typing.Dict[str, PostApiFeatureFlagsOverridesRequestValue]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/feature-flags/overrides",
            method="POST",
            json=request,
            request_options=request_options,
            omit=OMIT,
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

    async def clear_every_override(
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
            "api/feature-flags/overrides",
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

    async def clear_one_feature_flag_override(
        self, key: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        key : str
            The flag key, URL-encoded (e.g. `flag.detail.timeline.wayback_rows`).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/feature-flags/overrides/{encode_path_param(key)}",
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

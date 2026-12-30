

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.not_found_error import NotFoundError
from ..errors.payment_required_error import PaymentRequiredError
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.clerk_errors import ClerkErrors
from ..types.instance_restrictions import InstanceRestrictions
from ..types.organization_settings import OrganizationSettings
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawInstanceSettingsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def instance_settings_update_instance_settings(
        self,
        *,
        test_mode: typing.Optional[bool] = OMIT,
        hibp: typing.Optional[bool] = OMIT,
        enhanced_email_deliverability: typing.Optional[bool] = OMIT,
        support_email: typing.Optional[str] = OMIT,
        clerk_js_version: typing.Optional[str] = OMIT,
        development_origin: typing.Optional[str] = OMIT,
        allowed_origins: typing.Optional[typing.Sequence[str]] = OMIT,
        cookieless_dev: typing.Optional[bool] = OMIT,
        url_based_session_syncing: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Updates the settings of an instance

        Parameters
        ----------
        test_mode : typing.Optional[bool]
            Toggles test mode for this instance, allowing the use of test email addresses and phone numbers.
            Defaults to true for development instances.

        hibp : typing.Optional[bool]
            Whether the instance should be using the HIBP service to check passwords for breaches

        enhanced_email_deliverability : typing.Optional[bool]
            The "enhanced_email_deliverability" feature will send emails from "verifications@clerk.dev" instead of your domain.
            This can be helpful if you do not have a high domain reputation.

        support_email : typing.Optional[str]

        clerk_js_version : typing.Optional[str]

        development_origin : typing.Optional[str]

        allowed_origins : typing.Optional[typing.Sequence[str]]
            For browser-like stacks such as browser extensions, Electron, or Capacitor.js the instance allowed origins need to be updated with the request origin value.
            For Chrome extensions popup, background, or service worker pages the origin is chrome-extension://extension_uiid. For Electron apps the default origin is http://localhost:3000. For Capacitor, the origin is capacitor://localhost.

        cookieless_dev : typing.Optional[bool]
            Whether the instance should operate in cookieless development mode (i.e. without third-party cookies).
            Deprecated: Please use `url_based_session_syncing` instead.

        url_based_session_syncing : typing.Optional[bool]
            Whether the instance should use URL-based session syncing in development mode (i.e. without third-party cookies).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "instance",
            method="PATCH",
            json={
                "test_mode": test_mode,
                "hibp": hibp,
                "enhanced_email_deliverability": enhanced_email_deliverability,
                "support_email": support_email,
                "clerk_js_version": clerk_js_version,
                "development_origin": development_origin,
                "allowed_origins": allowed_origins,
                "cookieless_dev": cookieless_dev,
                "url_based_session_syncing": url_based_session_syncing,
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
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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

    def instance_settings_update_restrictions(
        self,
        *,
        allowlist: typing.Optional[bool] = OMIT,
        blocklist: typing.Optional[bool] = OMIT,
        block_email_subaddresses: typing.Optional[bool] = OMIT,
        block_disposable_email_domains: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[InstanceRestrictions]:
        """
        Updates the restriction settings of an instance

        Parameters
        ----------
        allowlist : typing.Optional[bool]

        blocklist : typing.Optional[bool]

        block_email_subaddresses : typing.Optional[bool]

        block_disposable_email_domains : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[InstanceRestrictions]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "instance/restrictions",
            method="PATCH",
            json={
                "allowlist": allowlist,
                "blocklist": blocklist,
                "block_email_subaddresses": block_email_subaddresses,
                "block_disposable_email_domains": block_disposable_email_domains,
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
                    InstanceRestrictions,
                    parse_obj_as(
                        type_=InstanceRestrictions,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 402:
                raise PaymentRequiredError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClerkErrors,
                        parse_obj_as(
                            type_=ClerkErrors,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def instance_settings_update_organization_settings(
        self,
        *,
        enabled: typing.Optional[bool] = OMIT,
        max_allowed_memberships: typing.Optional[int] = OMIT,
        admin_delete_enabled: typing.Optional[bool] = OMIT,
        domains_enabled: typing.Optional[bool] = OMIT,
        domains_enrollment_modes: typing.Optional[typing.Sequence[str]] = OMIT,
        creator_role_id: typing.Optional[str] = OMIT,
        domains_default_role_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[OrganizationSettings]:
        """
        Updates the organization settings of the instance

        Parameters
        ----------
        enabled : typing.Optional[bool]

        max_allowed_memberships : typing.Optional[int]

        admin_delete_enabled : typing.Optional[bool]

        domains_enabled : typing.Optional[bool]

        domains_enrollment_modes : typing.Optional[typing.Sequence[str]]
            Specify which enrollment modes to enable for your Organization Domains.
            Supported modes are 'automatic_invitation' & 'automatic_suggestion'.

        creator_role_id : typing.Optional[str]
            Specify what the default organization role is for an organization creator.

        domains_default_role_id : typing.Optional[str]
            Specify what the default organization role is for the organization domains.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[OrganizationSettings]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "instance/organization_settings",
            method="PATCH",
            json={
                "enabled": enabled,
                "max_allowed_memberships": max_allowed_memberships,
                "admin_delete_enabled": admin_delete_enabled,
                "domains_enabled": domains_enabled,
                "domains_enrollment_modes": domains_enrollment_modes,
                "creator_role_id": creator_role_id,
                "domains_default_role_id": domains_default_role_id,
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
                    OrganizationSettings,
                    parse_obj_as(
                        type_=OrganizationSettings,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 402:
                raise PaymentRequiredError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClerkErrors,
                        parse_obj_as(
                            type_=ClerkErrors,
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
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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


class AsyncRawInstanceSettingsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def instance_settings_update_instance_settings(
        self,
        *,
        test_mode: typing.Optional[bool] = OMIT,
        hibp: typing.Optional[bool] = OMIT,
        enhanced_email_deliverability: typing.Optional[bool] = OMIT,
        support_email: typing.Optional[str] = OMIT,
        clerk_js_version: typing.Optional[str] = OMIT,
        development_origin: typing.Optional[str] = OMIT,
        allowed_origins: typing.Optional[typing.Sequence[str]] = OMIT,
        cookieless_dev: typing.Optional[bool] = OMIT,
        url_based_session_syncing: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Updates the settings of an instance

        Parameters
        ----------
        test_mode : typing.Optional[bool]
            Toggles test mode for this instance, allowing the use of test email addresses and phone numbers.
            Defaults to true for development instances.

        hibp : typing.Optional[bool]
            Whether the instance should be using the HIBP service to check passwords for breaches

        enhanced_email_deliverability : typing.Optional[bool]
            The "enhanced_email_deliverability" feature will send emails from "verifications@clerk.dev" instead of your domain.
            This can be helpful if you do not have a high domain reputation.

        support_email : typing.Optional[str]

        clerk_js_version : typing.Optional[str]

        development_origin : typing.Optional[str]

        allowed_origins : typing.Optional[typing.Sequence[str]]
            For browser-like stacks such as browser extensions, Electron, or Capacitor.js the instance allowed origins need to be updated with the request origin value.
            For Chrome extensions popup, background, or service worker pages the origin is chrome-extension://extension_uiid. For Electron apps the default origin is http://localhost:3000. For Capacitor, the origin is capacitor://localhost.

        cookieless_dev : typing.Optional[bool]
            Whether the instance should operate in cookieless development mode (i.e. without third-party cookies).
            Deprecated: Please use `url_based_session_syncing` instead.

        url_based_session_syncing : typing.Optional[bool]
            Whether the instance should use URL-based session syncing in development mode (i.e. without third-party cookies).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "instance",
            method="PATCH",
            json={
                "test_mode": test_mode,
                "hibp": hibp,
                "enhanced_email_deliverability": enhanced_email_deliverability,
                "support_email": support_email,
                "clerk_js_version": clerk_js_version,
                "development_origin": development_origin,
                "allowed_origins": allowed_origins,
                "cookieless_dev": cookieless_dev,
                "url_based_session_syncing": url_based_session_syncing,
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
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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

    async def instance_settings_update_restrictions(
        self,
        *,
        allowlist: typing.Optional[bool] = OMIT,
        blocklist: typing.Optional[bool] = OMIT,
        block_email_subaddresses: typing.Optional[bool] = OMIT,
        block_disposable_email_domains: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[InstanceRestrictions]:
        """
        Updates the restriction settings of an instance

        Parameters
        ----------
        allowlist : typing.Optional[bool]

        blocklist : typing.Optional[bool]

        block_email_subaddresses : typing.Optional[bool]

        block_disposable_email_domains : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[InstanceRestrictions]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "instance/restrictions",
            method="PATCH",
            json={
                "allowlist": allowlist,
                "blocklist": blocklist,
                "block_email_subaddresses": block_email_subaddresses,
                "block_disposable_email_domains": block_disposable_email_domains,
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
                    InstanceRestrictions,
                    parse_obj_as(
                        type_=InstanceRestrictions,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 402:
                raise PaymentRequiredError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClerkErrors,
                        parse_obj_as(
                            type_=ClerkErrors,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def instance_settings_update_organization_settings(
        self,
        *,
        enabled: typing.Optional[bool] = OMIT,
        max_allowed_memberships: typing.Optional[int] = OMIT,
        admin_delete_enabled: typing.Optional[bool] = OMIT,
        domains_enabled: typing.Optional[bool] = OMIT,
        domains_enrollment_modes: typing.Optional[typing.Sequence[str]] = OMIT,
        creator_role_id: typing.Optional[str] = OMIT,
        domains_default_role_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[OrganizationSettings]:
        """
        Updates the organization settings of the instance

        Parameters
        ----------
        enabled : typing.Optional[bool]

        max_allowed_memberships : typing.Optional[int]

        admin_delete_enabled : typing.Optional[bool]

        domains_enabled : typing.Optional[bool]

        domains_enrollment_modes : typing.Optional[typing.Sequence[str]]
            Specify which enrollment modes to enable for your Organization Domains.
            Supported modes are 'automatic_invitation' & 'automatic_suggestion'.

        creator_role_id : typing.Optional[str]
            Specify what the default organization role is for an organization creator.

        domains_default_role_id : typing.Optional[str]
            Specify what the default organization role is for the organization domains.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[OrganizationSettings]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "instance/organization_settings",
            method="PATCH",
            json={
                "enabled": enabled,
                "max_allowed_memberships": max_allowed_memberships,
                "admin_delete_enabled": admin_delete_enabled,
                "domains_enabled": domains_enabled,
                "domains_enrollment_modes": domains_enrollment_modes,
                "creator_role_id": creator_role_id,
                "domains_default_role_id": domains_default_role_id,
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
                    OrganizationSettings,
                    parse_obj_as(
                        type_=OrganizationSettings,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 402:
                raise PaymentRequiredError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClerkErrors,
                        parse_obj_as(
                            type_=ClerkErrors,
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
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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

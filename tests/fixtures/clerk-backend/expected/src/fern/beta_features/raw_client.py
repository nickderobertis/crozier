

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.bad_request_error import BadRequestError
from ..errors.payment_required_error import PaymentRequiredError
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.beta_features_update_instance_settings_response import BetaFeaturesUpdateInstanceSettingsResponse
from ..types.clerk_errors import ClerkErrors
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawBetaFeaturesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def beta_features_update_instance_settings(
        self,
        *,
        restricted_to_allowlist: typing.Optional[bool] = OMIT,
        from_email_address: typing.Optional[str] = OMIT,
        progressive_sign_up: typing.Optional[bool] = OMIT,
        session_token_template: typing.Optional[str] = OMIT,
        enhanced_email_deliverability: typing.Optional[bool] = OMIT,
        test_mode: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[BetaFeaturesUpdateInstanceSettingsResponse]:
        """
        Updates the settings of an instance

        Parameters
        ----------
        restricted_to_allowlist : typing.Optional[bool]
            Whether sign up is restricted to email addresses, phone numbers and usernames that are on the allowlist.

        from_email_address : typing.Optional[str]
            The local part of the email address from which authentication-related emails (e.g. OTP code, magic links) will be sent.
            Only alphanumeric values are allowed.
            Note that this value should contain only the local part of the address (e.g. `foo` for `foo@example.com`).

        progressive_sign_up : typing.Optional[bool]
            Enable the Progressive Sign Up algorithm. Refer to the [docs](https://clerk.com/docs/upgrade-guides/progressive-sign-up) for more info.

        session_token_template : typing.Optional[str]
            The name of the JWT Template used to augment your session tokens. To disable this, pass an empty string.

        enhanced_email_deliverability : typing.Optional[bool]
            The "enhanced_email_deliverability" feature will send emails from "verifications@clerk.dev" instead of your domain.
            This can be helpful if you do not have a high domain reputation.

        test_mode : typing.Optional[bool]
            Toggles test mode for this instance, allowing the use of test email addresses and phone numbers.
            Defaults to true for development instances.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BetaFeaturesUpdateInstanceSettingsResponse]
            InstanceSettings Server API
        """
        _response = self._client_wrapper.httpx_client.request(
            "beta_features/instance_settings",
            method="PATCH",
            json={
                "restricted_to_allowlist": restricted_to_allowlist,
                "from_email_address": from_email_address,
                "progressive_sign_up": progressive_sign_up,
                "session_token_template": session_token_template,
                "enhanced_email_deliverability": enhanced_email_deliverability,
                "test_mode": test_mode,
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
                    BetaFeaturesUpdateInstanceSettingsResponse,
                    parse_obj_as(
                        type_=BetaFeaturesUpdateInstanceSettingsResponse,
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

    def beta_features_update_production_instance_domain(
        self, *, home_url: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Change the domain of a production instance.

        Changing the domain requires updating the [DNS records](https://clerk.com/docs/deployments/overview#dns-records) accordingly, deploying new [SSL certificates](https://clerk.com/docs/deployments/overview#deploy), updating your Social Connection's redirect URLs and setting the new keys in your code.

        WARNING: Changing your domain will invalidate all current user sessions (i.e. users will be logged out). Also, while your application is being deployed, a small downtime is expected to occur.

        Parameters
        ----------
        home_url : typing.Optional[str]
            The new home URL of the production instance e.g. https://www.example.com

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "beta_features/domain",
            method="PUT",
            json={
                "home_url": home_url,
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

    def beta_features_update_instance_domain(
        self, *, home_url: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Change the domain of a production instance.

        Changing the domain requires updating the [DNS records](https://clerk.com/docs/deployments/overview#dns-records) accordingly, deploying new [SSL certificates](https://clerk.com/docs/deployments/overview#deploy), updating your Social Connection's redirect URLs and setting the new keys in your code.

        WARNING: Changing your domain will invalidate all current user sessions (i.e. users will be logged out). Also, while your application is being deployed, a small downtime is expected to occur.

        Parameters
        ----------
        home_url : typing.Optional[str]
            The new home URL of the production instance e.g. https://www.example.com

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "instance/change_domain",
            method="POST",
            json={
                "home_url": home_url,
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


class AsyncRawBetaFeaturesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def beta_features_update_instance_settings(
        self,
        *,
        restricted_to_allowlist: typing.Optional[bool] = OMIT,
        from_email_address: typing.Optional[str] = OMIT,
        progressive_sign_up: typing.Optional[bool] = OMIT,
        session_token_template: typing.Optional[str] = OMIT,
        enhanced_email_deliverability: typing.Optional[bool] = OMIT,
        test_mode: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[BetaFeaturesUpdateInstanceSettingsResponse]:
        """
        Updates the settings of an instance

        Parameters
        ----------
        restricted_to_allowlist : typing.Optional[bool]
            Whether sign up is restricted to email addresses, phone numbers and usernames that are on the allowlist.

        from_email_address : typing.Optional[str]
            The local part of the email address from which authentication-related emails (e.g. OTP code, magic links) will be sent.
            Only alphanumeric values are allowed.
            Note that this value should contain only the local part of the address (e.g. `foo` for `foo@example.com`).

        progressive_sign_up : typing.Optional[bool]
            Enable the Progressive Sign Up algorithm. Refer to the [docs](https://clerk.com/docs/upgrade-guides/progressive-sign-up) for more info.

        session_token_template : typing.Optional[str]
            The name of the JWT Template used to augment your session tokens. To disable this, pass an empty string.

        enhanced_email_deliverability : typing.Optional[bool]
            The "enhanced_email_deliverability" feature will send emails from "verifications@clerk.dev" instead of your domain.
            This can be helpful if you do not have a high domain reputation.

        test_mode : typing.Optional[bool]
            Toggles test mode for this instance, allowing the use of test email addresses and phone numbers.
            Defaults to true for development instances.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BetaFeaturesUpdateInstanceSettingsResponse]
            InstanceSettings Server API
        """
        _response = await self._client_wrapper.httpx_client.request(
            "beta_features/instance_settings",
            method="PATCH",
            json={
                "restricted_to_allowlist": restricted_to_allowlist,
                "from_email_address": from_email_address,
                "progressive_sign_up": progressive_sign_up,
                "session_token_template": session_token_template,
                "enhanced_email_deliverability": enhanced_email_deliverability,
                "test_mode": test_mode,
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
                    BetaFeaturesUpdateInstanceSettingsResponse,
                    parse_obj_as(
                        type_=BetaFeaturesUpdateInstanceSettingsResponse,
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

    async def beta_features_update_production_instance_domain(
        self, *, home_url: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Change the domain of a production instance.

        Changing the domain requires updating the [DNS records](https://clerk.com/docs/deployments/overview#dns-records) accordingly, deploying new [SSL certificates](https://clerk.com/docs/deployments/overview#deploy), updating your Social Connection's redirect URLs and setting the new keys in your code.

        WARNING: Changing your domain will invalidate all current user sessions (i.e. users will be logged out). Also, while your application is being deployed, a small downtime is expected to occur.

        Parameters
        ----------
        home_url : typing.Optional[str]
            The new home URL of the production instance e.g. https://www.example.com

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "beta_features/domain",
            method="PUT",
            json={
                "home_url": home_url,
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

    async def beta_features_update_instance_domain(
        self, *, home_url: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Change the domain of a production instance.

        Changing the domain requires updating the [DNS records](https://clerk.com/docs/deployments/overview#dns-records) accordingly, deploying new [SSL certificates](https://clerk.com/docs/deployments/overview#deploy), updating your Social Connection's redirect URLs and setting the new keys in your code.

        WARNING: Changing your domain will invalidate all current user sessions (i.e. users will be logged out). Also, while your application is being deployed, a small downtime is expected to occur.

        Parameters
        ----------
        home_url : typing.Optional[str]
            The new home URL of the production instance e.g. https://www.example.com

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "instance/change_domain",
            method="POST",
            json={
                "home_url": home_url,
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

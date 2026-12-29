

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.beta_features_update_instance_settings_response import BetaFeaturesUpdateInstanceSettingsResponse
from .raw_client import AsyncRawBetaFeaturesClient, RawBetaFeaturesClient


OMIT = typing.cast(typing.Any, ...)


class BetaFeaturesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawBetaFeaturesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawBetaFeaturesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawBetaFeaturesClient
        """
        return self._raw_client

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
    ) -> BetaFeaturesUpdateInstanceSettingsResponse:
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
        BetaFeaturesUpdateInstanceSettingsResponse
            InstanceSettings Server API

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.beta_features.beta_features_update_instance_settings()
        """
        _response = self._raw_client.beta_features_update_instance_settings(
            restricted_to_allowlist=restricted_to_allowlist,
            from_email_address=from_email_address,
            progressive_sign_up=progressive_sign_up,
            session_token_template=session_token_template,
            enhanced_email_deliverability=enhanced_email_deliverability,
            test_mode=test_mode,
            request_options=request_options,
        )
        return _response.data

    def beta_features_update_production_instance_domain(
        self, *, home_url: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.beta_features.beta_features_update_production_instance_domain()
        """
        _response = self._raw_client.beta_features_update_production_instance_domain(
            home_url=home_url, request_options=request_options
        )
        return _response.data

    def beta_features_update_instance_domain(
        self, *, home_url: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.beta_features.beta_features_update_instance_domain()
        """
        _response = self._raw_client.beta_features_update_instance_domain(
            home_url=home_url, request_options=request_options
        )
        return _response.data


class AsyncBetaFeaturesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawBetaFeaturesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawBetaFeaturesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawBetaFeaturesClient
        """
        return self._raw_client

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
    ) -> BetaFeaturesUpdateInstanceSettingsResponse:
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
        BetaFeaturesUpdateInstanceSettingsResponse
            InstanceSettings Server API

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.beta_features.beta_features_update_instance_settings()


        asyncio.run(main())
        """
        _response = await self._raw_client.beta_features_update_instance_settings(
            restricted_to_allowlist=restricted_to_allowlist,
            from_email_address=from_email_address,
            progressive_sign_up=progressive_sign_up,
            session_token_template=session_token_template,
            enhanced_email_deliverability=enhanced_email_deliverability,
            test_mode=test_mode,
            request_options=request_options,
        )
        return _response.data

    async def beta_features_update_production_instance_domain(
        self, *, home_url: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.beta_features.beta_features_update_production_instance_domain()


        asyncio.run(main())
        """
        _response = await self._raw_client.beta_features_update_production_instance_domain(
            home_url=home_url, request_options=request_options
        )
        return _response.data

    async def beta_features_update_instance_domain(
        self, *, home_url: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.beta_features.beta_features_update_instance_domain()


        asyncio.run(main())
        """
        _response = await self._raw_client.beta_features_update_instance_domain(
            home_url=home_url, request_options=request_options
        )
        return _response.data

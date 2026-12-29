

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.instance_restrictions import InstanceRestrictions
from ..types.organization_settings import OrganizationSettings
from .raw_client import AsyncRawInstanceSettingsClient, RawInstanceSettingsClient


OMIT = typing.cast(typing.Any, ...)


class InstanceSettingsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawInstanceSettingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawInstanceSettingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawInstanceSettingsClient
        """
        return self._raw_client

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
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.instance_settings.instance_settings_update_instance_settings()
        """
        _response = self._raw_client.instance_settings_update_instance_settings(
            test_mode=test_mode,
            hibp=hibp,
            enhanced_email_deliverability=enhanced_email_deliverability,
            support_email=support_email,
            clerk_js_version=clerk_js_version,
            development_origin=development_origin,
            allowed_origins=allowed_origins,
            cookieless_dev=cookieless_dev,
            url_based_session_syncing=url_based_session_syncing,
            request_options=request_options,
        )
        return _response.data

    def instance_settings_update_restrictions(
        self,
        *,
        allowlist: typing.Optional[bool] = OMIT,
        blocklist: typing.Optional[bool] = OMIT,
        block_email_subaddresses: typing.Optional[bool] = OMIT,
        block_disposable_email_domains: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InstanceRestrictions:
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
        InstanceRestrictions
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.instance_settings.instance_settings_update_restrictions()
        """
        _response = self._raw_client.instance_settings_update_restrictions(
            allowlist=allowlist,
            blocklist=blocklist,
            block_email_subaddresses=block_email_subaddresses,
            block_disposable_email_domains=block_disposable_email_domains,
            request_options=request_options,
        )
        return _response.data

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
    ) -> OrganizationSettings:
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
        OrganizationSettings
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.instance_settings.instance_settings_update_organization_settings()
        """
        _response = self._raw_client.instance_settings_update_organization_settings(
            enabled=enabled,
            max_allowed_memberships=max_allowed_memberships,
            admin_delete_enabled=admin_delete_enabled,
            domains_enabled=domains_enabled,
            domains_enrollment_modes=domains_enrollment_modes,
            creator_role_id=creator_role_id,
            domains_default_role_id=domains_default_role_id,
            request_options=request_options,
        )
        return _response.data


class AsyncInstanceSettingsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawInstanceSettingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawInstanceSettingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawInstanceSettingsClient
        """
        return self._raw_client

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
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.instance_settings.instance_settings_update_instance_settings()


        asyncio.run(main())
        """
        _response = await self._raw_client.instance_settings_update_instance_settings(
            test_mode=test_mode,
            hibp=hibp,
            enhanced_email_deliverability=enhanced_email_deliverability,
            support_email=support_email,
            clerk_js_version=clerk_js_version,
            development_origin=development_origin,
            allowed_origins=allowed_origins,
            cookieless_dev=cookieless_dev,
            url_based_session_syncing=url_based_session_syncing,
            request_options=request_options,
        )
        return _response.data

    async def instance_settings_update_restrictions(
        self,
        *,
        allowlist: typing.Optional[bool] = OMIT,
        blocklist: typing.Optional[bool] = OMIT,
        block_email_subaddresses: typing.Optional[bool] = OMIT,
        block_disposable_email_domains: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InstanceRestrictions:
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
        InstanceRestrictions
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.instance_settings.instance_settings_update_restrictions()


        asyncio.run(main())
        """
        _response = await self._raw_client.instance_settings_update_restrictions(
            allowlist=allowlist,
            blocklist=blocklist,
            block_email_subaddresses=block_email_subaddresses,
            block_disposable_email_domains=block_disposable_email_domains,
            request_options=request_options,
        )
        return _response.data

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
    ) -> OrganizationSettings:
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
        OrganizationSettings
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.instance_settings.instance_settings_update_organization_settings()


        asyncio.run(main())
        """
        _response = await self._raw_client.instance_settings_update_organization_settings(
            enabled=enabled,
            max_allowed_memberships=max_allowed_memberships,
            admin_delete_enabled=admin_delete_enabled,
            domains_enabled=domains_enabled,
            domains_enrollment_modes=domains_enrollment_modes,
            creator_role_id=creator_role_id,
            domains_default_role_id=domains_default_role_id,
            request_options=request_options,
        )
        return _response.data

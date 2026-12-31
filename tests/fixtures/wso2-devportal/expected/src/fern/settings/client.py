

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.application_attribute_list import ApplicationAttributeList
from ..types.settings import Settings
from .raw_client import AsyncRawSettingsClient, RawSettingsClient


class SettingsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSettingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSettingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSettingsClient
        """
        return self._raw_client

    def retreive_developer_portal_settings(
        self,
        *,
        organization_id: str,
        wso2tenant: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Settings:
        """
        Retreive Developer Portal settings

        Parameters
        ----------
        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Settings
            OK.
            Settings returned

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.settings.retreive_developer_portal_settings(
            organization_id="organizationId",
        )
        """
        _response = self._raw_client.retreive_developer_portal_settings(
            organization_id=organization_id, wso2tenant=wso2tenant, request_options=request_options
        )
        return _response.data

    def get_all_application_attributes_from_configuration(
        self,
        *,
        organization_id: str,
        if_none_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApplicationAttributeList:
        """
        This operation can be used to retrieve the application attributes from configuration. It will not return hidden attributes.

        Parameters
        ----------
        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        if_none_match : typing.Optional[str]
            Validator for conditional requests; based on the ETag of the formerly retrieved
            variant of the resourec.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApplicationAttributeList
            OK.
            Application attributes returned.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.settings.get_all_application_attributes_from_configuration(
            organization_id="organizationId",
        )
        """
        _response = self._raw_client.get_all_application_attributes_from_configuration(
            organization_id=organization_id, if_none_match=if_none_match, request_options=request_options
        )
        return _response.data


class AsyncSettingsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSettingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSettingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSettingsClient
        """
        return self._raw_client

    async def retreive_developer_portal_settings(
        self,
        *,
        organization_id: str,
        wso2tenant: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Settings:
        """
        Retreive Developer Portal settings

        Parameters
        ----------
        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Settings
            OK.
            Settings returned

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.settings.retreive_developer_portal_settings(
                organization_id="organizationId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.retreive_developer_portal_settings(
            organization_id=organization_id, wso2tenant=wso2tenant, request_options=request_options
        )
        return _response.data

    async def get_all_application_attributes_from_configuration(
        self,
        *,
        organization_id: str,
        if_none_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApplicationAttributeList:
        """
        This operation can be used to retrieve the application attributes from configuration. It will not return hidden attributes.

        Parameters
        ----------
        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        if_none_match : typing.Optional[str]
            Validator for conditional requests; based on the ETag of the formerly retrieved
            variant of the resourec.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApplicationAttributeList
            OK.
            Application attributes returned.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.settings.get_all_application_attributes_from_configuration(
                organization_id="organizationId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_application_attributes_from_configuration(
            organization_id=organization_id, if_none_match=if_none_match, request_options=request_options
        )
        return _response.data

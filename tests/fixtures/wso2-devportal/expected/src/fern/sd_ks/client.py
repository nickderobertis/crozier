

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawSdKsClient, RawSdKsClient


class SdKsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSdKsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSdKsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSdKsClient
        """
        return self._raw_client

    def generate_a_sdk_for_an_api(
        self,
        api_id: str,
        language: str,
        *,
        organization_id: str,
        wso2tenant: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        This operation can be used to generate SDKs (System Development Kits), for the APIs available in the API Developer Portal, for a requested development language.

        Parameters
        ----------
        api_id : str
            **API ID** consisting of the **UUID** of the API.

        language : str
            Programming language of the SDK that is required.

            Languages supported by default are **Java**, **Javascript**, **Android** and **JMeter**.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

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
        client.sd_ks.generate_a_sdk_for_an_api(
            api_id="apiId",
            language="language",
            organization_id="organizationId",
        )
        """
        _response = self._raw_client.generate_a_sdk_for_an_api(
            api_id, language, organization_id=organization_id, wso2tenant=wso2tenant, request_options=request_options
        )
        return _response.data

    def get_a_list_of_supported_sdk_languages(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        This operation will provide a list of programming languages that are supported by the swagger codegen library for generating System Development Kits (SDKs) for APIs available in the API Manager Developer Portal

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            OK.
            List of supported languages for generating SDKs.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.sd_ks.get_a_list_of_supported_sdk_languages()
        """
        _response = self._raw_client.get_a_list_of_supported_sdk_languages(request_options=request_options)
        return _response.data


class AsyncSdKsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSdKsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSdKsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSdKsClient
        """
        return self._raw_client

    async def generate_a_sdk_for_an_api(
        self,
        api_id: str,
        language: str,
        *,
        organization_id: str,
        wso2tenant: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        This operation can be used to generate SDKs (System Development Kits), for the APIs available in the API Developer Portal, for a requested development language.

        Parameters
        ----------
        api_id : str
            **API ID** consisting of the **UUID** of the API.

        language : str
            Programming language of the SDK that is required.

            Languages supported by default are **Java**, **Javascript**, **Android** and **JMeter**.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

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
            await client.sd_ks.generate_a_sdk_for_an_api(
                api_id="apiId",
                language="language",
                organization_id="organizationId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.generate_a_sdk_for_an_api(
            api_id, language, organization_id=organization_id, wso2tenant=wso2tenant, request_options=request_options
        )
        return _response.data

    async def get_a_list_of_supported_sdk_languages(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        This operation will provide a list of programming languages that are supported by the swagger codegen library for generating System Development Kits (SDKs) for APIs available in the API Manager Developer Portal

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            OK.
            List of supported languages for generating SDKs.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.sd_ks.get_a_list_of_supported_sdk_languages()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_a_list_of_supported_sdk_languages(request_options=request_options)
        return _response.data

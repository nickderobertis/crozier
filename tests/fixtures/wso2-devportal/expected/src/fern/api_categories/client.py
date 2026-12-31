

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.api_category_list import ApiCategoryList
from .raw_client import AsyncRawApiCategoriesClient, RawApiCategoriesClient


class ApiCategoriesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawApiCategoriesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawApiCategoriesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawApiCategoriesClient
        """
        return self._raw_client

    def get_all_api_categories(
        self,
        *,
        organization_id: str,
        wso2tenant: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiCategoryList:
        """
        Get all API categories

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
        ApiCategoryList
            OK.
            Categories returned

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.api_categories.get_all_api_categories(
            organization_id="organizationId",
        )
        """
        _response = self._raw_client.get_all_api_categories(
            organization_id=organization_id, wso2tenant=wso2tenant, request_options=request_options
        )
        return _response.data


class AsyncApiCategoriesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawApiCategoriesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawApiCategoriesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawApiCategoriesClient
        """
        return self._raw_client

    async def get_all_api_categories(
        self,
        *,
        organization_id: str,
        wso2tenant: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiCategoryList:
        """
        Get all API categories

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
        ApiCategoryList
            OK.
            Categories returned

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.api_categories.get_all_api_categories(
                organization_id="organizationId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_api_categories(
            organization_id=organization_id, wso2tenant=wso2tenant, request_options=request_options
        )
        return _response.data

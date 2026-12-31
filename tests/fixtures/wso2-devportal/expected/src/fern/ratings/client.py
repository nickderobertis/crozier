

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.rating import Rating
from ..types.rating_list import RatingList
from .raw_client import AsyncRawRatingsClient, RawRatingsClient


OMIT = typing.cast(typing.Any, ...)


class RatingsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawRatingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawRatingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawRatingsClient
        """
        return self._raw_client

    def retrieve_api_ratings(
        self,
        api_id: str,
        *,
        organization_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        wso2tenant: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RatingList:
        """
        This operation can be used to retrieve the list of ratings of an API.

        `X-WSO2-Tenant` header can be used to retrieve ratings of an API that belongs to a different tenant domain. If not specified super tenant will be used. If Authorization header is present in the request, the user's tenant associated with the access token will be used.

        Parameters
        ----------
        api_id : str
            **API ID** consisting of the **UUID** of the API.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        limit : typing.Optional[int]
            Maximum size of resource array to return.

        offset : typing.Optional[int]
            Starting point within the complete list of items qualified.

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RatingList
            OK.
            Rating list returned.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.ratings.retrieve_api_ratings(
            api_id="apiId",
            organization_id="organizationId",
        )
        """
        _response = self._raw_client.retrieve_api_ratings(
            api_id,
            organization_id=organization_id,
            limit=limit,
            offset=offset,
            wso2tenant=wso2tenant,
            request_options=request_options,
        )
        return _response.data

    def retrieve_api_rating_of_user(
        self,
        api_id: str,
        *,
        organization_id: str,
        wso2tenant: typing.Optional[str] = None,
        if_none_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Rating:
        """
        This operation can be used to get the user rating of an API.

        `X-WSO2-Tenant` header can be used to retrieve the logged in user rating of an API that belongs to a different tenant domain. If not specified super tenant will be used. If Authorization header is present in the request, the user's tenant associated with the access token will be used.

        Parameters
        ----------
        api_id : str
            **API ID** consisting of the **UUID** of the API.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        if_none_match : typing.Optional[str]
            Validator for conditional requests; based on the ETag of the formerly retrieved
            variant of the resourec.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Rating
            OK.
            Rating returned.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.ratings.retrieve_api_rating_of_user(
            api_id="apiId",
            organization_id="organizationId",
        )
        """
        _response = self._raw_client.retrieve_api_rating_of_user(
            api_id,
            organization_id=organization_id,
            wso2tenant=wso2tenant,
            if_none_match=if_none_match,
            request_options=request_options,
        )
        return _response.data

    def add_or_update_logged_in_users_rating_for_an_api(
        self,
        api_id_: str,
        *,
        organization_id: str,
        rating: int,
        wso2tenant: typing.Optional[str] = None,
        rating_id: typing.Optional[str] = OMIT,
        api_id: typing.Optional[str] = OMIT,
        rated_by: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Rating:
        """
        This operation can be used to add or update an API rating.

        `X-WSO2-Tenant` header can be used to add or update the logged in user rating of an API that belongs to a different tenant domain. If not specified super tenant will be used. If Authorization header is present in the request, the user's tenant associated with the access token will be used.

        Parameters
        ----------
        api_id_ : str
            **API ID** consisting of the **UUID** of the API.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        rating : int

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        rating_id : typing.Optional[str]

        api_id : typing.Optional[str]

        rated_by : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Rating
            OK.
            Successful response with the newly created or updated object as entity in the body.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.ratings.add_or_update_logged_in_users_rating_for_an_api(
            api_id_="apiId",
            organization_id="organizationId",
            rating=4,
        )
        """
        _response = self._raw_client.add_or_update_logged_in_users_rating_for_an_api(
            api_id_,
            organization_id=organization_id,
            rating=rating,
            wso2tenant=wso2tenant,
            rating_id=rating_id,
            api_id=api_id,
            rated_by=rated_by,
            request_options=request_options,
        )
        return _response.data

    def delete_user_api_rating(
        self,
        api_id: str,
        *,
        organization_id: str,
        wso2tenant: typing.Optional[str] = None,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        This operation can be used to delete logged in user API rating.

        `X-WSO2-Tenant` header can be used to delete the logged in user rating of an API that belongs to a different tenant domain. If not specified super tenant will be used. If Authorization header is present in the request, the user's tenant associated with the access token will be used.

        Parameters
        ----------
        api_id : str
            **API ID** consisting of the **UUID** of the API.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        if_match : typing.Optional[str]
            Validator for conditional requests; based on ETag.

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
        client.ratings.delete_user_api_rating(
            api_id="apiId",
            organization_id="organizationId",
        )
        """
        _response = self._raw_client.delete_user_api_rating(
            api_id,
            organization_id=organization_id,
            wso2tenant=wso2tenant,
            if_match=if_match,
            request_options=request_options,
        )
        return _response.data


class AsyncRatingsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawRatingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawRatingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawRatingsClient
        """
        return self._raw_client

    async def retrieve_api_ratings(
        self,
        api_id: str,
        *,
        organization_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        wso2tenant: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RatingList:
        """
        This operation can be used to retrieve the list of ratings of an API.

        `X-WSO2-Tenant` header can be used to retrieve ratings of an API that belongs to a different tenant domain. If not specified super tenant will be used. If Authorization header is present in the request, the user's tenant associated with the access token will be used.

        Parameters
        ----------
        api_id : str
            **API ID** consisting of the **UUID** of the API.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        limit : typing.Optional[int]
            Maximum size of resource array to return.

        offset : typing.Optional[int]
            Starting point within the complete list of items qualified.

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RatingList
            OK.
            Rating list returned.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.ratings.retrieve_api_ratings(
                api_id="apiId",
                organization_id="organizationId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.retrieve_api_ratings(
            api_id,
            organization_id=organization_id,
            limit=limit,
            offset=offset,
            wso2tenant=wso2tenant,
            request_options=request_options,
        )
        return _response.data

    async def retrieve_api_rating_of_user(
        self,
        api_id: str,
        *,
        organization_id: str,
        wso2tenant: typing.Optional[str] = None,
        if_none_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Rating:
        """
        This operation can be used to get the user rating of an API.

        `X-WSO2-Tenant` header can be used to retrieve the logged in user rating of an API that belongs to a different tenant domain. If not specified super tenant will be used. If Authorization header is present in the request, the user's tenant associated with the access token will be used.

        Parameters
        ----------
        api_id : str
            **API ID** consisting of the **UUID** of the API.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        if_none_match : typing.Optional[str]
            Validator for conditional requests; based on the ETag of the formerly retrieved
            variant of the resourec.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Rating
            OK.
            Rating returned.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.ratings.retrieve_api_rating_of_user(
                api_id="apiId",
                organization_id="organizationId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.retrieve_api_rating_of_user(
            api_id,
            organization_id=organization_id,
            wso2tenant=wso2tenant,
            if_none_match=if_none_match,
            request_options=request_options,
        )
        return _response.data

    async def add_or_update_logged_in_users_rating_for_an_api(
        self,
        api_id_: str,
        *,
        organization_id: str,
        rating: int,
        wso2tenant: typing.Optional[str] = None,
        rating_id: typing.Optional[str] = OMIT,
        api_id: typing.Optional[str] = OMIT,
        rated_by: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Rating:
        """
        This operation can be used to add or update an API rating.

        `X-WSO2-Tenant` header can be used to add or update the logged in user rating of an API that belongs to a different tenant domain. If not specified super tenant will be used. If Authorization header is present in the request, the user's tenant associated with the access token will be used.

        Parameters
        ----------
        api_id_ : str
            **API ID** consisting of the **UUID** of the API.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        rating : int

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        rating_id : typing.Optional[str]

        api_id : typing.Optional[str]

        rated_by : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Rating
            OK.
            Successful response with the newly created or updated object as entity in the body.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.ratings.add_or_update_logged_in_users_rating_for_an_api(
                api_id_="apiId",
                organization_id="organizationId",
                rating=4,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_or_update_logged_in_users_rating_for_an_api(
            api_id_,
            organization_id=organization_id,
            rating=rating,
            wso2tenant=wso2tenant,
            rating_id=rating_id,
            api_id=api_id,
            rated_by=rated_by,
            request_options=request_options,
        )
        return _response.data

    async def delete_user_api_rating(
        self,
        api_id: str,
        *,
        organization_id: str,
        wso2tenant: typing.Optional[str] = None,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        This operation can be used to delete logged in user API rating.

        `X-WSO2-Tenant` header can be used to delete the logged in user rating of an API that belongs to a different tenant domain. If not specified super tenant will be used. If Authorization header is present in the request, the user's tenant associated with the access token will be used.

        Parameters
        ----------
        api_id : str
            **API ID** consisting of the **UUID** of the API.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        if_match : typing.Optional[str]
            Validator for conditional requests; based on ETag.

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
            await client.ratings.delete_user_api_rating(
                api_id="apiId",
                organization_id="organizationId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_user_api_rating(
            api_id,
            organization_id=organization_id,
            wso2tenant=wso2tenant,
            if_match=if_match,
            request_options=request_options,
        )
        return _response.data

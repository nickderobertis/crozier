

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.application import Application
from ..types.application_key import ApplicationKey
from ..types.application_list import ApplicationList
from ..types.application_token_type import ApplicationTokenType
from ..types.scope_info import ScopeInfo
from ..types.workflow_response import WorkflowResponse
from .raw_client import AsyncRawApplicationsClient, RawApplicationsClient
from .types.get_applications_request_sort_by import GetApplicationsRequestSortBy
from .types.get_applications_request_sort_order import GetApplicationsRequestSortOrder


OMIT = typing.cast(typing.Any, ...)


class ApplicationsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawApplicationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawApplicationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawApplicationsClient
        """
        return self._raw_client

    def retrieve_search_applications(
        self,
        *,
        organization_id: str,
        group_id: typing.Optional[str] = None,
        query: typing.Optional[str] = None,
        sort_by: typing.Optional[GetApplicationsRequestSortBy] = None,
        sort_order: typing.Optional[GetApplicationsRequestSortOrder] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        if_none_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApplicationList:
        """
        This operation can be used to retrieve list of applications that is belonged to the user associated with the provided access token.

        Parameters
        ----------
        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        group_id : typing.Optional[str]
            Application Group Id

        query : typing.Optional[str]
            **Search condition**.

            You can search for an application by specifying the name as "query" attribute.

            Eg.
            "app1" will match an application if the name is exactly "app1".

            Currently this does not support wildcards. Given name must exactly match the application name.

        sort_by : typing.Optional[GetApplicationsRequestSortBy]

        sort_order : typing.Optional[GetApplicationsRequestSortOrder]

        limit : typing.Optional[int]
            Maximum size of resource array to return.

        offset : typing.Optional[int]
            Starting point within the complete list of items qualified.

        if_none_match : typing.Optional[str]
            Validator for conditional requests; based on the ETag of the formerly retrieved
            variant of the resourec.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApplicationList
            OK.
            Application list returned.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.applications.retrieve_search_applications(
            organization_id="organizationId",
        )
        """
        _response = self._raw_client.retrieve_search_applications(
            organization_id=organization_id,
            group_id=group_id,
            query=query,
            sort_by=sort_by,
            sort_order=sort_order,
            limit=limit,
            offset=offset,
            if_none_match=if_none_match,
            request_options=request_options,
        )
        return _response.data

    def create_a_new_application(
        self,
        *,
        organization_id: str,
        name: str,
        throttling_policy: str,
        application_id: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        token_type: typing.Optional[ApplicationTokenType] = OMIT,
        status: typing.Optional[str] = OMIT,
        groups: typing.Optional[typing.Sequence[str]] = OMIT,
        subscription_count: typing.Optional[int] = OMIT,
        keys: typing.Optional[typing.Sequence[ApplicationKey]] = OMIT,
        attributes: typing.Optional[typing.Dict[str, str]] = OMIT,
        subscription_scopes: typing.Optional[typing.Sequence[ScopeInfo]] = OMIT,
        owner: typing.Optional[str] = OMIT,
        hash_enabled: typing.Optional[bool] = OMIT,
        created_time: typing.Optional[str] = OMIT,
        updated_time: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Application:
        """
        This operation can be used to create a new application specifying the details of the application in the payload.

        Parameters
        ----------
        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        name : str

        throttling_policy : str

        application_id : typing.Optional[str]

        description : typing.Optional[str]

        token_type : typing.Optional[ApplicationTokenType]
            Type of the access token generated for this application.

            **OAUTH:** A UUID based access token
            **JWT:** A self-contained, signed JWT based access token which is issued by default.

        status : typing.Optional[str]

        groups : typing.Optional[typing.Sequence[str]]

        subscription_count : typing.Optional[int]

        keys : typing.Optional[typing.Sequence[ApplicationKey]]

        attributes : typing.Optional[typing.Dict[str, str]]

        subscription_scopes : typing.Optional[typing.Sequence[ScopeInfo]]

        owner : typing.Optional[str]
            Application created user

        hash_enabled : typing.Optional[bool]

        created_time : typing.Optional[str]

        updated_time : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Application
            Created.
            Successful response with the newly created object as entity in the body.
            Location header contains URL of newly created entity.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.applications.create_a_new_application(
            organization_id="organizationId",
            name="CalculatorApp",
            throttling_policy="Unlimited",
        )
        """
        _response = self._raw_client.create_a_new_application(
            organization_id=organization_id,
            name=name,
            throttling_policy=throttling_policy,
            application_id=application_id,
            description=description,
            token_type=token_type,
            status=status,
            groups=groups,
            subscription_count=subscription_count,
            keys=keys,
            attributes=attributes,
            subscription_scopes=subscription_scopes,
            owner=owner,
            hash_enabled=hash_enabled,
            created_time=created_time,
            updated_time=updated_time,
            request_options=request_options,
        )
        return _response.data

    def get_details_of_an_application(
        self,
        application_id: str,
        *,
        organization_id: str,
        if_none_match: typing.Optional[str] = None,
        wso2tenant: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Application:
        """
        This operation can be used to retrieve details of an individual application specifying the application id in the URI.

        Parameters
        ----------
        application_id : str
            Application Identifier consisting of the UUID of the Application.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        if_none_match : typing.Optional[str]
            Validator for conditional requests; based on the ETag of the formerly retrieved
            variant of the resourec.

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Application
            OK.
            Application returned.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.applications.get_details_of_an_application(
            application_id="applicationId",
            organization_id="organizationId",
        )
        """
        _response = self._raw_client.get_details_of_an_application(
            application_id,
            organization_id=organization_id,
            if_none_match=if_none_match,
            wso2tenant=wso2tenant,
            request_options=request_options,
        )
        return _response.data

    def update_an_application(
        self,
        application_id_: str,
        *,
        organization_id: str,
        name: str,
        throttling_policy: str,
        if_match: typing.Optional[str] = None,
        application_id: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        token_type: typing.Optional[ApplicationTokenType] = OMIT,
        status: typing.Optional[str] = OMIT,
        groups: typing.Optional[typing.Sequence[str]] = OMIT,
        subscription_count: typing.Optional[int] = OMIT,
        keys: typing.Optional[typing.Sequence[ApplicationKey]] = OMIT,
        attributes: typing.Optional[typing.Dict[str, str]] = OMIT,
        subscription_scopes: typing.Optional[typing.Sequence[ScopeInfo]] = OMIT,
        owner: typing.Optional[str] = OMIT,
        hash_enabled: typing.Optional[bool] = OMIT,
        created_time: typing.Optional[str] = OMIT,
        updated_time: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Application:
        """
        This operation can be used to update an application. Upon succesfull you will retrieve the updated application as the response.

        Parameters
        ----------
        application_id_ : str
            Application Identifier consisting of the UUID of the Application.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        name : str

        throttling_policy : str

        if_match : typing.Optional[str]
            Validator for conditional requests; based on ETag.

        application_id : typing.Optional[str]

        description : typing.Optional[str]

        token_type : typing.Optional[ApplicationTokenType]
            Type of the access token generated for this application.

            **OAUTH:** A UUID based access token
            **JWT:** A self-contained, signed JWT based access token which is issued by default.

        status : typing.Optional[str]

        groups : typing.Optional[typing.Sequence[str]]

        subscription_count : typing.Optional[int]

        keys : typing.Optional[typing.Sequence[ApplicationKey]]

        attributes : typing.Optional[typing.Dict[str, str]]

        subscription_scopes : typing.Optional[typing.Sequence[ScopeInfo]]

        owner : typing.Optional[str]
            Application created user

        hash_enabled : typing.Optional[bool]

        created_time : typing.Optional[str]

        updated_time : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Application
            OK.
            Application updated.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.applications.update_an_application(
            application_id_="applicationId",
            organization_id="organizationId",
            name="CalculatorApp",
            throttling_policy="Unlimited",
        )
        """
        _response = self._raw_client.update_an_application(
            application_id_,
            organization_id=organization_id,
            name=name,
            throttling_policy=throttling_policy,
            if_match=if_match,
            application_id=application_id,
            description=description,
            token_type=token_type,
            status=status,
            groups=groups,
            subscription_count=subscription_count,
            keys=keys,
            attributes=attributes,
            subscription_scopes=subscription_scopes,
            owner=owner,
            hash_enabled=hash_enabled,
            created_time=created_time,
            updated_time=updated_time,
            request_options=request_options,
        )
        return _response.data

    def remove_an_application(
        self,
        application_id: str,
        *,
        organization_id: str,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WorkflowResponse:
        """
        This operation can be used to remove an application specifying its id.

        Parameters
        ----------
        application_id : str
            Application Identifier consisting of the UUID of the Application.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        if_match : typing.Optional[str]
            Validator for conditional requests; based on ETag.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkflowResponse
            Accepted.
            The request has been accepted.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.applications.remove_an_application(
            application_id="applicationId",
            organization_id="organizationId",
        )
        """
        _response = self._raw_client.remove_an_application(
            application_id, organization_id=organization_id, if_match=if_match, request_options=request_options
        )
        return _response.data


class AsyncApplicationsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawApplicationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawApplicationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawApplicationsClient
        """
        return self._raw_client

    async def retrieve_search_applications(
        self,
        *,
        organization_id: str,
        group_id: typing.Optional[str] = None,
        query: typing.Optional[str] = None,
        sort_by: typing.Optional[GetApplicationsRequestSortBy] = None,
        sort_order: typing.Optional[GetApplicationsRequestSortOrder] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        if_none_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApplicationList:
        """
        This operation can be used to retrieve list of applications that is belonged to the user associated with the provided access token.

        Parameters
        ----------
        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        group_id : typing.Optional[str]
            Application Group Id

        query : typing.Optional[str]
            **Search condition**.

            You can search for an application by specifying the name as "query" attribute.

            Eg.
            "app1" will match an application if the name is exactly "app1".

            Currently this does not support wildcards. Given name must exactly match the application name.

        sort_by : typing.Optional[GetApplicationsRequestSortBy]

        sort_order : typing.Optional[GetApplicationsRequestSortOrder]

        limit : typing.Optional[int]
            Maximum size of resource array to return.

        offset : typing.Optional[int]
            Starting point within the complete list of items qualified.

        if_none_match : typing.Optional[str]
            Validator for conditional requests; based on the ETag of the formerly retrieved
            variant of the resourec.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApplicationList
            OK.
            Application list returned.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.applications.retrieve_search_applications(
                organization_id="organizationId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.retrieve_search_applications(
            organization_id=organization_id,
            group_id=group_id,
            query=query,
            sort_by=sort_by,
            sort_order=sort_order,
            limit=limit,
            offset=offset,
            if_none_match=if_none_match,
            request_options=request_options,
        )
        return _response.data

    async def create_a_new_application(
        self,
        *,
        organization_id: str,
        name: str,
        throttling_policy: str,
        application_id: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        token_type: typing.Optional[ApplicationTokenType] = OMIT,
        status: typing.Optional[str] = OMIT,
        groups: typing.Optional[typing.Sequence[str]] = OMIT,
        subscription_count: typing.Optional[int] = OMIT,
        keys: typing.Optional[typing.Sequence[ApplicationKey]] = OMIT,
        attributes: typing.Optional[typing.Dict[str, str]] = OMIT,
        subscription_scopes: typing.Optional[typing.Sequence[ScopeInfo]] = OMIT,
        owner: typing.Optional[str] = OMIT,
        hash_enabled: typing.Optional[bool] = OMIT,
        created_time: typing.Optional[str] = OMIT,
        updated_time: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Application:
        """
        This operation can be used to create a new application specifying the details of the application in the payload.

        Parameters
        ----------
        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        name : str

        throttling_policy : str

        application_id : typing.Optional[str]

        description : typing.Optional[str]

        token_type : typing.Optional[ApplicationTokenType]
            Type of the access token generated for this application.

            **OAUTH:** A UUID based access token
            **JWT:** A self-contained, signed JWT based access token which is issued by default.

        status : typing.Optional[str]

        groups : typing.Optional[typing.Sequence[str]]

        subscription_count : typing.Optional[int]

        keys : typing.Optional[typing.Sequence[ApplicationKey]]

        attributes : typing.Optional[typing.Dict[str, str]]

        subscription_scopes : typing.Optional[typing.Sequence[ScopeInfo]]

        owner : typing.Optional[str]
            Application created user

        hash_enabled : typing.Optional[bool]

        created_time : typing.Optional[str]

        updated_time : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Application
            Created.
            Successful response with the newly created object as entity in the body.
            Location header contains URL of newly created entity.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.applications.create_a_new_application(
                organization_id="organizationId",
                name="CalculatorApp",
                throttling_policy="Unlimited",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_a_new_application(
            organization_id=organization_id,
            name=name,
            throttling_policy=throttling_policy,
            application_id=application_id,
            description=description,
            token_type=token_type,
            status=status,
            groups=groups,
            subscription_count=subscription_count,
            keys=keys,
            attributes=attributes,
            subscription_scopes=subscription_scopes,
            owner=owner,
            hash_enabled=hash_enabled,
            created_time=created_time,
            updated_time=updated_time,
            request_options=request_options,
        )
        return _response.data

    async def get_details_of_an_application(
        self,
        application_id: str,
        *,
        organization_id: str,
        if_none_match: typing.Optional[str] = None,
        wso2tenant: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Application:
        """
        This operation can be used to retrieve details of an individual application specifying the application id in the URI.

        Parameters
        ----------
        application_id : str
            Application Identifier consisting of the UUID of the Application.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        if_none_match : typing.Optional[str]
            Validator for conditional requests; based on the ETag of the formerly retrieved
            variant of the resourec.

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Application
            OK.
            Application returned.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.applications.get_details_of_an_application(
                application_id="applicationId",
                organization_id="organizationId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_details_of_an_application(
            application_id,
            organization_id=organization_id,
            if_none_match=if_none_match,
            wso2tenant=wso2tenant,
            request_options=request_options,
        )
        return _response.data

    async def update_an_application(
        self,
        application_id_: str,
        *,
        organization_id: str,
        name: str,
        throttling_policy: str,
        if_match: typing.Optional[str] = None,
        application_id: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        token_type: typing.Optional[ApplicationTokenType] = OMIT,
        status: typing.Optional[str] = OMIT,
        groups: typing.Optional[typing.Sequence[str]] = OMIT,
        subscription_count: typing.Optional[int] = OMIT,
        keys: typing.Optional[typing.Sequence[ApplicationKey]] = OMIT,
        attributes: typing.Optional[typing.Dict[str, str]] = OMIT,
        subscription_scopes: typing.Optional[typing.Sequence[ScopeInfo]] = OMIT,
        owner: typing.Optional[str] = OMIT,
        hash_enabled: typing.Optional[bool] = OMIT,
        created_time: typing.Optional[str] = OMIT,
        updated_time: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Application:
        """
        This operation can be used to update an application. Upon succesfull you will retrieve the updated application as the response.

        Parameters
        ----------
        application_id_ : str
            Application Identifier consisting of the UUID of the Application.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        name : str

        throttling_policy : str

        if_match : typing.Optional[str]
            Validator for conditional requests; based on ETag.

        application_id : typing.Optional[str]

        description : typing.Optional[str]

        token_type : typing.Optional[ApplicationTokenType]
            Type of the access token generated for this application.

            **OAUTH:** A UUID based access token
            **JWT:** A self-contained, signed JWT based access token which is issued by default.

        status : typing.Optional[str]

        groups : typing.Optional[typing.Sequence[str]]

        subscription_count : typing.Optional[int]

        keys : typing.Optional[typing.Sequence[ApplicationKey]]

        attributes : typing.Optional[typing.Dict[str, str]]

        subscription_scopes : typing.Optional[typing.Sequence[ScopeInfo]]

        owner : typing.Optional[str]
            Application created user

        hash_enabled : typing.Optional[bool]

        created_time : typing.Optional[str]

        updated_time : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Application
            OK.
            Application updated.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.applications.update_an_application(
                application_id_="applicationId",
                organization_id="organizationId",
                name="CalculatorApp",
                throttling_policy="Unlimited",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_an_application(
            application_id_,
            organization_id=organization_id,
            name=name,
            throttling_policy=throttling_policy,
            if_match=if_match,
            application_id=application_id,
            description=description,
            token_type=token_type,
            status=status,
            groups=groups,
            subscription_count=subscription_count,
            keys=keys,
            attributes=attributes,
            subscription_scopes=subscription_scopes,
            owner=owner,
            hash_enabled=hash_enabled,
            created_time=created_time,
            updated_time=updated_time,
            request_options=request_options,
        )
        return _response.data

    async def remove_an_application(
        self,
        application_id: str,
        *,
        organization_id: str,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WorkflowResponse:
        """
        This operation can be used to remove an application specifying its id.

        Parameters
        ----------
        application_id : str
            Application Identifier consisting of the UUID of the Application.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        if_match : typing.Optional[str]
            Validator for conditional requests; based on ETag.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkflowResponse
            Accepted.
            The request has been accepted.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.applications.remove_an_application(
                application_id="applicationId",
                organization_id="organizationId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_an_application(
            application_id, organization_id=organization_id, if_match=if_match, request_options=request_options
        )
        return _response.data

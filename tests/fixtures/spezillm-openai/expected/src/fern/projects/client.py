

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.project import Project
from ..types.project_api_key import ProjectApiKey
from ..types.project_api_key_delete_response import ProjectApiKeyDeleteResponse
from ..types.project_api_key_list_response import ProjectApiKeyListResponse
from ..types.project_list_response import ProjectListResponse
from ..types.project_rate_limit import ProjectRateLimit
from ..types.project_rate_limit_list_response import ProjectRateLimitListResponse
from ..types.project_service_account import ProjectServiceAccount
from ..types.project_service_account_create_response import ProjectServiceAccountCreateResponse
from ..types.project_service_account_delete_response import ProjectServiceAccountDeleteResponse
from ..types.project_service_account_list_response import ProjectServiceAccountListResponse
from ..types.project_user import ProjectUser
from ..types.project_user_delete_response import ProjectUserDeleteResponse
from ..types.project_user_list_response import ProjectUserListResponse
from .raw_client import AsyncRawProjectsClient, RawProjectsClient
from .types.project_user_create_request_role import ProjectUserCreateRequestRole
from .types.project_user_update_request_role import ProjectUserUpdateRequestRole


OMIT = typing.cast(typing.Any, ...)


class ProjectsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawProjectsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawProjectsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawProjectsClient
        """
        return self._raw_client

    def list_projects(
        self,
        *,
        limit: typing.Optional[int] = None,
        after: typing.Optional[str] = None,
        include_archived: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProjectListResponse:
        """
        Parameters
        ----------
        limit : typing.Optional[int]
            A limit on the number of objects to be returned. Limit can range between 1 and 100, and the default is 20.

        after : typing.Optional[str]
            A cursor for use in pagination. `after` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with obj_foo, your subsequent call can include after=obj_foo in order to fetch the next page of the list.

        include_archived : typing.Optional[bool]
            If `true` returns all projects including those that have been `archived`. Archived projects are not included by default.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectListResponse
            Projects listed successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.projects.list_projects()
        """
        _response = self._raw_client.list_projects(
            limit=limit, after=after, include_archived=include_archived, request_options=request_options
        )
        return _response.data

    def create_project(self, *, name: str, request_options: typing.Optional[RequestOptions] = None) -> Project:
        """
        Parameters
        ----------
        name : str
            The friendly name of the project, this name appears in reports.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Project
            Project created successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.projects.create_project(
            name="name",
        )
        """
        _response = self._raw_client.create_project(name=name, request_options=request_options)
        return _response.data

    def retrieve_project(self, project_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Project:
        """
        Parameters
        ----------
        project_id : str
            The ID of the project.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Project
            Project retrieved successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.projects.retrieve_project(
            project_id="project_id",
        )
        """
        _response = self._raw_client.retrieve_project(project_id, request_options=request_options)
        return _response.data

    def modify_project(
        self, project_id: str, *, name: str, request_options: typing.Optional[RequestOptions] = None
    ) -> Project:
        """
        Parameters
        ----------
        project_id : str
            The ID of the project.

        name : str
            The updated name of the project, this name appears in reports.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Project
            Project updated successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.projects.modify_project(
            project_id="project_id",
            name="name",
        )
        """
        _response = self._raw_client.modify_project(project_id, name=name, request_options=request_options)
        return _response.data

    def list_project_api_keys(
        self,
        project_id: str,
        *,
        limit: typing.Optional[int] = None,
        after: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProjectApiKeyListResponse:
        """
        Parameters
        ----------
        project_id : str
            The ID of the project.

        limit : typing.Optional[int]
            A limit on the number of objects to be returned. Limit can range between 1 and 100, and the default is 20.

        after : typing.Optional[str]
            A cursor for use in pagination. `after` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with obj_foo, your subsequent call can include after=obj_foo in order to fetch the next page of the list.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectApiKeyListResponse
            Project API keys listed successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.projects.list_project_api_keys(
            project_id="project_id",
        )
        """
        _response = self._raw_client.list_project_api_keys(
            project_id, limit=limit, after=after, request_options=request_options
        )
        return _response.data

    def retrieve_project_api_key(
        self, project_id: str, key_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ProjectApiKey:
        """
        Parameters
        ----------
        project_id : str
            The ID of the project.

        key_id : str
            The ID of the API key.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectApiKey
            Project API key retrieved successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.projects.retrieve_project_api_key(
            project_id="project_id",
            key_id="key_id",
        )
        """
        _response = self._raw_client.retrieve_project_api_key(project_id, key_id, request_options=request_options)
        return _response.data

    def delete_project_api_key(
        self, project_id: str, key_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ProjectApiKeyDeleteResponse:
        """
        Parameters
        ----------
        project_id : str
            The ID of the project.

        key_id : str
            The ID of the API key.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectApiKeyDeleteResponse
            Project API key deleted successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.projects.delete_project_api_key(
            project_id="project_id",
            key_id="key_id",
        )
        """
        _response = self._raw_client.delete_project_api_key(project_id, key_id, request_options=request_options)
        return _response.data

    def archive_project(self, project_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Project:
        """
        Parameters
        ----------
        project_id : str
            The ID of the project.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Project
            Project archived successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.projects.archive_project(
            project_id="project_id",
        )
        """
        _response = self._raw_client.archive_project(project_id, request_options=request_options)
        return _response.data

    def list_project_rate_limits(
        self,
        project_id: str,
        *,
        limit: typing.Optional[int] = None,
        after: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProjectRateLimitListResponse:
        """
        Parameters
        ----------
        project_id : str
            The ID of the project.

        limit : typing.Optional[int]
            A limit on the number of objects to be returned. The default is 100.

        after : typing.Optional[str]
            A cursor for use in pagination. `after` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with obj_foo, your subsequent call can include after=obj_foo in order to fetch the next page of the list.

        before : typing.Optional[str]
            A cursor for use in pagination. `before` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, beginning with obj_foo, your subsequent call can include before=obj_foo in order to fetch the previous page of the list.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectRateLimitListResponse
            Project rate limits listed successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.projects.list_project_rate_limits(
            project_id="project_id",
        )
        """
        _response = self._raw_client.list_project_rate_limits(
            project_id, limit=limit, after=after, before=before, request_options=request_options
        )
        return _response.data

    def update_project_rate_limits(
        self,
        project_id: str,
        rate_limit_id: str,
        *,
        max_requests_per1minute: typing.Optional[int] = OMIT,
        max_tokens_per1minute: typing.Optional[int] = OMIT,
        max_images_per1minute: typing.Optional[int] = OMIT,
        max_audio_megabytes_per1minute: typing.Optional[int] = OMIT,
        max_requests_per1day: typing.Optional[int] = OMIT,
        batch1day_max_input_tokens: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProjectRateLimit:
        """
        Parameters
        ----------
        project_id : str
            The ID of the project.

        rate_limit_id : str
            The ID of the rate limit.

        max_requests_per1minute : typing.Optional[int]
            The maximum requests per minute.

        max_tokens_per1minute : typing.Optional[int]
            The maximum tokens per minute.

        max_images_per1minute : typing.Optional[int]
            The maximum images per minute. Only relevant for certain models.

        max_audio_megabytes_per1minute : typing.Optional[int]
            The maximum audio megabytes per minute. Only relevant for certain models.

        max_requests_per1day : typing.Optional[int]
            The maximum requests per day. Only relevant for certain models.

        batch1day_max_input_tokens : typing.Optional[int]
            The maximum batch input tokens per day. Only relevant for certain models.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectRateLimit
            Project rate limit updated successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.projects.update_project_rate_limits(
            project_id="project_id",
            rate_limit_id="rate_limit_id",
        )
        """
        _response = self._raw_client.update_project_rate_limits(
            project_id,
            rate_limit_id,
            max_requests_per1minute=max_requests_per1minute,
            max_tokens_per1minute=max_tokens_per1minute,
            max_images_per1minute=max_images_per1minute,
            max_audio_megabytes_per1minute=max_audio_megabytes_per1minute,
            max_requests_per1day=max_requests_per1day,
            batch1day_max_input_tokens=batch1day_max_input_tokens,
            request_options=request_options,
        )
        return _response.data

    def list_project_service_accounts(
        self,
        project_id: str,
        *,
        limit: typing.Optional[int] = None,
        after: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProjectServiceAccountListResponse:
        """
        Parameters
        ----------
        project_id : str
            The ID of the project.

        limit : typing.Optional[int]
            A limit on the number of objects to be returned. Limit can range between 1 and 100, and the default is 20.

        after : typing.Optional[str]
            A cursor for use in pagination. `after` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with obj_foo, your subsequent call can include after=obj_foo in order to fetch the next page of the list.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectServiceAccountListResponse
            Project service accounts listed successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.projects.list_project_service_accounts(
            project_id="project_id",
        )
        """
        _response = self._raw_client.list_project_service_accounts(
            project_id, limit=limit, after=after, request_options=request_options
        )
        return _response.data

    def create_project_service_account(
        self, project_id: str, *, name: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ProjectServiceAccountCreateResponse:
        """
        Parameters
        ----------
        project_id : str
            The ID of the project.

        name : str
            The name of the service account being created.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectServiceAccountCreateResponse
            Project service account created successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.projects.create_project_service_account(
            project_id="project_id",
            name="name",
        )
        """
        _response = self._raw_client.create_project_service_account(
            project_id, name=name, request_options=request_options
        )
        return _response.data

    def retrieve_project_service_account(
        self, project_id: str, service_account_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ProjectServiceAccount:
        """
        Parameters
        ----------
        project_id : str
            The ID of the project.

        service_account_id : str
            The ID of the service account.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectServiceAccount
            Project service account retrieved successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.projects.retrieve_project_service_account(
            project_id="project_id",
            service_account_id="service_account_id",
        )
        """
        _response = self._raw_client.retrieve_project_service_account(
            project_id, service_account_id, request_options=request_options
        )
        return _response.data

    def delete_project_service_account(
        self, project_id: str, service_account_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ProjectServiceAccountDeleteResponse:
        """
        Parameters
        ----------
        project_id : str
            The ID of the project.

        service_account_id : str
            The ID of the service account.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectServiceAccountDeleteResponse
            Project service account deleted successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.projects.delete_project_service_account(
            project_id="project_id",
            service_account_id="service_account_id",
        )
        """
        _response = self._raw_client.delete_project_service_account(
            project_id, service_account_id, request_options=request_options
        )
        return _response.data

    def list_project_users(
        self,
        project_id: str,
        *,
        limit: typing.Optional[int] = None,
        after: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProjectUserListResponse:
        """
        Parameters
        ----------
        project_id : str
            The ID of the project.

        limit : typing.Optional[int]
            A limit on the number of objects to be returned. Limit can range between 1 and 100, and the default is 20.

        after : typing.Optional[str]
            A cursor for use in pagination. `after` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with obj_foo, your subsequent call can include after=obj_foo in order to fetch the next page of the list.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectUserListResponse
            Project users listed successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.projects.list_project_users(
            project_id="project_id",
        )
        """
        _response = self._raw_client.list_project_users(
            project_id, limit=limit, after=after, request_options=request_options
        )
        return _response.data

    def create_project_user(
        self,
        project_id: str,
        *,
        user_id: str,
        role: ProjectUserCreateRequestRole,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProjectUser:
        """
        Parameters
        ----------
        project_id : str
            The ID of the project.

        user_id : str
            The ID of the user.

        role : ProjectUserCreateRequestRole
            `owner` or `member`

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectUser
            User added to project successfully.

        Examples
        --------
        from fern.projects import ProjectUserCreateRequestRole

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.projects.create_project_user(
            project_id="project_id",
            user_id="user_id",
            role=ProjectUserCreateRequestRole.OWNER,
        )
        """
        _response = self._raw_client.create_project_user(
            project_id, user_id=user_id, role=role, request_options=request_options
        )
        return _response.data

    def retrieve_project_user(
        self, project_id: str, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ProjectUser:
        """
        Parameters
        ----------
        project_id : str
            The ID of the project.

        user_id : str
            The ID of the user.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectUser
            Project user retrieved successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.projects.retrieve_project_user(
            project_id="project_id",
            user_id="user_id",
        )
        """
        _response = self._raw_client.retrieve_project_user(project_id, user_id, request_options=request_options)
        return _response.data

    def modify_project_user(
        self,
        project_id: str,
        user_id: str,
        *,
        role: ProjectUserUpdateRequestRole,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProjectUser:
        """
        Parameters
        ----------
        project_id : str
            The ID of the project.

        user_id : str
            The ID of the user.

        role : ProjectUserUpdateRequestRole
            `owner` or `member`

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectUser
            Project user's role updated successfully.

        Examples
        --------
        from fern.projects import ProjectUserUpdateRequestRole

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.projects.modify_project_user(
            project_id="project_id",
            user_id="user_id",
            role=ProjectUserUpdateRequestRole.OWNER,
        )
        """
        _response = self._raw_client.modify_project_user(
            project_id, user_id, role=role, request_options=request_options
        )
        return _response.data

    def delete_project_user(
        self, project_id: str, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ProjectUserDeleteResponse:
        """
        Parameters
        ----------
        project_id : str
            The ID of the project.

        user_id : str
            The ID of the user.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectUserDeleteResponse
            Project user deleted successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.projects.delete_project_user(
            project_id="project_id",
            user_id="user_id",
        )
        """
        _response = self._raw_client.delete_project_user(project_id, user_id, request_options=request_options)
        return _response.data


class AsyncProjectsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawProjectsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawProjectsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawProjectsClient
        """
        return self._raw_client

    async def list_projects(
        self,
        *,
        limit: typing.Optional[int] = None,
        after: typing.Optional[str] = None,
        include_archived: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProjectListResponse:
        """
        Parameters
        ----------
        limit : typing.Optional[int]
            A limit on the number of objects to be returned. Limit can range between 1 and 100, and the default is 20.

        after : typing.Optional[str]
            A cursor for use in pagination. `after` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with obj_foo, your subsequent call can include after=obj_foo in order to fetch the next page of the list.

        include_archived : typing.Optional[bool]
            If `true` returns all projects including those that have been `archived`. Archived projects are not included by default.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectListResponse
            Projects listed successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.projects.list_projects()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_projects(
            limit=limit, after=after, include_archived=include_archived, request_options=request_options
        )
        return _response.data

    async def create_project(self, *, name: str, request_options: typing.Optional[RequestOptions] = None) -> Project:
        """
        Parameters
        ----------
        name : str
            The friendly name of the project, this name appears in reports.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Project
            Project created successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.projects.create_project(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_project(name=name, request_options=request_options)
        return _response.data

    async def retrieve_project(
        self, project_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Project:
        """
        Parameters
        ----------
        project_id : str
            The ID of the project.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Project
            Project retrieved successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.projects.retrieve_project(
                project_id="project_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.retrieve_project(project_id, request_options=request_options)
        return _response.data

    async def modify_project(
        self, project_id: str, *, name: str, request_options: typing.Optional[RequestOptions] = None
    ) -> Project:
        """
        Parameters
        ----------
        project_id : str
            The ID of the project.

        name : str
            The updated name of the project, this name appears in reports.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Project
            Project updated successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.projects.modify_project(
                project_id="project_id",
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.modify_project(project_id, name=name, request_options=request_options)
        return _response.data

    async def list_project_api_keys(
        self,
        project_id: str,
        *,
        limit: typing.Optional[int] = None,
        after: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProjectApiKeyListResponse:
        """
        Parameters
        ----------
        project_id : str
            The ID of the project.

        limit : typing.Optional[int]
            A limit on the number of objects to be returned. Limit can range between 1 and 100, and the default is 20.

        after : typing.Optional[str]
            A cursor for use in pagination. `after` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with obj_foo, your subsequent call can include after=obj_foo in order to fetch the next page of the list.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectApiKeyListResponse
            Project API keys listed successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.projects.list_project_api_keys(
                project_id="project_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_project_api_keys(
            project_id, limit=limit, after=after, request_options=request_options
        )
        return _response.data

    async def retrieve_project_api_key(
        self, project_id: str, key_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ProjectApiKey:
        """
        Parameters
        ----------
        project_id : str
            The ID of the project.

        key_id : str
            The ID of the API key.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectApiKey
            Project API key retrieved successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.projects.retrieve_project_api_key(
                project_id="project_id",
                key_id="key_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.retrieve_project_api_key(project_id, key_id, request_options=request_options)
        return _response.data

    async def delete_project_api_key(
        self, project_id: str, key_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ProjectApiKeyDeleteResponse:
        """
        Parameters
        ----------
        project_id : str
            The ID of the project.

        key_id : str
            The ID of the API key.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectApiKeyDeleteResponse
            Project API key deleted successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.projects.delete_project_api_key(
                project_id="project_id",
                key_id="key_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_project_api_key(project_id, key_id, request_options=request_options)
        return _response.data

    async def archive_project(
        self, project_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Project:
        """
        Parameters
        ----------
        project_id : str
            The ID of the project.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Project
            Project archived successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.projects.archive_project(
                project_id="project_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.archive_project(project_id, request_options=request_options)
        return _response.data

    async def list_project_rate_limits(
        self,
        project_id: str,
        *,
        limit: typing.Optional[int] = None,
        after: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProjectRateLimitListResponse:
        """
        Parameters
        ----------
        project_id : str
            The ID of the project.

        limit : typing.Optional[int]
            A limit on the number of objects to be returned. The default is 100.

        after : typing.Optional[str]
            A cursor for use in pagination. `after` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with obj_foo, your subsequent call can include after=obj_foo in order to fetch the next page of the list.

        before : typing.Optional[str]
            A cursor for use in pagination. `before` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, beginning with obj_foo, your subsequent call can include before=obj_foo in order to fetch the previous page of the list.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectRateLimitListResponse
            Project rate limits listed successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.projects.list_project_rate_limits(
                project_id="project_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_project_rate_limits(
            project_id, limit=limit, after=after, before=before, request_options=request_options
        )
        return _response.data

    async def update_project_rate_limits(
        self,
        project_id: str,
        rate_limit_id: str,
        *,
        max_requests_per1minute: typing.Optional[int] = OMIT,
        max_tokens_per1minute: typing.Optional[int] = OMIT,
        max_images_per1minute: typing.Optional[int] = OMIT,
        max_audio_megabytes_per1minute: typing.Optional[int] = OMIT,
        max_requests_per1day: typing.Optional[int] = OMIT,
        batch1day_max_input_tokens: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProjectRateLimit:
        """
        Parameters
        ----------
        project_id : str
            The ID of the project.

        rate_limit_id : str
            The ID of the rate limit.

        max_requests_per1minute : typing.Optional[int]
            The maximum requests per minute.

        max_tokens_per1minute : typing.Optional[int]
            The maximum tokens per minute.

        max_images_per1minute : typing.Optional[int]
            The maximum images per minute. Only relevant for certain models.

        max_audio_megabytes_per1minute : typing.Optional[int]
            The maximum audio megabytes per minute. Only relevant for certain models.

        max_requests_per1day : typing.Optional[int]
            The maximum requests per day. Only relevant for certain models.

        batch1day_max_input_tokens : typing.Optional[int]
            The maximum batch input tokens per day. Only relevant for certain models.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectRateLimit
            Project rate limit updated successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.projects.update_project_rate_limits(
                project_id="project_id",
                rate_limit_id="rate_limit_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_project_rate_limits(
            project_id,
            rate_limit_id,
            max_requests_per1minute=max_requests_per1minute,
            max_tokens_per1minute=max_tokens_per1minute,
            max_images_per1minute=max_images_per1minute,
            max_audio_megabytes_per1minute=max_audio_megabytes_per1minute,
            max_requests_per1day=max_requests_per1day,
            batch1day_max_input_tokens=batch1day_max_input_tokens,
            request_options=request_options,
        )
        return _response.data

    async def list_project_service_accounts(
        self,
        project_id: str,
        *,
        limit: typing.Optional[int] = None,
        after: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProjectServiceAccountListResponse:
        """
        Parameters
        ----------
        project_id : str
            The ID of the project.

        limit : typing.Optional[int]
            A limit on the number of objects to be returned. Limit can range between 1 and 100, and the default is 20.

        after : typing.Optional[str]
            A cursor for use in pagination. `after` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with obj_foo, your subsequent call can include after=obj_foo in order to fetch the next page of the list.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectServiceAccountListResponse
            Project service accounts listed successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.projects.list_project_service_accounts(
                project_id="project_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_project_service_accounts(
            project_id, limit=limit, after=after, request_options=request_options
        )
        return _response.data

    async def create_project_service_account(
        self, project_id: str, *, name: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ProjectServiceAccountCreateResponse:
        """
        Parameters
        ----------
        project_id : str
            The ID of the project.

        name : str
            The name of the service account being created.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectServiceAccountCreateResponse
            Project service account created successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.projects.create_project_service_account(
                project_id="project_id",
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_project_service_account(
            project_id, name=name, request_options=request_options
        )
        return _response.data

    async def retrieve_project_service_account(
        self, project_id: str, service_account_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ProjectServiceAccount:
        """
        Parameters
        ----------
        project_id : str
            The ID of the project.

        service_account_id : str
            The ID of the service account.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectServiceAccount
            Project service account retrieved successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.projects.retrieve_project_service_account(
                project_id="project_id",
                service_account_id="service_account_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.retrieve_project_service_account(
            project_id, service_account_id, request_options=request_options
        )
        return _response.data

    async def delete_project_service_account(
        self, project_id: str, service_account_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ProjectServiceAccountDeleteResponse:
        """
        Parameters
        ----------
        project_id : str
            The ID of the project.

        service_account_id : str
            The ID of the service account.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectServiceAccountDeleteResponse
            Project service account deleted successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.projects.delete_project_service_account(
                project_id="project_id",
                service_account_id="service_account_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_project_service_account(
            project_id, service_account_id, request_options=request_options
        )
        return _response.data

    async def list_project_users(
        self,
        project_id: str,
        *,
        limit: typing.Optional[int] = None,
        after: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProjectUserListResponse:
        """
        Parameters
        ----------
        project_id : str
            The ID of the project.

        limit : typing.Optional[int]
            A limit on the number of objects to be returned. Limit can range between 1 and 100, and the default is 20.

        after : typing.Optional[str]
            A cursor for use in pagination. `after` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with obj_foo, your subsequent call can include after=obj_foo in order to fetch the next page of the list.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectUserListResponse
            Project users listed successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.projects.list_project_users(
                project_id="project_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_project_users(
            project_id, limit=limit, after=after, request_options=request_options
        )
        return _response.data

    async def create_project_user(
        self,
        project_id: str,
        *,
        user_id: str,
        role: ProjectUserCreateRequestRole,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProjectUser:
        """
        Parameters
        ----------
        project_id : str
            The ID of the project.

        user_id : str
            The ID of the user.

        role : ProjectUserCreateRequestRole
            `owner` or `member`

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectUser
            User added to project successfully.

        Examples
        --------
        import asyncio

        from fern.projects import ProjectUserCreateRequestRole

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.projects.create_project_user(
                project_id="project_id",
                user_id="user_id",
                role=ProjectUserCreateRequestRole.OWNER,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_project_user(
            project_id, user_id=user_id, role=role, request_options=request_options
        )
        return _response.data

    async def retrieve_project_user(
        self, project_id: str, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ProjectUser:
        """
        Parameters
        ----------
        project_id : str
            The ID of the project.

        user_id : str
            The ID of the user.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectUser
            Project user retrieved successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.projects.retrieve_project_user(
                project_id="project_id",
                user_id="user_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.retrieve_project_user(project_id, user_id, request_options=request_options)
        return _response.data

    async def modify_project_user(
        self,
        project_id: str,
        user_id: str,
        *,
        role: ProjectUserUpdateRequestRole,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProjectUser:
        """
        Parameters
        ----------
        project_id : str
            The ID of the project.

        user_id : str
            The ID of the user.

        role : ProjectUserUpdateRequestRole
            `owner` or `member`

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectUser
            Project user's role updated successfully.

        Examples
        --------
        import asyncio

        from fern.projects import ProjectUserUpdateRequestRole

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.projects.modify_project_user(
                project_id="project_id",
                user_id="user_id",
                role=ProjectUserUpdateRequestRole.OWNER,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.modify_project_user(
            project_id, user_id, role=role, request_options=request_options
        )
        return _response.data

    async def delete_project_user(
        self, project_id: str, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ProjectUserDeleteResponse:
        """
        Parameters
        ----------
        project_id : str
            The ID of the project.

        user_id : str
            The ID of the user.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectUserDeleteResponse
            Project user deleted successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.projects.delete_project_user(
                project_id="project_id",
                user_id="user_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_project_user(project_id, user_id, request_options=request_options)
        return _response.data

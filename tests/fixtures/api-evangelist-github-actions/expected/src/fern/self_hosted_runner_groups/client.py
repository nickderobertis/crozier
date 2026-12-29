

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.runner_group import RunnerGroup
from .raw_client import AsyncRawSelfHostedRunnerGroupsClient, RawSelfHostedRunnerGroupsClient
from .types.create_self_hosted_runner_group_for_org_request_visibility import (
    CreateSelfHostedRunnerGroupForOrgRequestVisibility,
)
from .types.list_self_hosted_runner_groups_for_org_response import ListSelfHostedRunnerGroupsForOrgResponse
from .types.update_self_hosted_runner_group_for_org_request_visibility import (
    UpdateSelfHostedRunnerGroupForOrgRequestVisibility,
)


OMIT = typing.cast(typing.Any, ...)


class SelfHostedRunnerGroupsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSelfHostedRunnerGroupsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSelfHostedRunnerGroupsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSelfHostedRunnerGroupsClient
        """
        return self._raw_client

    def list_self_hosted_runner_groups_for_org(
        self,
        org: str,
        *,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListSelfHostedRunnerGroupsForOrgResponse:
        """
        Lists all self-hosted runner groups configured in an organization.

        Parameters
        ----------
        org : str
            The organization name.

        per_page : typing.Optional[int]
            The number of results per page (max 100).

        page : typing.Optional[int]
            The page number of the results to fetch.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListSelfHostedRunnerGroupsForOrgResponse
            Successfully retrieved runner groups

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.self_hosted_runner_groups.list_self_hosted_runner_groups_for_org(
            org="org",
        )
        """
        _response = self._raw_client.list_self_hosted_runner_groups_for_org(
            org, per_page=per_page, page=page, request_options=request_options
        )
        return _response.data

    def create_self_hosted_runner_group_for_org(
        self,
        org: str,
        *,
        name: str,
        visibility: typing.Optional[CreateSelfHostedRunnerGroupForOrgRequestVisibility] = OMIT,
        selected_repository_ids: typing.Optional[typing.Sequence[int]] = OMIT,
        runners: typing.Optional[typing.Sequence[int]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RunnerGroup:
        """
        Creates a new self-hosted runner group for an organization.

        Parameters
        ----------
        org : str
            The organization name.

        name : str

        visibility : typing.Optional[CreateSelfHostedRunnerGroupForOrgRequestVisibility]

        selected_repository_ids : typing.Optional[typing.Sequence[int]]

        runners : typing.Optional[typing.Sequence[int]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunnerGroup
            Successfully created runner group

        Examples
        --------
        from fern.self_hosted_runner_groups import (
            CreateSelfHostedRunnerGroupForOrgRequestVisibility,
        )

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.self_hosted_runner_groups.create_self_hosted_runner_group_for_org(
            org="org",
            name="Example Title",
            visibility=CreateSelfHostedRunnerGroupForOrgRequestVisibility.SELECTED,
            selected_repository_ids=[10],
            runners=[10],
        )
        """
        _response = self._raw_client.create_self_hosted_runner_group_for_org(
            org,
            name=name,
            visibility=visibility,
            selected_repository_ids=selected_repository_ids,
            runners=runners,
            request_options=request_options,
        )
        return _response.data

    def get_self_hosted_runner_group_for_org(
        self, org: str, runner_group_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> RunnerGroup:
        """
        Gets a specific self-hosted runner group for an organization.

        Parameters
        ----------
        org : str
            The organization name.

        runner_group_id : int
            Unique identifier of the self-hosted runner group.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunnerGroup
            Successfully retrieved runner group

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.self_hosted_runner_groups.get_self_hosted_runner_group_for_org(
            org="org",
            runner_group_id=1,
        )
        """
        _response = self._raw_client.get_self_hosted_runner_group_for_org(
            org, runner_group_id, request_options=request_options
        )
        return _response.data

    def delete_self_hosted_runner_group_from_org(
        self, org: str, runner_group_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Deletes a self-hosted runner group from an organization.

        Parameters
        ----------
        org : str
            The organization name.

        runner_group_id : int
            Unique identifier of the self-hosted runner group.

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
        client.self_hosted_runner_groups.delete_self_hosted_runner_group_from_org(
            org="org",
            runner_group_id=1,
        )
        """
        _response = self._raw_client.delete_self_hosted_runner_group_from_org(
            org, runner_group_id, request_options=request_options
        )
        return _response.data

    def update_self_hosted_runner_group_for_org(
        self,
        org: str,
        runner_group_id: int,
        *,
        name: str,
        visibility: typing.Optional[UpdateSelfHostedRunnerGroupForOrgRequestVisibility] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RunnerGroup:
        """
        Updates the name and visibility of a self-hosted runner group in an organization.

        Parameters
        ----------
        org : str
            The organization name.

        runner_group_id : int
            Unique identifier of the self-hosted runner group.

        name : str

        visibility : typing.Optional[UpdateSelfHostedRunnerGroupForOrgRequestVisibility]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunnerGroup
            Successfully updated runner group

        Examples
        --------
        from fern.self_hosted_runner_groups import (
            UpdateSelfHostedRunnerGroupForOrgRequestVisibility,
        )

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.self_hosted_runner_groups.update_self_hosted_runner_group_for_org(
            org="org",
            runner_group_id=1,
            name="Example Title",
            visibility=UpdateSelfHostedRunnerGroupForOrgRequestVisibility.SELECTED,
        )
        """
        _response = self._raw_client.update_self_hosted_runner_group_for_org(
            org, runner_group_id, name=name, visibility=visibility, request_options=request_options
        )
        return _response.data


class AsyncSelfHostedRunnerGroupsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSelfHostedRunnerGroupsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSelfHostedRunnerGroupsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSelfHostedRunnerGroupsClient
        """
        return self._raw_client

    async def list_self_hosted_runner_groups_for_org(
        self,
        org: str,
        *,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListSelfHostedRunnerGroupsForOrgResponse:
        """
        Lists all self-hosted runner groups configured in an organization.

        Parameters
        ----------
        org : str
            The organization name.

        per_page : typing.Optional[int]
            The number of results per page (max 100).

        page : typing.Optional[int]
            The page number of the results to fetch.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListSelfHostedRunnerGroupsForOrgResponse
            Successfully retrieved runner groups

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.self_hosted_runner_groups.list_self_hosted_runner_groups_for_org(
                org="org",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_self_hosted_runner_groups_for_org(
            org, per_page=per_page, page=page, request_options=request_options
        )
        return _response.data

    async def create_self_hosted_runner_group_for_org(
        self,
        org: str,
        *,
        name: str,
        visibility: typing.Optional[CreateSelfHostedRunnerGroupForOrgRequestVisibility] = OMIT,
        selected_repository_ids: typing.Optional[typing.Sequence[int]] = OMIT,
        runners: typing.Optional[typing.Sequence[int]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RunnerGroup:
        """
        Creates a new self-hosted runner group for an organization.

        Parameters
        ----------
        org : str
            The organization name.

        name : str

        visibility : typing.Optional[CreateSelfHostedRunnerGroupForOrgRequestVisibility]

        selected_repository_ids : typing.Optional[typing.Sequence[int]]

        runners : typing.Optional[typing.Sequence[int]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunnerGroup
            Successfully created runner group

        Examples
        --------
        import asyncio

        from fern.self_hosted_runner_groups import (
            CreateSelfHostedRunnerGroupForOrgRequestVisibility,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.self_hosted_runner_groups.create_self_hosted_runner_group_for_org(
                org="org",
                name="Example Title",
                visibility=CreateSelfHostedRunnerGroupForOrgRequestVisibility.SELECTED,
                selected_repository_ids=[10],
                runners=[10],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_self_hosted_runner_group_for_org(
            org,
            name=name,
            visibility=visibility,
            selected_repository_ids=selected_repository_ids,
            runners=runners,
            request_options=request_options,
        )
        return _response.data

    async def get_self_hosted_runner_group_for_org(
        self, org: str, runner_group_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> RunnerGroup:
        """
        Gets a specific self-hosted runner group for an organization.

        Parameters
        ----------
        org : str
            The organization name.

        runner_group_id : int
            Unique identifier of the self-hosted runner group.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunnerGroup
            Successfully retrieved runner group

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.self_hosted_runner_groups.get_self_hosted_runner_group_for_org(
                org="org",
                runner_group_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_self_hosted_runner_group_for_org(
            org, runner_group_id, request_options=request_options
        )
        return _response.data

    async def delete_self_hosted_runner_group_from_org(
        self, org: str, runner_group_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Deletes a self-hosted runner group from an organization.

        Parameters
        ----------
        org : str
            The organization name.

        runner_group_id : int
            Unique identifier of the self-hosted runner group.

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
            await client.self_hosted_runner_groups.delete_self_hosted_runner_group_from_org(
                org="org",
                runner_group_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_self_hosted_runner_group_from_org(
            org, runner_group_id, request_options=request_options
        )
        return _response.data

    async def update_self_hosted_runner_group_for_org(
        self,
        org: str,
        runner_group_id: int,
        *,
        name: str,
        visibility: typing.Optional[UpdateSelfHostedRunnerGroupForOrgRequestVisibility] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RunnerGroup:
        """
        Updates the name and visibility of a self-hosted runner group in an organization.

        Parameters
        ----------
        org : str
            The organization name.

        runner_group_id : int
            Unique identifier of the self-hosted runner group.

        name : str

        visibility : typing.Optional[UpdateSelfHostedRunnerGroupForOrgRequestVisibility]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunnerGroup
            Successfully updated runner group

        Examples
        --------
        import asyncio

        from fern.self_hosted_runner_groups import (
            UpdateSelfHostedRunnerGroupForOrgRequestVisibility,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.self_hosted_runner_groups.update_self_hosted_runner_group_for_org(
                org="org",
                runner_group_id=1,
                name="Example Title",
                visibility=UpdateSelfHostedRunnerGroupForOrgRequestVisibility.SELECTED,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_self_hosted_runner_group_for_org(
            org, runner_group_id, name=name, visibility=visibility, request_options=request_options
        )
        return _response.data

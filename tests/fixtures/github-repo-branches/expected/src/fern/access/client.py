

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.branch_restriction_policy import BranchRestrictionPolicy
from ..types.integration import Integration
from ..types.simple_user import SimpleUser
from ..types.team import Team
from .raw_client import AsyncRawAccessClient, RawAccessClient
from .types.add_app_access_restrictions_request_body import AddAppAccessRestrictionsRequestBody
from .types.add_team_access_restrictions_request_body import AddTeamAccessRestrictionsRequestBody
from .types.add_user_access_restrictions_request_body import AddUserAccessRestrictionsRequestBody
from .types.remove_app_access_restrictions_request_body import RemoveAppAccessRestrictionsRequestBody
from .types.remove_team_access_restrictions_request_body import RemoveTeamAccessRestrictionsRequestBody
from .types.remove_user_access_restrictions_request_body import RemoveUserAccessRestrictionsRequestBody
from .types.set_app_access_restrictions_request_body import SetAppAccessRestrictionsRequestBody
from .types.set_team_access_restrictions_request_body import SetTeamAccessRestrictionsRequestBody
from .types.set_user_access_restrictions_request_body import SetUserAccessRestrictionsRequestBody


OMIT = typing.cast(typing.Any, ...)


class AccessClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAccessClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAccessClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAccessClient
        """
        return self._raw_client

    def get_access_restrictions(
        self, owner: str, repo: str, branch: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BranchRestrictionPolicy:
        """
        Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.

        Lists who has access to this protected branch.

        **Note**: Users, apps, and teams `restrictions` are only available for organization-owned repositories.

        Parameters
        ----------
        owner : str
            The account owner of the repository. The name is not case sensitive.

        repo : str
            The name of the repository without the `.git` extension. The name is not case sensitive.

        branch : str
            The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BranchRestrictionPolicy
            Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.access.get_access_restrictions(
            owner="owner",
            repo="repo",
            branch="branch",
        )
        """
        _response = self._raw_client.get_access_restrictions(owner, repo, branch, request_options=request_options)
        return _response.data

    def delete_access_restrictions(
        self, owner: str, repo: str, branch: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.

        Disables the ability to restrict who can push to this branch.

        Parameters
        ----------
        owner : str
            The account owner of the repository. The name is not case sensitive.

        repo : str
            The name of the repository without the `.git` extension. The name is not case sensitive.

        branch : str
            The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).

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
        client.access.delete_access_restrictions(
            owner="owner",
            repo="repo",
            branch="branch",
        )
        """
        _response = self._raw_client.delete_access_restrictions(owner, repo, branch, request_options=request_options)
        return _response.data

    def get_apps_with_access_to_the_protected_branch(
        self, owner: str, repo: str, branch: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Integration]:
        """
        Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.

        Lists the GitHub Apps that have push access to this branch. Only GitHub Apps that are installed on the repository and that have been granted write access to the repository contents can be added as authorized actors on a protected branch.

        Parameters
        ----------
        owner : str
            The account owner of the repository. The name is not case sensitive.

        repo : str
            The name of the repository without the `.git` extension. The name is not case sensitive.

        branch : str
            The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Integration]
            Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.access.get_apps_with_access_to_the_protected_branch(
            owner="owner",
            repo="repo",
            branch="branch",
        )
        """
        _response = self._raw_client.get_apps_with_access_to_the_protected_branch(
            owner, repo, branch, request_options=request_options
        )
        return _response.data

    def add_app_access_restrictions(
        self,
        owner: str,
        repo: str,
        branch: str,
        *,
        request: AddAppAccessRestrictionsRequestBody,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Integration]:
        """
        Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.

        Grants the specified apps push access for this branch. Only GitHub Apps that are installed on the repository and that have been granted write access to the repository contents can be added as authorized actors on a protected branch.

        Parameters
        ----------
        owner : str
            The account owner of the repository. The name is not case sensitive.

        repo : str
            The name of the repository without the `.git` extension. The name is not case sensitive.

        branch : str
            The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).

        request : AddAppAccessRestrictionsRequestBody

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Integration]
            Response

        Examples
        --------
        from fern.access import AddAppAccessRestrictionsRequestBodyApps

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.access.add_app_access_restrictions(
            owner="owner",
            repo="repo",
            branch="branch",
            request=AddAppAccessRestrictionsRequestBodyApps(
                apps=["octoapp"],
            ),
        )
        """
        _response = self._raw_client.add_app_access_restrictions(
            owner, repo, branch, request=request, request_options=request_options
        )
        return _response.data

    def set_app_access_restrictions(
        self,
        owner: str,
        repo: str,
        branch: str,
        *,
        request: SetAppAccessRestrictionsRequestBody,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Integration]:
        """
        Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.

        Replaces the list of apps that have push access to this branch. This removes all apps that previously had push access and grants push access to the new list of apps. Only GitHub Apps that are installed on the repository and that have been granted write access to the repository contents can be added as authorized actors on a protected branch.

        Parameters
        ----------
        owner : str
            The account owner of the repository. The name is not case sensitive.

        repo : str
            The name of the repository without the `.git` extension. The name is not case sensitive.

        branch : str
            The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).

        request : SetAppAccessRestrictionsRequestBody

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Integration]
            Response

        Examples
        --------
        from fern.access import SetAppAccessRestrictionsRequestBodyApps

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.access.set_app_access_restrictions(
            owner="owner",
            repo="repo",
            branch="branch",
            request=SetAppAccessRestrictionsRequestBodyApps(
                apps=["octoapp"],
            ),
        )
        """
        _response = self._raw_client.set_app_access_restrictions(
            owner, repo, branch, request=request, request_options=request_options
        )
        return _response.data

    def remove_app_access_restrictions(
        self,
        owner: str,
        repo: str,
        branch: str,
        *,
        request: RemoveAppAccessRestrictionsRequestBody,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Integration]:
        """
        Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.

        Removes the ability of an app to push to this branch. Only GitHub Apps that are installed on the repository and that have been granted write access to the repository contents can be added as authorized actors on a protected branch.

        Parameters
        ----------
        owner : str
            The account owner of the repository. The name is not case sensitive.

        repo : str
            The name of the repository without the `.git` extension. The name is not case sensitive.

        branch : str
            The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).

        request : RemoveAppAccessRestrictionsRequestBody

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Integration]
            Response

        Examples
        --------
        from fern.access import RemoveAppAccessRestrictionsRequestBodyApps

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.access.remove_app_access_restrictions(
            owner="owner",
            repo="repo",
            branch="branch",
            request=RemoveAppAccessRestrictionsRequestBodyApps(
                apps=["my-app"],
            ),
        )
        """
        _response = self._raw_client.remove_app_access_restrictions(
            owner, repo, branch, request=request, request_options=request_options
        )
        return _response.data

    def get_teams_with_access_to_the_protected_branch(
        self, owner: str, repo: str, branch: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Team]:
        """
        Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.

        Lists the teams who have push access to this branch. The list includes child teams.

        Parameters
        ----------
        owner : str
            The account owner of the repository. The name is not case sensitive.

        repo : str
            The name of the repository without the `.git` extension. The name is not case sensitive.

        branch : str
            The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Team]
            Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.access.get_teams_with_access_to_the_protected_branch(
            owner="owner",
            repo="repo",
            branch="branch",
        )
        """
        _response = self._raw_client.get_teams_with_access_to_the_protected_branch(
            owner, repo, branch, request_options=request_options
        )
        return _response.data

    def add_team_access_restrictions(
        self,
        owner: str,
        repo: str,
        branch: str,
        *,
        request: AddTeamAccessRestrictionsRequestBody,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Team]:
        """
        Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.

        Grants the specified teams push access for this branch. You can also give push access to child teams.

        Parameters
        ----------
        owner : str
            The account owner of the repository. The name is not case sensitive.

        repo : str
            The name of the repository without the `.git` extension. The name is not case sensitive.

        branch : str
            The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).

        request : AddTeamAccessRestrictionsRequestBody

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Team]
            Response

        Examples
        --------
        from fern.access import AddTeamAccessRestrictionsRequestBodyTeams

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.access.add_team_access_restrictions(
            owner="owner",
            repo="repo",
            branch="branch",
            request=AddTeamAccessRestrictionsRequestBodyTeams(
                teams=["justice-league"],
            ),
        )
        """
        _response = self._raw_client.add_team_access_restrictions(
            owner, repo, branch, request=request, request_options=request_options
        )
        return _response.data

    def set_team_access_restrictions(
        self,
        owner: str,
        repo: str,
        branch: str,
        *,
        request: SetTeamAccessRestrictionsRequestBody,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Team]:
        """
        Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.

        Replaces the list of teams that have push access to this branch. This removes all teams that previously had push access and grants push access to the new list of teams. Team restrictions include child teams.

        Parameters
        ----------
        owner : str
            The account owner of the repository. The name is not case sensitive.

        repo : str
            The name of the repository without the `.git` extension. The name is not case sensitive.

        branch : str
            The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).

        request : SetTeamAccessRestrictionsRequestBody

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Team]
            Response

        Examples
        --------
        from fern.access import SetTeamAccessRestrictionsRequestBodyTeams

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.access.set_team_access_restrictions(
            owner="owner",
            repo="repo",
            branch="branch",
            request=SetTeamAccessRestrictionsRequestBodyTeams(
                teams=["justice-league"],
            ),
        )
        """
        _response = self._raw_client.set_team_access_restrictions(
            owner, repo, branch, request=request, request_options=request_options
        )
        return _response.data

    def remove_team_access_restrictions(
        self,
        owner: str,
        repo: str,
        branch: str,
        *,
        request: RemoveTeamAccessRestrictionsRequestBody,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Team]:
        """
        Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.

        Removes the ability of a team to push to this branch. You can also remove push access for child teams.

        Parameters
        ----------
        owner : str
            The account owner of the repository. The name is not case sensitive.

        repo : str
            The name of the repository without the `.git` extension. The name is not case sensitive.

        branch : str
            The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).

        request : RemoveTeamAccessRestrictionsRequestBody

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Team]
            Response

        Examples
        --------
        from fern.access import RemoveTeamAccessRestrictionsRequestBodyTeams

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.access.remove_team_access_restrictions(
            owner="owner",
            repo="repo",
            branch="branch",
            request=RemoveTeamAccessRestrictionsRequestBodyTeams(
                teams=["octocats"],
            ),
        )
        """
        _response = self._raw_client.remove_team_access_restrictions(
            owner, repo, branch, request=request, request_options=request_options
        )
        return _response.data

    def get_users_with_access_to_the_protected_branch(
        self, owner: str, repo: str, branch: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[SimpleUser]:
        """
        Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.

        Lists the people who have push access to this branch.

        Parameters
        ----------
        owner : str
            The account owner of the repository. The name is not case sensitive.

        repo : str
            The name of the repository without the `.git` extension. The name is not case sensitive.

        branch : str
            The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[SimpleUser]
            Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.access.get_users_with_access_to_the_protected_branch(
            owner="owner",
            repo="repo",
            branch="branch",
        )
        """
        _response = self._raw_client.get_users_with_access_to_the_protected_branch(
            owner, repo, branch, request_options=request_options
        )
        return _response.data

    def add_user_access_restrictions(
        self,
        owner: str,
        repo: str,
        branch: str,
        *,
        request: AddUserAccessRestrictionsRequestBody,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[SimpleUser]:
        """
        Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.

        Grants the specified people push access for this branch.

        | Type    | Description                                                                                                                   |
        | - | -- |
        | `array` | Usernames for people who can have push access. **Note**: The list of users, apps, and teams in total is limited to 100 items. |

        Parameters
        ----------
        owner : str
            The account owner of the repository. The name is not case sensitive.

        repo : str
            The name of the repository without the `.git` extension. The name is not case sensitive.

        branch : str
            The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).

        request : AddUserAccessRestrictionsRequestBody

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[SimpleUser]
            Response

        Examples
        --------
        from fern.access import AddUserAccessRestrictionsRequestBodyUsers

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.access.add_user_access_restrictions(
            owner="owner",
            repo="repo",
            branch="branch",
            request=AddUserAccessRestrictionsRequestBodyUsers(
                users=["octocat"],
            ),
        )
        """
        _response = self._raw_client.add_user_access_restrictions(
            owner, repo, branch, request=request, request_options=request_options
        )
        return _response.data

    def set_user_access_restrictions(
        self,
        owner: str,
        repo: str,
        branch: str,
        *,
        request: SetUserAccessRestrictionsRequestBody,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[SimpleUser]:
        """
        Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.

        Replaces the list of people that have push access to this branch. This removes all people that previously had push access and grants push access to the new list of people.

        | Type    | Description                                                                                                                   |
        | - | -- |
        | `array` | Usernames for people who can have push access. **Note**: The list of users, apps, and teams in total is limited to 100 items. |

        Parameters
        ----------
        owner : str
            The account owner of the repository. The name is not case sensitive.

        repo : str
            The name of the repository without the `.git` extension. The name is not case sensitive.

        branch : str
            The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).

        request : SetUserAccessRestrictionsRequestBody

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[SimpleUser]
            Response

        Examples
        --------
        from fern.access import SetUserAccessRestrictionsRequestBodyUsers

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.access.set_user_access_restrictions(
            owner="owner",
            repo="repo",
            branch="branch",
            request=SetUserAccessRestrictionsRequestBodyUsers(
                users=["octocat"],
            ),
        )
        """
        _response = self._raw_client.set_user_access_restrictions(
            owner, repo, branch, request=request, request_options=request_options
        )
        return _response.data

    def remove_user_access_restrictions(
        self,
        owner: str,
        repo: str,
        branch: str,
        *,
        request: RemoveUserAccessRestrictionsRequestBody,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[SimpleUser]:
        """
        Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.

        Removes the ability of a user to push to this branch.

        | Type    | Description                                                                                                                                   |
        | - |
        |
        | `array` | Usernames of the people who should no longer have push access. **Note**: The list of users, apps, and teams in total is limited to 100 items. |

        Parameters
        ----------
        owner : str
            The account owner of the repository. The name is not case sensitive.

        repo : str
            The name of the repository without the `.git` extension. The name is not case sensitive.

        branch : str
            The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).

        request : RemoveUserAccessRestrictionsRequestBody

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[SimpleUser]
            Response

        Examples
        --------
        from fern.access import RemoveUserAccessRestrictionsRequestBodyUsers

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.access.remove_user_access_restrictions(
            owner="owner",
            repo="repo",
            branch="branch",
            request=RemoveUserAccessRestrictionsRequestBodyUsers(
                users=["octocat"],
            ),
        )
        """
        _response = self._raw_client.remove_user_access_restrictions(
            owner, repo, branch, request=request, request_options=request_options
        )
        return _response.data


class AsyncAccessClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAccessClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAccessClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAccessClient
        """
        return self._raw_client

    async def get_access_restrictions(
        self, owner: str, repo: str, branch: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BranchRestrictionPolicy:
        """
        Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.

        Lists who has access to this protected branch.

        **Note**: Users, apps, and teams `restrictions` are only available for organization-owned repositories.

        Parameters
        ----------
        owner : str
            The account owner of the repository. The name is not case sensitive.

        repo : str
            The name of the repository without the `.git` extension. The name is not case sensitive.

        branch : str
            The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BranchRestrictionPolicy
            Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.access.get_access_restrictions(
                owner="owner",
                repo="repo",
                branch="branch",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_access_restrictions(owner, repo, branch, request_options=request_options)
        return _response.data

    async def delete_access_restrictions(
        self, owner: str, repo: str, branch: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.

        Disables the ability to restrict who can push to this branch.

        Parameters
        ----------
        owner : str
            The account owner of the repository. The name is not case sensitive.

        repo : str
            The name of the repository without the `.git` extension. The name is not case sensitive.

        branch : str
            The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).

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
            await client.access.delete_access_restrictions(
                owner="owner",
                repo="repo",
                branch="branch",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_access_restrictions(
            owner, repo, branch, request_options=request_options
        )
        return _response.data

    async def get_apps_with_access_to_the_protected_branch(
        self, owner: str, repo: str, branch: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Integration]:
        """
        Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.

        Lists the GitHub Apps that have push access to this branch. Only GitHub Apps that are installed on the repository and that have been granted write access to the repository contents can be added as authorized actors on a protected branch.

        Parameters
        ----------
        owner : str
            The account owner of the repository. The name is not case sensitive.

        repo : str
            The name of the repository without the `.git` extension. The name is not case sensitive.

        branch : str
            The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Integration]
            Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.access.get_apps_with_access_to_the_protected_branch(
                owner="owner",
                repo="repo",
                branch="branch",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_apps_with_access_to_the_protected_branch(
            owner, repo, branch, request_options=request_options
        )
        return _response.data

    async def add_app_access_restrictions(
        self,
        owner: str,
        repo: str,
        branch: str,
        *,
        request: AddAppAccessRestrictionsRequestBody,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Integration]:
        """
        Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.

        Grants the specified apps push access for this branch. Only GitHub Apps that are installed on the repository and that have been granted write access to the repository contents can be added as authorized actors on a protected branch.

        Parameters
        ----------
        owner : str
            The account owner of the repository. The name is not case sensitive.

        repo : str
            The name of the repository without the `.git` extension. The name is not case sensitive.

        branch : str
            The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).

        request : AddAppAccessRestrictionsRequestBody

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Integration]
            Response

        Examples
        --------
        import asyncio

        from fern.access import AddAppAccessRestrictionsRequestBodyApps

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.access.add_app_access_restrictions(
                owner="owner",
                repo="repo",
                branch="branch",
                request=AddAppAccessRestrictionsRequestBodyApps(
                    apps=["octoapp"],
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_app_access_restrictions(
            owner, repo, branch, request=request, request_options=request_options
        )
        return _response.data

    async def set_app_access_restrictions(
        self,
        owner: str,
        repo: str,
        branch: str,
        *,
        request: SetAppAccessRestrictionsRequestBody,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Integration]:
        """
        Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.

        Replaces the list of apps that have push access to this branch. This removes all apps that previously had push access and grants push access to the new list of apps. Only GitHub Apps that are installed on the repository and that have been granted write access to the repository contents can be added as authorized actors on a protected branch.

        Parameters
        ----------
        owner : str
            The account owner of the repository. The name is not case sensitive.

        repo : str
            The name of the repository without the `.git` extension. The name is not case sensitive.

        branch : str
            The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).

        request : SetAppAccessRestrictionsRequestBody

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Integration]
            Response

        Examples
        --------
        import asyncio

        from fern.access import SetAppAccessRestrictionsRequestBodyApps

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.access.set_app_access_restrictions(
                owner="owner",
                repo="repo",
                branch="branch",
                request=SetAppAccessRestrictionsRequestBodyApps(
                    apps=["octoapp"],
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_app_access_restrictions(
            owner, repo, branch, request=request, request_options=request_options
        )
        return _response.data

    async def remove_app_access_restrictions(
        self,
        owner: str,
        repo: str,
        branch: str,
        *,
        request: RemoveAppAccessRestrictionsRequestBody,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Integration]:
        """
        Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.

        Removes the ability of an app to push to this branch. Only GitHub Apps that are installed on the repository and that have been granted write access to the repository contents can be added as authorized actors on a protected branch.

        Parameters
        ----------
        owner : str
            The account owner of the repository. The name is not case sensitive.

        repo : str
            The name of the repository without the `.git` extension. The name is not case sensitive.

        branch : str
            The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).

        request : RemoveAppAccessRestrictionsRequestBody

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Integration]
            Response

        Examples
        --------
        import asyncio

        from fern.access import RemoveAppAccessRestrictionsRequestBodyApps

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.access.remove_app_access_restrictions(
                owner="owner",
                repo="repo",
                branch="branch",
                request=RemoveAppAccessRestrictionsRequestBodyApps(
                    apps=["my-app"],
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_app_access_restrictions(
            owner, repo, branch, request=request, request_options=request_options
        )
        return _response.data

    async def get_teams_with_access_to_the_protected_branch(
        self, owner: str, repo: str, branch: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Team]:
        """
        Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.

        Lists the teams who have push access to this branch. The list includes child teams.

        Parameters
        ----------
        owner : str
            The account owner of the repository. The name is not case sensitive.

        repo : str
            The name of the repository without the `.git` extension. The name is not case sensitive.

        branch : str
            The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Team]
            Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.access.get_teams_with_access_to_the_protected_branch(
                owner="owner",
                repo="repo",
                branch="branch",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_teams_with_access_to_the_protected_branch(
            owner, repo, branch, request_options=request_options
        )
        return _response.data

    async def add_team_access_restrictions(
        self,
        owner: str,
        repo: str,
        branch: str,
        *,
        request: AddTeamAccessRestrictionsRequestBody,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Team]:
        """
        Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.

        Grants the specified teams push access for this branch. You can also give push access to child teams.

        Parameters
        ----------
        owner : str
            The account owner of the repository. The name is not case sensitive.

        repo : str
            The name of the repository without the `.git` extension. The name is not case sensitive.

        branch : str
            The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).

        request : AddTeamAccessRestrictionsRequestBody

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Team]
            Response

        Examples
        --------
        import asyncio

        from fern.access import AddTeamAccessRestrictionsRequestBodyTeams

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.access.add_team_access_restrictions(
                owner="owner",
                repo="repo",
                branch="branch",
                request=AddTeamAccessRestrictionsRequestBodyTeams(
                    teams=["justice-league"],
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_team_access_restrictions(
            owner, repo, branch, request=request, request_options=request_options
        )
        return _response.data

    async def set_team_access_restrictions(
        self,
        owner: str,
        repo: str,
        branch: str,
        *,
        request: SetTeamAccessRestrictionsRequestBody,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Team]:
        """
        Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.

        Replaces the list of teams that have push access to this branch. This removes all teams that previously had push access and grants push access to the new list of teams. Team restrictions include child teams.

        Parameters
        ----------
        owner : str
            The account owner of the repository. The name is not case sensitive.

        repo : str
            The name of the repository without the `.git` extension. The name is not case sensitive.

        branch : str
            The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).

        request : SetTeamAccessRestrictionsRequestBody

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Team]
            Response

        Examples
        --------
        import asyncio

        from fern.access import SetTeamAccessRestrictionsRequestBodyTeams

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.access.set_team_access_restrictions(
                owner="owner",
                repo="repo",
                branch="branch",
                request=SetTeamAccessRestrictionsRequestBodyTeams(
                    teams=["justice-league"],
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_team_access_restrictions(
            owner, repo, branch, request=request, request_options=request_options
        )
        return _response.data

    async def remove_team_access_restrictions(
        self,
        owner: str,
        repo: str,
        branch: str,
        *,
        request: RemoveTeamAccessRestrictionsRequestBody,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Team]:
        """
        Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.

        Removes the ability of a team to push to this branch. You can also remove push access for child teams.

        Parameters
        ----------
        owner : str
            The account owner of the repository. The name is not case sensitive.

        repo : str
            The name of the repository without the `.git` extension. The name is not case sensitive.

        branch : str
            The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).

        request : RemoveTeamAccessRestrictionsRequestBody

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Team]
            Response

        Examples
        --------
        import asyncio

        from fern.access import RemoveTeamAccessRestrictionsRequestBodyTeams

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.access.remove_team_access_restrictions(
                owner="owner",
                repo="repo",
                branch="branch",
                request=RemoveTeamAccessRestrictionsRequestBodyTeams(
                    teams=["octocats"],
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_team_access_restrictions(
            owner, repo, branch, request=request, request_options=request_options
        )
        return _response.data

    async def get_users_with_access_to_the_protected_branch(
        self, owner: str, repo: str, branch: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[SimpleUser]:
        """
        Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.

        Lists the people who have push access to this branch.

        Parameters
        ----------
        owner : str
            The account owner of the repository. The name is not case sensitive.

        repo : str
            The name of the repository without the `.git` extension. The name is not case sensitive.

        branch : str
            The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[SimpleUser]
            Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.access.get_users_with_access_to_the_protected_branch(
                owner="owner",
                repo="repo",
                branch="branch",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_users_with_access_to_the_protected_branch(
            owner, repo, branch, request_options=request_options
        )
        return _response.data

    async def add_user_access_restrictions(
        self,
        owner: str,
        repo: str,
        branch: str,
        *,
        request: AddUserAccessRestrictionsRequestBody,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[SimpleUser]:
        """
        Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.

        Grants the specified people push access for this branch.

        | Type    | Description                                                                                                                   |
        | - | -- |
        | `array` | Usernames for people who can have push access. **Note**: The list of users, apps, and teams in total is limited to 100 items. |

        Parameters
        ----------
        owner : str
            The account owner of the repository. The name is not case sensitive.

        repo : str
            The name of the repository without the `.git` extension. The name is not case sensitive.

        branch : str
            The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).

        request : AddUserAccessRestrictionsRequestBody

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[SimpleUser]
            Response

        Examples
        --------
        import asyncio

        from fern.access import AddUserAccessRestrictionsRequestBodyUsers

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.access.add_user_access_restrictions(
                owner="owner",
                repo="repo",
                branch="branch",
                request=AddUserAccessRestrictionsRequestBodyUsers(
                    users=["octocat"],
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_user_access_restrictions(
            owner, repo, branch, request=request, request_options=request_options
        )
        return _response.data

    async def set_user_access_restrictions(
        self,
        owner: str,
        repo: str,
        branch: str,
        *,
        request: SetUserAccessRestrictionsRequestBody,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[SimpleUser]:
        """
        Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.

        Replaces the list of people that have push access to this branch. This removes all people that previously had push access and grants push access to the new list of people.

        | Type    | Description                                                                                                                   |
        | - | -- |
        | `array` | Usernames for people who can have push access. **Note**: The list of users, apps, and teams in total is limited to 100 items. |

        Parameters
        ----------
        owner : str
            The account owner of the repository. The name is not case sensitive.

        repo : str
            The name of the repository without the `.git` extension. The name is not case sensitive.

        branch : str
            The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).

        request : SetUserAccessRestrictionsRequestBody

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[SimpleUser]
            Response

        Examples
        --------
        import asyncio

        from fern.access import SetUserAccessRestrictionsRequestBodyUsers

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.access.set_user_access_restrictions(
                owner="owner",
                repo="repo",
                branch="branch",
                request=SetUserAccessRestrictionsRequestBodyUsers(
                    users=["octocat"],
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_user_access_restrictions(
            owner, repo, branch, request=request, request_options=request_options
        )
        return _response.data

    async def remove_user_access_restrictions(
        self,
        owner: str,
        repo: str,
        branch: str,
        *,
        request: RemoveUserAccessRestrictionsRequestBody,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[SimpleUser]:
        """
        Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.

        Removes the ability of a user to push to this branch.

        | Type    | Description                                                                                                                                   |
        | - |
        |
        | `array` | Usernames of the people who should no longer have push access. **Note**: The list of users, apps, and teams in total is limited to 100 items. |

        Parameters
        ----------
        owner : str
            The account owner of the repository. The name is not case sensitive.

        repo : str
            The name of the repository without the `.git` extension. The name is not case sensitive.

        branch : str
            The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).

        request : RemoveUserAccessRestrictionsRequestBody

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[SimpleUser]
            Response

        Examples
        --------
        import asyncio

        from fern.access import RemoveUserAccessRestrictionsRequestBodyUsers

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.access.remove_user_access_restrictions(
                owner="owner",
                repo="repo",
                branch="branch",
                request=RemoveUserAccessRestrictionsRequestBodyUsers(
                    users=["octocat"],
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_user_access_restrictions(
            owner, repo, branch, request=request, request_options=request_options
        )
        return _response.data

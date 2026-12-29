

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.actions_public_key import ActionsPublicKey
from ..types.actions_secret import ActionsSecret
from ..types.org_actions_secret import OrgActionsSecret
from .raw_client import AsyncRawSecretsClient, RawSecretsClient
from .types.create_or_update_org_secret_request_visibility import CreateOrUpdateOrgSecretRequestVisibility
from .types.list_org_secrets_response import ListOrgSecretsResponse
from .types.list_repo_org_secrets_response import ListRepoOrgSecretsResponse
from .types.list_repo_secrets_response import ListRepoSecretsResponse
from .types.list_selected_repos_for_org_secret_response import ListSelectedReposForOrgSecretResponse


OMIT = typing.cast(typing.Any, ...)


class SecretsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSecretsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSecretsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSecretsClient
        """
        return self._raw_client

    def list_repo_secrets(
        self,
        owner: str,
        repo: str,
        *,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListRepoSecretsResponse:
        """
        Lists all secrets available in a repository without revealing their encrypted values.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        per_page : typing.Optional[int]
            The number of results per page (max 100).

        page : typing.Optional[int]
            The page number of the results to fetch.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListRepoSecretsResponse
            Successfully retrieved secrets

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.secrets.list_repo_secrets(
            owner="owner",
            repo="repo",
        )
        """
        _response = self._raw_client.list_repo_secrets(
            owner, repo, per_page=per_page, page=page, request_options=request_options
        )
        return _response.data

    def get_repo_public_key(
        self, owner: str, repo: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionsPublicKey:
        """
        Gets your public key, which you need to encrypt secrets.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionsPublicKey
            Successfully retrieved public key

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.secrets.get_repo_public_key(
            owner="owner",
            repo="repo",
        )
        """
        _response = self._raw_client.get_repo_public_key(owner, repo, request_options=request_options)
        return _response.data

    def get_repo_secret(
        self, owner: str, repo: str, secret_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionsSecret:
        """
        Gets a single repository secret without revealing its encrypted value.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        secret_name : str
            The name of the secret.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionsSecret
            Successfully retrieved secret

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.secrets.get_repo_secret(
            owner="owner",
            repo="repo",
            secret_name="secret_name",
        )
        """
        _response = self._raw_client.get_repo_secret(owner, repo, secret_name, request_options=request_options)
        return _response.data

    def create_or_update_repo_secret(
        self,
        owner: str,
        repo: str,
        secret_name: str,
        *,
        encrypted_value: typing.Optional[str] = OMIT,
        key_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Creates or updates a repository secret with an encrypted value.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        secret_name : str
            The name of the secret.

        encrypted_value : typing.Optional[str]
            Value for your secret, encrypted with LibSodium using the public key.

        key_id : typing.Optional[str]
            ID of the key you used to encrypt the secret.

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
        client.secrets.create_or_update_repo_secret(
            owner="owner",
            repo="repo",
            secret_name="secret_name",
            encrypted_value="example_value",
            key_id="500123",
        )
        """
        _response = self._raw_client.create_or_update_repo_secret(
            owner, repo, secret_name, encrypted_value=encrypted_value, key_id=key_id, request_options=request_options
        )
        return _response.data

    def delete_repo_secret(
        self, owner: str, repo: str, secret_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Deletes a secret in a repository using the secret name.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        secret_name : str
            The name of the secret.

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
        client.secrets.delete_repo_secret(
            owner="owner",
            repo="repo",
            secret_name="secret_name",
        )
        """
        _response = self._raw_client.delete_repo_secret(owner, repo, secret_name, request_options=request_options)
        return _response.data

    def list_repo_org_secrets(
        self,
        owner: str,
        repo: str,
        *,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListRepoOrgSecretsResponse:
        """
        Lists all organization secrets shared with a repository without revealing their encrypted values.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        per_page : typing.Optional[int]
            The number of results per page (max 100).

        page : typing.Optional[int]
            The page number of the results to fetch.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListRepoOrgSecretsResponse
            Successfully retrieved organization secrets

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.secrets.list_repo_org_secrets(
            owner="owner",
            repo="repo",
        )
        """
        _response = self._raw_client.list_repo_org_secrets(
            owner, repo, per_page=per_page, page=page, request_options=request_options
        )
        return _response.data

    def list_org_secrets(
        self,
        org: str,
        *,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListOrgSecretsResponse:
        """
        Lists all secrets available in an organization without revealing their encrypted values.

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
        ListOrgSecretsResponse
            Successfully retrieved organization secrets

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.secrets.list_org_secrets(
            org="org",
        )
        """
        _response = self._raw_client.list_org_secrets(
            org, per_page=per_page, page=page, request_options=request_options
        )
        return _response.data

    def get_org_public_key(
        self, org: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionsPublicKey:
        """
        Gets your public key, which you need to encrypt secrets.

        Parameters
        ----------
        org : str
            The organization name.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionsPublicKey
            Successfully retrieved public key

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.secrets.get_org_public_key(
            org="org",
        )
        """
        _response = self._raw_client.get_org_public_key(org, request_options=request_options)
        return _response.data

    def get_org_secret(
        self, org: str, secret_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OrgActionsSecret:
        """
        Gets a single organization secret without revealing its encrypted value.

        Parameters
        ----------
        org : str
            The organization name.

        secret_name : str
            The name of the secret.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OrgActionsSecret
            Successfully retrieved secret

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.secrets.get_org_secret(
            org="org",
            secret_name="secret_name",
        )
        """
        _response = self._raw_client.get_org_secret(org, secret_name, request_options=request_options)
        return _response.data

    def create_or_update_org_secret(
        self,
        org: str,
        secret_name: str,
        *,
        encrypted_value: typing.Optional[str] = OMIT,
        key_id: typing.Optional[str] = OMIT,
        visibility: typing.Optional[CreateOrUpdateOrgSecretRequestVisibility] = OMIT,
        selected_repository_ids: typing.Optional[typing.Sequence[int]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Creates or updates an organization secret with an encrypted value.

        Parameters
        ----------
        org : str
            The organization name.

        secret_name : str
            The name of the secret.

        encrypted_value : typing.Optional[str]

        key_id : typing.Optional[str]

        visibility : typing.Optional[CreateOrUpdateOrgSecretRequestVisibility]

        selected_repository_ids : typing.Optional[typing.Sequence[int]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern.secrets import CreateOrUpdateOrgSecretRequestVisibility

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.secrets.create_or_update_org_secret(
            org="org",
            secret_name="secret_name",
            encrypted_value="example_value",
            key_id="500123",
            visibility=CreateOrUpdateOrgSecretRequestVisibility.ALL,
            selected_repository_ids=[10],
        )
        """
        _response = self._raw_client.create_or_update_org_secret(
            org,
            secret_name,
            encrypted_value=encrypted_value,
            key_id=key_id,
            visibility=visibility,
            selected_repository_ids=selected_repository_ids,
            request_options=request_options,
        )
        return _response.data

    def delete_org_secret(
        self, org: str, secret_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Deletes a secret in an organization using the secret name.

        Parameters
        ----------
        org : str
            The organization name.

        secret_name : str
            The name of the secret.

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
        client.secrets.delete_org_secret(
            org="org",
            secret_name="secret_name",
        )
        """
        _response = self._raw_client.delete_org_secret(org, secret_name, request_options=request_options)
        return _response.data

    def list_selected_repos_for_org_secret(
        self,
        org: str,
        secret_name: str,
        *,
        page: typing.Optional[int] = None,
        per_page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListSelectedReposForOrgSecretResponse:
        """
        Lists all repositories that have been selected when the visibility for repository access to a secret is set to selected.

        Parameters
        ----------
        org : str
            The organization name.

        secret_name : str
            The name of the secret.

        page : typing.Optional[int]
            The page number of the results to fetch.

        per_page : typing.Optional[int]
            The number of results per page (max 100).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListSelectedReposForOrgSecretResponse
            Successfully retrieved repositories

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.secrets.list_selected_repos_for_org_secret(
            org="org",
            secret_name="secret_name",
        )
        """
        _response = self._raw_client.list_selected_repos_for_org_secret(
            org, secret_name, page=page, per_page=per_page, request_options=request_options
        )
        return _response.data

    def set_selected_repos_for_org_secret(
        self,
        org: str,
        secret_name: str,
        *,
        selected_repository_ids: typing.Sequence[int],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Replaces all repositories for an organization secret when the visibility for repository access is set to selected.

        Parameters
        ----------
        org : str
            The organization name.

        secret_name : str
            The name of the secret.

        selected_repository_ids : typing.Sequence[int]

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
        client.secrets.set_selected_repos_for_org_secret(
            org="org",
            secret_name="secret_name",
            selected_repository_ids=[10],
        )
        """
        _response = self._raw_client.set_selected_repos_for_org_secret(
            org, secret_name, selected_repository_ids=selected_repository_ids, request_options=request_options
        )
        return _response.data


class AsyncSecretsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSecretsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSecretsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSecretsClient
        """
        return self._raw_client

    async def list_repo_secrets(
        self,
        owner: str,
        repo: str,
        *,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListRepoSecretsResponse:
        """
        Lists all secrets available in a repository without revealing their encrypted values.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        per_page : typing.Optional[int]
            The number of results per page (max 100).

        page : typing.Optional[int]
            The page number of the results to fetch.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListRepoSecretsResponse
            Successfully retrieved secrets

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.secrets.list_repo_secrets(
                owner="owner",
                repo="repo",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_repo_secrets(
            owner, repo, per_page=per_page, page=page, request_options=request_options
        )
        return _response.data

    async def get_repo_public_key(
        self, owner: str, repo: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionsPublicKey:
        """
        Gets your public key, which you need to encrypt secrets.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionsPublicKey
            Successfully retrieved public key

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.secrets.get_repo_public_key(
                owner="owner",
                repo="repo",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_repo_public_key(owner, repo, request_options=request_options)
        return _response.data

    async def get_repo_secret(
        self, owner: str, repo: str, secret_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionsSecret:
        """
        Gets a single repository secret without revealing its encrypted value.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        secret_name : str
            The name of the secret.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionsSecret
            Successfully retrieved secret

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.secrets.get_repo_secret(
                owner="owner",
                repo="repo",
                secret_name="secret_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_repo_secret(owner, repo, secret_name, request_options=request_options)
        return _response.data

    async def create_or_update_repo_secret(
        self,
        owner: str,
        repo: str,
        secret_name: str,
        *,
        encrypted_value: typing.Optional[str] = OMIT,
        key_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Creates or updates a repository secret with an encrypted value.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        secret_name : str
            The name of the secret.

        encrypted_value : typing.Optional[str]
            Value for your secret, encrypted with LibSodium using the public key.

        key_id : typing.Optional[str]
            ID of the key you used to encrypt the secret.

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
            await client.secrets.create_or_update_repo_secret(
                owner="owner",
                repo="repo",
                secret_name="secret_name",
                encrypted_value="example_value",
                key_id="500123",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_or_update_repo_secret(
            owner, repo, secret_name, encrypted_value=encrypted_value, key_id=key_id, request_options=request_options
        )
        return _response.data

    async def delete_repo_secret(
        self, owner: str, repo: str, secret_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Deletes a secret in a repository using the secret name.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        secret_name : str
            The name of the secret.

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
            await client.secrets.delete_repo_secret(
                owner="owner",
                repo="repo",
                secret_name="secret_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_repo_secret(owner, repo, secret_name, request_options=request_options)
        return _response.data

    async def list_repo_org_secrets(
        self,
        owner: str,
        repo: str,
        *,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListRepoOrgSecretsResponse:
        """
        Lists all organization secrets shared with a repository without revealing their encrypted values.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        per_page : typing.Optional[int]
            The number of results per page (max 100).

        page : typing.Optional[int]
            The page number of the results to fetch.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListRepoOrgSecretsResponse
            Successfully retrieved organization secrets

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.secrets.list_repo_org_secrets(
                owner="owner",
                repo="repo",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_repo_org_secrets(
            owner, repo, per_page=per_page, page=page, request_options=request_options
        )
        return _response.data

    async def list_org_secrets(
        self,
        org: str,
        *,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListOrgSecretsResponse:
        """
        Lists all secrets available in an organization without revealing their encrypted values.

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
        ListOrgSecretsResponse
            Successfully retrieved organization secrets

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.secrets.list_org_secrets(
                org="org",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_org_secrets(
            org, per_page=per_page, page=page, request_options=request_options
        )
        return _response.data

    async def get_org_public_key(
        self, org: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionsPublicKey:
        """
        Gets your public key, which you need to encrypt secrets.

        Parameters
        ----------
        org : str
            The organization name.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionsPublicKey
            Successfully retrieved public key

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.secrets.get_org_public_key(
                org="org",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_org_public_key(org, request_options=request_options)
        return _response.data

    async def get_org_secret(
        self, org: str, secret_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OrgActionsSecret:
        """
        Gets a single organization secret without revealing its encrypted value.

        Parameters
        ----------
        org : str
            The organization name.

        secret_name : str
            The name of the secret.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OrgActionsSecret
            Successfully retrieved secret

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.secrets.get_org_secret(
                org="org",
                secret_name="secret_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_org_secret(org, secret_name, request_options=request_options)
        return _response.data

    async def create_or_update_org_secret(
        self,
        org: str,
        secret_name: str,
        *,
        encrypted_value: typing.Optional[str] = OMIT,
        key_id: typing.Optional[str] = OMIT,
        visibility: typing.Optional[CreateOrUpdateOrgSecretRequestVisibility] = OMIT,
        selected_repository_ids: typing.Optional[typing.Sequence[int]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Creates or updates an organization secret with an encrypted value.

        Parameters
        ----------
        org : str
            The organization name.

        secret_name : str
            The name of the secret.

        encrypted_value : typing.Optional[str]

        key_id : typing.Optional[str]

        visibility : typing.Optional[CreateOrUpdateOrgSecretRequestVisibility]

        selected_repository_ids : typing.Optional[typing.Sequence[int]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern.secrets import CreateOrUpdateOrgSecretRequestVisibility

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.secrets.create_or_update_org_secret(
                org="org",
                secret_name="secret_name",
                encrypted_value="example_value",
                key_id="500123",
                visibility=CreateOrUpdateOrgSecretRequestVisibility.ALL,
                selected_repository_ids=[10],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_or_update_org_secret(
            org,
            secret_name,
            encrypted_value=encrypted_value,
            key_id=key_id,
            visibility=visibility,
            selected_repository_ids=selected_repository_ids,
            request_options=request_options,
        )
        return _response.data

    async def delete_org_secret(
        self, org: str, secret_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Deletes a secret in an organization using the secret name.

        Parameters
        ----------
        org : str
            The organization name.

        secret_name : str
            The name of the secret.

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
            await client.secrets.delete_org_secret(
                org="org",
                secret_name="secret_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_org_secret(org, secret_name, request_options=request_options)
        return _response.data

    async def list_selected_repos_for_org_secret(
        self,
        org: str,
        secret_name: str,
        *,
        page: typing.Optional[int] = None,
        per_page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListSelectedReposForOrgSecretResponse:
        """
        Lists all repositories that have been selected when the visibility for repository access to a secret is set to selected.

        Parameters
        ----------
        org : str
            The organization name.

        secret_name : str
            The name of the secret.

        page : typing.Optional[int]
            The page number of the results to fetch.

        per_page : typing.Optional[int]
            The number of results per page (max 100).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListSelectedReposForOrgSecretResponse
            Successfully retrieved repositories

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.secrets.list_selected_repos_for_org_secret(
                org="org",
                secret_name="secret_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_selected_repos_for_org_secret(
            org, secret_name, page=page, per_page=per_page, request_options=request_options
        )
        return _response.data

    async def set_selected_repos_for_org_secret(
        self,
        org: str,
        secret_name: str,
        *,
        selected_repository_ids: typing.Sequence[int],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Replaces all repositories for an organization secret when the visibility for repository access is set to selected.

        Parameters
        ----------
        org : str
            The organization name.

        secret_name : str
            The name of the secret.

        selected_repository_ids : typing.Sequence[int]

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
            await client.secrets.set_selected_repos_for_org_secret(
                org="org",
                secret_name="secret_name",
                selected_repository_ids=[10],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_selected_repos_for_org_secret(
            org, secret_name, selected_repository_ids=selected_repository_ids, request_options=request_options
        )
        return _response.data

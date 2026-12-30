

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.read_acl_policy_response import ReadAclPolicyResponse
from .raw_client import AsyncRawPoliciesClient, RawPoliciesClient


OMIT = typing.cast(typing.Any, ...)


class PoliciesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawPoliciesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawPoliciesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawPoliciesClient
        """
        return self._raw_client

    def read_acl_policy(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ReadAclPolicyResponse:
        """
        Retrieves information about the named ACL policy

        Parameters
        ----------
        name : str
            The name of the policy. Example: "ops"

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReadAclPolicyResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            vault_token="YOUR_VAULT_TOKEN",
        )
        client.policies.read_acl_policy(
            name="name",
        )
        """
        _response = self._raw_client.read_acl_policy(name, request_options=request_options)
        return _response.data

    def write_acl_policy(
        self, name: str, *, policy: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Add a new or update an existing ACL policy.

        Parameters
        ----------
        name : str
            The name of the policy. Example: "ops"

        policy : typing.Optional[str]
            The rules of the policy.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            vault_token="YOUR_VAULT_TOKEN",
        )
        client.policies.write_acl_policy(
            name="name",
        )
        """
        _response = self._raw_client.write_acl_policy(name, policy=policy, request_options=request_options)
        return _response.data

    def delete_acl_policy(self, name: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Deletes the ACL policy with the given name. This will immediately affect all users associated with this policy. (A deleted policy set on a token acts as an empty policy.)

        Parameters
        ----------
        name : str
            The name of the policy. Example: "ops"

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            vault_token="YOUR_VAULT_TOKEN",
        )
        client.policies.delete_acl_policy(
            name="name",
        )
        """
        _response = self._raw_client.delete_acl_policy(name, request_options=request_options)
        return _response.data


class AsyncPoliciesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawPoliciesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawPoliciesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawPoliciesClient
        """
        return self._raw_client

    async def read_acl_policy(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ReadAclPolicyResponse:
        """
        Retrieves information about the named ACL policy

        Parameters
        ----------
        name : str
            The name of the policy. Example: "ops"

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReadAclPolicyResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            vault_token="YOUR_VAULT_TOKEN",
        )


        async def main() -> None:
            await client.policies.read_acl_policy(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.read_acl_policy(name, request_options=request_options)
        return _response.data

    async def write_acl_policy(
        self, name: str, *, policy: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Add a new or update an existing ACL policy.

        Parameters
        ----------
        name : str
            The name of the policy. Example: "ops"

        policy : typing.Optional[str]
            The rules of the policy.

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
            vault_token="YOUR_VAULT_TOKEN",
        )


        async def main() -> None:
            await client.policies.write_acl_policy(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.write_acl_policy(name, policy=policy, request_options=request_options)
        return _response.data

    async def delete_acl_policy(self, name: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Deletes the ACL policy with the given name. This will immediately affect all users associated with this policy. (A deleted policy set on a token acts as an empty policy.)

        Parameters
        ----------
        name : str
            The name of the policy. Example: "ops"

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
            vault_token="YOUR_VAULT_TOKEN",
        )


        async def main() -> None:
            await client.policies.delete_acl_policy(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_acl_policy(name, request_options=request_options)
        return _response.data

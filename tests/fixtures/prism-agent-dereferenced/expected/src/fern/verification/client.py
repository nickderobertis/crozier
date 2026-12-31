

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.verification_policy import VerificationPolicy
from ..types.verification_policy_constraint import VerificationPolicyConstraint
from ..types.verification_policy_page import VerificationPolicyPage
from .raw_client import AsyncRawVerificationClient, RawVerificationClient


OMIT = typing.cast(typing.Any, ...)


class VerificationClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawVerificationClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawVerificationClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawVerificationClient
        """
        return self._raw_client

    def lookup_verification_policies_by_query(
        self,
        *,
        name: typing.Optional[str] = None,
        offset: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        order: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VerificationPolicyPage:
        """
        Lookup verification policies by `name`, and control the pagination by `offset` and `limit` parameters

        Parameters
        ----------
        name : typing.Optional[str]

        offset : typing.Optional[int]

        limit : typing.Optional[int]

        order : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VerificationPolicyPage


        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.verification.lookup_verification_policies_by_query()
        """
        _response = self._raw_client.lookup_verification_policies_by_query(
            name=name, offset=offset, limit=limit, order=order, request_options=request_options
        )
        return _response.data

    def create_verification_policy(
        self,
        *,
        name: str,
        description: str,
        id: typing.Optional[str] = OMIT,
        constraints: typing.Optional[typing.Sequence[VerificationPolicyConstraint]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VerificationPolicy:
        """
        Create the new verification policy

        Parameters
        ----------
        name : str

        description : str

        id : typing.Optional[str]

        constraints : typing.Optional[typing.Sequence[VerificationPolicyConstraint]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VerificationPolicy
            Created verification policy entity

        Examples
        --------
        from fern import FernApi, VerificationPolicyConstraint

        client = FernApi()
        client.verification.create_verification_policy(
            id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
            name="name",
            description="description",
            constraints=[
                VerificationPolicyConstraint(
                    schema_id="schemaId",
                    trusted_issuers=["trustedIssuers", "trustedIssuers"],
                ),
                VerificationPolicyConstraint(
                    schema_id="schemaId",
                    trusted_issuers=["trustedIssuers", "trustedIssuers"],
                ),
            ],
        )
        """
        _response = self._raw_client.create_verification_policy(
            name=name, description=description, id=id, constraints=constraints, request_options=request_options
        )
        return _response.data

    def get_verification_policy_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VerificationPolicy:
        """
        Get the verification policy by id

        Parameters
        ----------
        id : str
            Get the verification policy by id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VerificationPolicy


        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.verification.get_verification_policy_by_id(
            id="id",
        )
        """
        _response = self._raw_client.get_verification_policy_by_id(id, request_options=request_options)
        return _response.data

    def update_verification_policy(
        self,
        id_: str,
        *,
        nonce: int,
        name: str,
        description: str,
        id: typing.Optional[str] = OMIT,
        constraints: typing.Optional[typing.Sequence[VerificationPolicyConstraint]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VerificationPolicy:
        """
        Update the verification policy entry

        Parameters
        ----------
        id_ : str

        nonce : int
            Nonce of the previous VerificationPolicy

        name : str

        description : str

        id : typing.Optional[str]

        constraints : typing.Optional[typing.Sequence[VerificationPolicyConstraint]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VerificationPolicy


        Examples
        --------
        from fern import FernApi, VerificationPolicyConstraint

        client = FernApi()
        client.verification.update_verification_policy(
            id_="id",
            nonce=1,
            id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
            name="name",
            description="description",
            constraints=[
                VerificationPolicyConstraint(
                    schema_id="schemaId",
                    trusted_issuers=["trustedIssuers", "trustedIssuers"],
                ),
                VerificationPolicyConstraint(
                    schema_id="schemaId",
                    trusted_issuers=["trustedIssuers", "trustedIssuers"],
                ),
            ],
        )
        """
        _response = self._raw_client.update_verification_policy(
            id_,
            nonce=nonce,
            name=name,
            description=description,
            id=id,
            constraints=constraints,
            request_options=request_options,
        )
        return _response.data

    def delete_verification_policy_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete the verification policy by id

        Parameters
        ----------
        id : str
            Delete the verification policy by id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.verification.delete_verification_policy_by_id(
            id="id",
        )
        """
        _response = self._raw_client.delete_verification_policy_by_id(id, request_options=request_options)
        return _response.data


class AsyncVerificationClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawVerificationClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawVerificationClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawVerificationClient
        """
        return self._raw_client

    async def lookup_verification_policies_by_query(
        self,
        *,
        name: typing.Optional[str] = None,
        offset: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        order: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VerificationPolicyPage:
        """
        Lookup verification policies by `name`, and control the pagination by `offset` and `limit` parameters

        Parameters
        ----------
        name : typing.Optional[str]

        offset : typing.Optional[int]

        limit : typing.Optional[int]

        order : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VerificationPolicyPage


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.verification.lookup_verification_policies_by_query()


        asyncio.run(main())
        """
        _response = await self._raw_client.lookup_verification_policies_by_query(
            name=name, offset=offset, limit=limit, order=order, request_options=request_options
        )
        return _response.data

    async def create_verification_policy(
        self,
        *,
        name: str,
        description: str,
        id: typing.Optional[str] = OMIT,
        constraints: typing.Optional[typing.Sequence[VerificationPolicyConstraint]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VerificationPolicy:
        """
        Create the new verification policy

        Parameters
        ----------
        name : str

        description : str

        id : typing.Optional[str]

        constraints : typing.Optional[typing.Sequence[VerificationPolicyConstraint]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VerificationPolicy
            Created verification policy entity

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, VerificationPolicyConstraint

        client = AsyncFernApi()


        async def main() -> None:
            await client.verification.create_verification_policy(
                id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                name="name",
                description="description",
                constraints=[
                    VerificationPolicyConstraint(
                        schema_id="schemaId",
                        trusted_issuers=["trustedIssuers", "trustedIssuers"],
                    ),
                    VerificationPolicyConstraint(
                        schema_id="schemaId",
                        trusted_issuers=["trustedIssuers", "trustedIssuers"],
                    ),
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_verification_policy(
            name=name, description=description, id=id, constraints=constraints, request_options=request_options
        )
        return _response.data

    async def get_verification_policy_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VerificationPolicy:
        """
        Get the verification policy by id

        Parameters
        ----------
        id : str
            Get the verification policy by id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VerificationPolicy


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.verification.get_verification_policy_by_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_verification_policy_by_id(id, request_options=request_options)
        return _response.data

    async def update_verification_policy(
        self,
        id_: str,
        *,
        nonce: int,
        name: str,
        description: str,
        id: typing.Optional[str] = OMIT,
        constraints: typing.Optional[typing.Sequence[VerificationPolicyConstraint]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VerificationPolicy:
        """
        Update the verification policy entry

        Parameters
        ----------
        id_ : str

        nonce : int
            Nonce of the previous VerificationPolicy

        name : str

        description : str

        id : typing.Optional[str]

        constraints : typing.Optional[typing.Sequence[VerificationPolicyConstraint]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VerificationPolicy


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, VerificationPolicyConstraint

        client = AsyncFernApi()


        async def main() -> None:
            await client.verification.update_verification_policy(
                id_="id",
                nonce=1,
                id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                name="name",
                description="description",
                constraints=[
                    VerificationPolicyConstraint(
                        schema_id="schemaId",
                        trusted_issuers=["trustedIssuers", "trustedIssuers"],
                    ),
                    VerificationPolicyConstraint(
                        schema_id="schemaId",
                        trusted_issuers=["trustedIssuers", "trustedIssuers"],
                    ),
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_verification_policy(
            id_,
            nonce=nonce,
            name=name,
            description=description,
            id=id,
            constraints=constraints,
            request_options=request_options,
        )
        return _response.data

    async def delete_verification_policy_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete the verification policy by id

        Parameters
        ----------
        id : str
            Delete the verification policy by id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.verification.delete_verification_policy_by_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_verification_policy_by_id(id, request_options=request_options)
        return _response.data

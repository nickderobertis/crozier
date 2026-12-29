

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.bulk_response import BulkResponse
from ..types.create_affiliation_request import CreateAffiliationRequest
from ..types.create_alter_request import CreateAlterRequest
from ..types.create_relationship_request import CreateRelationshipRequest
from ..types.create_user_request import CreateUserRequest
from ..types.subsystem import Subsystem
from .raw_client import AsyncRawBulkClient, RawBulkClient
from .types.bulk_request_action import BulkRequestAction


OMIT = typing.cast(typing.Any, ...)


class BulkClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawBulkClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawBulkClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawBulkClient
        """
        return self._raw_client

    def operation(
        self,
        *,
        action: BulkRequestAction,
        alters: typing.Optional[typing.Sequence[str]] = OMIT,
        users: typing.Optional[typing.Sequence[str]] = OMIT,
        relationships: typing.Optional[typing.Sequence[str]] = OMIT,
        affiliations: typing.Optional[typing.Sequence[str]] = OMIT,
        subsystems: typing.Optional[typing.Sequence[str]] = OMIT,
        alter_data: typing.Optional[typing.Sequence[CreateAlterRequest]] = OMIT,
        user_data: typing.Optional[typing.Sequence[CreateUserRequest]] = OMIT,
        relationship_data: typing.Optional[typing.Sequence[CreateRelationshipRequest]] = OMIT,
        affiliation_data: typing.Optional[typing.Sequence[CreateAffiliationRequest]] = OMIT,
        subsystem_data: typing.Optional[typing.Sequence[Subsystem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BulkResponse:
        """
        Parameters
        ----------
        action : BulkRequestAction
            The bulk operation to perform

        alters : typing.Optional[typing.Sequence[str]]
            Array of alter IDs to fetch, create/update, or delete

        users : typing.Optional[typing.Sequence[str]]
            Array of user IDs to fetch, create/update, or delete

        relationships : typing.Optional[typing.Sequence[str]]
            Array of relationship IDs to fetch, create/update, or delete

        affiliations : typing.Optional[typing.Sequence[str]]
            Array of affiliation IDs to fetch, create/update, or delete

        subsystems : typing.Optional[typing.Sequence[str]]
            Array of subsystem IDs to fetch, create/update, or delete

        alter_data : typing.Optional[typing.Sequence[CreateAlterRequest]]
            Array of alter data for set action (CreateAlterRequest objects)

        user_data : typing.Optional[typing.Sequence[CreateUserRequest]]
            Array of user data for set action

        relationship_data : typing.Optional[typing.Sequence[CreateRelationshipRequest]]
            Array of relationship data for set action

        affiliation_data : typing.Optional[typing.Sequence[CreateAffiliationRequest]]
            Array of affiliation data for set action

        subsystem_data : typing.Optional[typing.Sequence[Subsystem]]
            Array of subsystem data for set action

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BulkResponse
            Bulk operation results

        Examples
        --------
        from fern.bulk import BulkRequestAction

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.bulk.operation(
            action=BulkRequestAction.GET,
        )
        """
        _response = self._raw_client.operation(
            action=action,
            alters=alters,
            users=users,
            relationships=relationships,
            affiliations=affiliations,
            subsystems=subsystems,
            alter_data=alter_data,
            user_data=user_data,
            relationship_data=relationship_data,
            affiliation_data=affiliation_data,
            subsystem_data=subsystem_data,
            request_options=request_options,
        )
        return _response.data


class AsyncBulkClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawBulkClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawBulkClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawBulkClient
        """
        return self._raw_client

    async def operation(
        self,
        *,
        action: BulkRequestAction,
        alters: typing.Optional[typing.Sequence[str]] = OMIT,
        users: typing.Optional[typing.Sequence[str]] = OMIT,
        relationships: typing.Optional[typing.Sequence[str]] = OMIT,
        affiliations: typing.Optional[typing.Sequence[str]] = OMIT,
        subsystems: typing.Optional[typing.Sequence[str]] = OMIT,
        alter_data: typing.Optional[typing.Sequence[CreateAlterRequest]] = OMIT,
        user_data: typing.Optional[typing.Sequence[CreateUserRequest]] = OMIT,
        relationship_data: typing.Optional[typing.Sequence[CreateRelationshipRequest]] = OMIT,
        affiliation_data: typing.Optional[typing.Sequence[CreateAffiliationRequest]] = OMIT,
        subsystem_data: typing.Optional[typing.Sequence[Subsystem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BulkResponse:
        """
        Parameters
        ----------
        action : BulkRequestAction
            The bulk operation to perform

        alters : typing.Optional[typing.Sequence[str]]
            Array of alter IDs to fetch, create/update, or delete

        users : typing.Optional[typing.Sequence[str]]
            Array of user IDs to fetch, create/update, or delete

        relationships : typing.Optional[typing.Sequence[str]]
            Array of relationship IDs to fetch, create/update, or delete

        affiliations : typing.Optional[typing.Sequence[str]]
            Array of affiliation IDs to fetch, create/update, or delete

        subsystems : typing.Optional[typing.Sequence[str]]
            Array of subsystem IDs to fetch, create/update, or delete

        alter_data : typing.Optional[typing.Sequence[CreateAlterRequest]]
            Array of alter data for set action (CreateAlterRequest objects)

        user_data : typing.Optional[typing.Sequence[CreateUserRequest]]
            Array of user data for set action

        relationship_data : typing.Optional[typing.Sequence[CreateRelationshipRequest]]
            Array of relationship data for set action

        affiliation_data : typing.Optional[typing.Sequence[CreateAffiliationRequest]]
            Array of affiliation data for set action

        subsystem_data : typing.Optional[typing.Sequence[Subsystem]]
            Array of subsystem data for set action

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BulkResponse
            Bulk operation results

        Examples
        --------
        import asyncio

        from fern.bulk import BulkRequestAction

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.bulk.operation(
                action=BulkRequestAction.GET,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.operation(
            action=action,
            alters=alters,
            users=users,
            relationships=relationships,
            affiliations=affiliations,
            subsystems=subsystems,
            alter_data=alter_data,
            user_data=user_data,
            relationship_data=relationship_data,
            affiliation_data=affiliation_data,
            subsystem_data=subsystem_data,
            request_options=request_options,
        )
        return _response.data

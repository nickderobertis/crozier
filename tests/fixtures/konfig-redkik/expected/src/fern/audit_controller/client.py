

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.audit import Audit
from ..types.where_filter import WhereFilter
from .raw_client import AsyncRawAuditControllerClient, RawAuditControllerClient
from .types.audit_creation_entity_type import AuditCreationEntityType
from .types.audits_fetch_response import AuditsFetchResponse


OMIT = typing.cast(typing.Any, ...)


class AuditControllerClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAuditControllerClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAuditControllerClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAuditControllerClient
        """
        return self._raw_client

    def audits_fetch(
        self,
        *,
        page: typing.Optional[float] = None,
        per_page: typing.Optional[float] = None,
        global_filter: typing.Optional[str] = None,
        order: typing.Optional[typing.Dict[str, typing.Any]] = None,
        where: typing.Optional[typing.Union[WhereFilter, typing.Sequence[WhereFilter]]] = None,
        select: typing.Optional[typing.Dict[str, typing.Any]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AuditsFetchResponse:
        """
        Fetches audits in batches set by perPage (default 20). Should be used mainly from UI.

        Parameters
        ----------
        page : typing.Optional[float]
            Index of page

        per_page : typing.Optional[float]
            Page size

        global_filter : typing.Optional[str]
            Global filter of filterable fields

        order : typing.Optional[typing.Dict[str, typing.Any]]
            Stringified TypeOrm order

        where : typing.Optional[typing.Union[WhereFilter, typing.Sequence[WhereFilter]]]
            Stringified TypeOrm where query

        select : typing.Optional[typing.Dict[str, typing.Any]]
            Stringified TypeOrm select query

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuditsFetchResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.audit_controller.audits_fetch()
        """
        _response = self._raw_client.audits_fetch(
            page=page,
            per_page=per_page,
            global_filter=global_filter,
            order=order,
            where=where,
            select=select,
            request_options=request_options,
        )
        return _response.data

    def audits_create(
        self,
        *,
        entity_id: str,
        entity_type: AuditCreationEntityType,
        message: str,
        id: typing.Optional[float] = OMIT,
        user_id: typing.Optional[str] = OMIT,
        secondary_entity_id: typing.Optional[str] = OMIT,
        created_at: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Audit:
        """
        Parameters
        ----------
        entity_id : str
            The ID of the entity this audit is attached to

        entity_type : AuditCreationEntityType
            The type of entity this audit is attached to

        message : str

        id : typing.Optional[float]

        user_id : typing.Optional[str]

        secondary_entity_id : typing.Optional[str]
            A secondary ID of the entity this audit is attached to, for example policy revision

        created_at : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Audit
            Success

        Examples
        --------
        from fern.audit_controller import AuditCreationEntityType

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.audit_controller.audits_create(
            entity_id="entityId",
            entity_type=AuditCreationEntityType.BOOKING,
            message="message",
        )
        """
        _response = self._raw_client.audits_create(
            entity_id=entity_id,
            entity_type=entity_type,
            message=message,
            id=id,
            user_id=user_id,
            secondary_entity_id=secondary_entity_id,
            created_at=created_at,
            request_options=request_options,
        )
        return _response.data


class AsyncAuditControllerClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAuditControllerClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAuditControllerClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAuditControllerClient
        """
        return self._raw_client

    async def audits_fetch(
        self,
        *,
        page: typing.Optional[float] = None,
        per_page: typing.Optional[float] = None,
        global_filter: typing.Optional[str] = None,
        order: typing.Optional[typing.Dict[str, typing.Any]] = None,
        where: typing.Optional[typing.Union[WhereFilter, typing.Sequence[WhereFilter]]] = None,
        select: typing.Optional[typing.Dict[str, typing.Any]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AuditsFetchResponse:
        """
        Fetches audits in batches set by perPage (default 20). Should be used mainly from UI.

        Parameters
        ----------
        page : typing.Optional[float]
            Index of page

        per_page : typing.Optional[float]
            Page size

        global_filter : typing.Optional[str]
            Global filter of filterable fields

        order : typing.Optional[typing.Dict[str, typing.Any]]
            Stringified TypeOrm order

        where : typing.Optional[typing.Union[WhereFilter, typing.Sequence[WhereFilter]]]
            Stringified TypeOrm where query

        select : typing.Optional[typing.Dict[str, typing.Any]]
            Stringified TypeOrm select query

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuditsFetchResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.audit_controller.audits_fetch()


        asyncio.run(main())
        """
        _response = await self._raw_client.audits_fetch(
            page=page,
            per_page=per_page,
            global_filter=global_filter,
            order=order,
            where=where,
            select=select,
            request_options=request_options,
        )
        return _response.data

    async def audits_create(
        self,
        *,
        entity_id: str,
        entity_type: AuditCreationEntityType,
        message: str,
        id: typing.Optional[float] = OMIT,
        user_id: typing.Optional[str] = OMIT,
        secondary_entity_id: typing.Optional[str] = OMIT,
        created_at: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Audit:
        """
        Parameters
        ----------
        entity_id : str
            The ID of the entity this audit is attached to

        entity_type : AuditCreationEntityType
            The type of entity this audit is attached to

        message : str

        id : typing.Optional[float]

        user_id : typing.Optional[str]

        secondary_entity_id : typing.Optional[str]
            A secondary ID of the entity this audit is attached to, for example policy revision

        created_at : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Audit
            Success

        Examples
        --------
        import asyncio

        from fern.audit_controller import AuditCreationEntityType

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.audit_controller.audits_create(
                entity_id="entityId",
                entity_type=AuditCreationEntityType.BOOKING,
                message="message",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.audits_create(
            entity_id=entity_id,
            entity_type=entity_type,
            message=message,
            id=id,
            user_id=user_id,
            secondary_entity_id=secondary_entity_id,
            created_at=created_at,
            request_options=request_options,
        )
        return _response.data

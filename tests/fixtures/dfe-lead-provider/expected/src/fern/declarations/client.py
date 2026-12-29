

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.declaration_create_response import DeclarationCreateResponse
from ..types.declaration_response import DeclarationResponse
from ..types.declarations_filter import DeclarationsFilter
from ..types.declarations_response import DeclarationsResponse
from ..types.id_attribute import IdAttribute
from ..types.pagination_filter import PaginationFilter
from .raw_client import AsyncRawDeclarationsClient, RawDeclarationsClient
from .types.declaration_create_request_data import DeclarationCreateRequestData


OMIT = typing.cast(typing.Any, ...)


class DeclarationsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDeclarationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDeclarationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDeclarationsClient
        """
        return self._raw_client

    def get_declarations(
        self,
        *,
        filter: typing.Optional[DeclarationsFilter] = None,
        page: typing.Optional[PaginationFilter] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DeclarationsResponse:
        """
        Parameters
        ----------
        filter : typing.Optional[DeclarationsFilter]

        page : typing.Optional[PaginationFilter]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeclarationsResponse
            A list of declarations

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.declarations.get_declarations()
        """
        _response = self._raw_client.get_declarations(filter=filter, page=page, request_options=request_options)
        return _response.data

    def create_declaration(
        self, *, data: DeclarationCreateRequestData, request_options: typing.Optional[RequestOptions] = None
    ) -> DeclarationCreateResponse:
        """
        Parameters
        ----------
        data : DeclarationCreateRequestData

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeclarationCreateResponse
            The created declaration

        Examples
        --------
        import datetime

        from fern import (
            DeclarationPre2025DataRequest,
            DeclarationPre2025DataRequestType,
            DeclarationPre2025RetainedAttributes,
            DeclarationPre2025RetainedAttributesCourseIdentifier,
            DeclarationPre2025RetainedAttributesDeclarationType,
            DeclarationPre2025RetainedAttributesEvidenceHeld,
            FernApi,
        )

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.declarations.create_declaration(
            data=DeclarationPre2025DataRequest(
                type=DeclarationPre2025DataRequestType.PARTICIPANT_DECLARATION,
                attributes=DeclarationPre2025RetainedAttributes(
                    participant_id="3452b1a6-cbaa-422f-9ca9-40afa28583a2",
                    declaration_type=DeclarationPre2025RetainedAttributesDeclarationType.RETAINED1,
                    declaration_date=datetime.datetime.fromisoformat(
                        "2021-05-31 02:21:32+00:00",
                    ),
                    course_identifier=DeclarationPre2025RetainedAttributesCourseIdentifier.ECF_INDUCTION,
                    evidence_held=DeclarationPre2025RetainedAttributesEvidenceHeld.TRAINING_EVENT_ATTENDED,
                ),
            ),
        )
        """
        _response = self._raw_client.create_declaration(data=data, request_options=request_options)
        return _response.data

    def get_declaration(
        self, id: IdAttribute, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeclarationResponse:
        """
        Parameters
        ----------
        id : IdAttribute

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeclarationResponse
            A single declaration

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.declarations.get_declaration(
            id="d0b4a32e-a272-489e-b30a-cb17131457fc",
        )
        """
        _response = self._raw_client.get_declaration(id, request_options=request_options)
        return _response.data

    def void_declaration(
        self, id: IdAttribute, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeclarationResponse:
        """
        Parameters
        ----------
        id : IdAttribute

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeclarationResponse
            The declaration being voided

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.declarations.void_declaration(
            id="d0b4a32e-a272-489e-b30a-cb17131457fc",
        )
        """
        _response = self._raw_client.void_declaration(id, request_options=request_options)
        return _response.data


class AsyncDeclarationsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDeclarationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDeclarationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDeclarationsClient
        """
        return self._raw_client

    async def get_declarations(
        self,
        *,
        filter: typing.Optional[DeclarationsFilter] = None,
        page: typing.Optional[PaginationFilter] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DeclarationsResponse:
        """
        Parameters
        ----------
        filter : typing.Optional[DeclarationsFilter]

        page : typing.Optional[PaginationFilter]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeclarationsResponse
            A list of declarations

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.declarations.get_declarations()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_declarations(filter=filter, page=page, request_options=request_options)
        return _response.data

    async def create_declaration(
        self, *, data: DeclarationCreateRequestData, request_options: typing.Optional[RequestOptions] = None
    ) -> DeclarationCreateResponse:
        """
        Parameters
        ----------
        data : DeclarationCreateRequestData

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeclarationCreateResponse
            The created declaration

        Examples
        --------
        import asyncio
        import datetime

        from fern import (
            AsyncFernApi,
            DeclarationPre2025DataRequest,
            DeclarationPre2025DataRequestType,
            DeclarationPre2025RetainedAttributes,
            DeclarationPre2025RetainedAttributesCourseIdentifier,
            DeclarationPre2025RetainedAttributesDeclarationType,
            DeclarationPre2025RetainedAttributesEvidenceHeld,
        )

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.declarations.create_declaration(
                data=DeclarationPre2025DataRequest(
                    type=DeclarationPre2025DataRequestType.PARTICIPANT_DECLARATION,
                    attributes=DeclarationPre2025RetainedAttributes(
                        participant_id="3452b1a6-cbaa-422f-9ca9-40afa28583a2",
                        declaration_type=DeclarationPre2025RetainedAttributesDeclarationType.RETAINED1,
                        declaration_date=datetime.datetime.fromisoformat(
                            "2021-05-31 02:21:32+00:00",
                        ),
                        course_identifier=DeclarationPre2025RetainedAttributesCourseIdentifier.ECF_INDUCTION,
                        evidence_held=DeclarationPre2025RetainedAttributesEvidenceHeld.TRAINING_EVENT_ATTENDED,
                    ),
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_declaration(data=data, request_options=request_options)
        return _response.data

    async def get_declaration(
        self, id: IdAttribute, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeclarationResponse:
        """
        Parameters
        ----------
        id : IdAttribute

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeclarationResponse
            A single declaration

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.declarations.get_declaration(
                id="d0b4a32e-a272-489e-b30a-cb17131457fc",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_declaration(id, request_options=request_options)
        return _response.data

    async def void_declaration(
        self, id: IdAttribute, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeclarationResponse:
        """
        Parameters
        ----------
        id : IdAttribute

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeclarationResponse
            The declaration being voided

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.declarations.void_declaration(
                id="d0b4a32e-a272-489e-b30a-cb17131457fc",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.void_declaration(id, request_options=request_options)
        return _response.data

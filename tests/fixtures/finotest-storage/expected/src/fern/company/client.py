

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.authorized_agent_schema import AuthorizedAgentSchema
from ..types.company_id_schema import CompanyIdSchema
from ..types.id_schema import IdSchema
from ..types.pagination_response_schema import PaginationResponseSchema
from .raw_client import AsyncRawCompanyClient, RawCompanyClient


OMIT = typing.cast(typing.Any, ...)


class CompanyClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCompanyClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCompanyClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCompanyClient
        """
        return self._raw_client

    def get_all_paginated_companies(
        self,
        *,
        page_number: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        filter: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PaginationResponseSchema:
        """
        Parameters
        ----------
        page_number : typing.Optional[int]

        page_size : typing.Optional[int]

        filter : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginationResponseSchema
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.company.get_all_paginated_companies()
        """
        _response = self._raw_client.get_all_paginated_companies(
            page_number=page_number, page_size=page_size, filter=filter, request_options=request_options
        )
        return _response.data

    def create_company_id(self, *, request_options: typing.Optional[RequestOptions] = None) -> CompanyIdSchema:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CompanyIdSchema
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.company.create_company_id()
        """
        _response = self._raw_client.create_company_id(request_options=request_options)
        return _response.data

    def create_company(
        self,
        id: IdSchema,
        *,
        name: str,
        legal_identifier: str,
        commercial_segment: typing.Dict[str, typing.Any],
        hostname: str,
        authorized_agent: AuthorizedAgentSchema,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id : IdSchema

        name : str

        legal_identifier : str

        commercial_segment : typing.Dict[str, typing.Any]

        hostname : str

        authorized_agent : AuthorizedAgentSchema

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import (
            AuthorizedAgentSchema,
            ColombianIdentificationSchema,
            ColombianIdentificationSchemaDocumentType,
            FernApi,
        )

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.company.create_company(
            id="id",
            name="name",
            legal_identifier="legalIdentifier",
            commercial_segment={"commercialSegment": {"key": "value"}},
            hostname="hostname",
            authorized_agent=AuthorizedAgentSchema(
                name="name",
                surname="surname",
                email="email",
                identity=ColombianIdentificationSchema(
                    document_type=ColombianIdentificationSchemaDocumentType.CC,
                    legal_identifier="legalIdentifier",
                ),
            ),
        )
        """
        _response = self._raw_client.create_company(
            id,
            name=name,
            legal_identifier=legal_identifier,
            commercial_segment=commercial_segment,
            hostname=hostname,
            authorized_agent=authorized_agent,
            request_options=request_options,
        )
        return _response.data

    def actualiza_una_empresa_por_id(
        self,
        id: str,
        *,
        name: typing.Optional[str] = OMIT,
        legal_identifier: typing.Optional[str] = OMIT,
        commercial_segment: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        hostname: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id : str
            ID de la empresa a actualizar

        name : typing.Optional[str]

        legal_identifier : typing.Optional[str]

        commercial_segment : typing.Optional[typing.Dict[str, typing.Any]]

        hostname : typing.Optional[str]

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
        client.company.actualiza_una_empresa_por_id(
            id="id",
        )
        """
        _response = self._raw_client.actualiza_una_empresa_por_id(
            id,
            name=name,
            legal_identifier=legal_identifier,
            commercial_segment=commercial_segment,
            hostname=hostname,
            request_options=request_options,
        )
        return _response.data


class AsyncCompanyClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCompanyClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCompanyClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCompanyClient
        """
        return self._raw_client

    async def get_all_paginated_companies(
        self,
        *,
        page_number: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        filter: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PaginationResponseSchema:
        """
        Parameters
        ----------
        page_number : typing.Optional[int]

        page_size : typing.Optional[int]

        filter : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginationResponseSchema
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.company.get_all_paginated_companies()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_paginated_companies(
            page_number=page_number, page_size=page_size, filter=filter, request_options=request_options
        )
        return _response.data

    async def create_company_id(self, *, request_options: typing.Optional[RequestOptions] = None) -> CompanyIdSchema:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CompanyIdSchema
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.company.create_company_id()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_company_id(request_options=request_options)
        return _response.data

    async def create_company(
        self,
        id: IdSchema,
        *,
        name: str,
        legal_identifier: str,
        commercial_segment: typing.Dict[str, typing.Any],
        hostname: str,
        authorized_agent: AuthorizedAgentSchema,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id : IdSchema

        name : str

        legal_identifier : str

        commercial_segment : typing.Dict[str, typing.Any]

        hostname : str

        authorized_agent : AuthorizedAgentSchema

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            AuthorizedAgentSchema,
            ColombianIdentificationSchema,
            ColombianIdentificationSchemaDocumentType,
        )

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.company.create_company(
                id="id",
                name="name",
                legal_identifier="legalIdentifier",
                commercial_segment={"commercialSegment": {"key": "value"}},
                hostname="hostname",
                authorized_agent=AuthorizedAgentSchema(
                    name="name",
                    surname="surname",
                    email="email",
                    identity=ColombianIdentificationSchema(
                        document_type=ColombianIdentificationSchemaDocumentType.CC,
                        legal_identifier="legalIdentifier",
                    ),
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_company(
            id,
            name=name,
            legal_identifier=legal_identifier,
            commercial_segment=commercial_segment,
            hostname=hostname,
            authorized_agent=authorized_agent,
            request_options=request_options,
        )
        return _response.data

    async def actualiza_una_empresa_por_id(
        self,
        id: str,
        *,
        name: typing.Optional[str] = OMIT,
        legal_identifier: typing.Optional[str] = OMIT,
        commercial_segment: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        hostname: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id : str
            ID de la empresa a actualizar

        name : typing.Optional[str]

        legal_identifier : typing.Optional[str]

        commercial_segment : typing.Optional[typing.Dict[str, typing.Any]]

        hostname : typing.Optional[str]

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
            await client.company.actualiza_una_empresa_por_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.actualiza_una_empresa_por_id(
            id,
            name=name,
            legal_identifier=legal_identifier,
            commercial_segment=commercial_segment,
            hostname=hostname,
            request_options=request_options,
        )
        return _response.data

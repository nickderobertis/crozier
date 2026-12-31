

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.lifecare_calculation import LifecareCalculation
from ..types.lifecare_decision import LifecareDecision
from ..types.lifecare_document import LifecareDocument
from .raw_client import AsyncRawFinancialAssistanceLifecareHistoryClient, RawFinancialAssistanceLifecareHistoryClient


class FinancialAssistanceLifecareHistoryClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawFinancialAssistanceLifecareHistoryClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawFinancialAssistanceLifecareHistoryClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawFinancialAssistanceLifecareHistoryClient
        """
        return self._raw_client

    def list_documents(
        self,
        municipality_id: str,
        namespace: str,
        *,
        party_id: str,
        from_: typing.Optional[dt.date] = None,
        to: typing.Optional[dt.date] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[LifecareDocument]:
        """
        The applicant's Lifecare documents over the period — metadata only (id, title, date, type, owner). Fetch a single document's content via the /documents/{documentId}/content endpoint. The applicant is identified by partyId (resolved to a personnummer via the citizen service). The period defaults to the last 24 months up to today when from/to are omitted.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        party_id : str
            The applicant's partyId (personId GUID)

        from_ : typing.Optional[dt.date]
            Inclusive start of the listing period (ISO date). Defaults to 24 months before 'to'.

        to : typing.Optional[dt.date]
            Inclusive end of the listing period (ISO date). Defaults to today.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[LifecareDocument]
            Successful Operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.financial_assistance_lifecare_history.list_documents(
            municipality_id="municipalityId",
            namespace="namespace",
            party_id="partyId",
        )
        """
        _response = self._raw_client.list_documents(
            municipality_id, namespace, party_id=party_id, from_=from_, to=to, request_options=request_options
        )
        return _response.data

    def read_document_content(
        self,
        municipality_id: str,
        namespace: str,
        document_id: str,
        *,
        party_id: str,
        from_: typing.Optional[dt.date] = None,
        to: typing.Optional[dt.date] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[bytes]:
        """
        Streams a single Lifecare document's content (the generated PDF) straight from Lifecare. caremanagement only forwards the bytes. The document must belong to the given applicant (partyId) — a document id not in that applicant's list for the period yields 404, so a caller cannot read another applicant's document by its Lifecare id. 502 when Lifecare is unreachable; Lifecare answers 404 when the document has no generated PDF (content exists only for PDF-backed document types).

        Parameters
        ----------
        municipality_id : str

        namespace : str

        document_id : str
            The Lifecare document id

        party_id : str
            The applicant's partyId (personId GUID) that owns the document

        from_ : typing.Optional[dt.date]
            Inclusive start of the ownership-check period (ISO date). Defaults to 24 months before 'to'.

        to : typing.Optional[dt.date]
            Inclusive end of the ownership-check period (ISO date). Defaults to today.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]
            Successful Operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.financial_assistance_lifecare_history.read_document_content(
            municipality_id="municipalityId",
            namespace="namespace",
            document_id="documentId",
            party_id="partyId",
        )
        """
        with self._raw_client.read_document_content(
            municipality_id,
            namespace,
            document_id,
            party_id=party_id,
            from_=from_,
            to=to,
            request_options=request_options,
        ) as r:
            yield from r.data

    def list_decisions(
        self,
        municipality_id: str,
        namespace: str,
        *,
        party_id: str,
        from_: typing.Optional[dt.date] = None,
        to: typing.Optional[dt.date] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[LifecareDecision]:
        """
        The applicant's Lifecare decisions over the period — the decision header plus the persons each concerned — served straight from Lifecare. The applicant is identified by partyId (resolved to a personnummer via the citizen service). The period defaults to the last 24 months up to today when from/to are omitted.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        party_id : str
            The applicant's partyId (personId GUID)

        from_ : typing.Optional[dt.date]
            Inclusive start of the listing period (ISO date). Defaults to 24 months before 'to'.

        to : typing.Optional[dt.date]
            Inclusive end of the listing period (ISO date). Defaults to today.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[LifecareDecision]
            Successful Operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.financial_assistance_lifecare_history.list_decisions(
            municipality_id="municipalityId",
            namespace="namespace",
            party_id="partyId",
        )
        """
        _response = self._raw_client.list_decisions(
            municipality_id, namespace, party_id=party_id, from_=from_, to=to, request_options=request_options
        )
        return _response.data

    def list_calculations(
        self,
        municipality_id: str,
        namespace: str,
        *,
        party_id: str,
        from_: typing.Optional[dt.date] = None,
        to: typing.Optional[dt.date] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[LifecareCalculation]:
        """
        The applicant's Lifecare calculations over the period — the full breakdown (header sums plus income, expense, special-expense and household-member rows) the frontend renders straight from Lifecare. The applicant is identified by partyId (resolved to a personnummer via the citizen service). The period defaults to the last 24 months up to today when from/to are omitted.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        party_id : str
            The applicant's partyId (personId GUID)

        from_ : typing.Optional[dt.date]
            Inclusive start of the listing period (ISO date). Defaults to 24 months before 'to'.

        to : typing.Optional[dt.date]
            Inclusive end of the listing period (ISO date). Defaults to today.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[LifecareCalculation]
            Successful Operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.financial_assistance_lifecare_history.list_calculations(
            municipality_id="municipalityId",
            namespace="namespace",
            party_id="partyId",
        )
        """
        _response = self._raw_client.list_calculations(
            municipality_id, namespace, party_id=party_id, from_=from_, to=to, request_options=request_options
        )
        return _response.data


class AsyncFinancialAssistanceLifecareHistoryClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawFinancialAssistanceLifecareHistoryClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawFinancialAssistanceLifecareHistoryClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFinancialAssistanceLifecareHistoryClient
        """
        return self._raw_client

    async def list_documents(
        self,
        municipality_id: str,
        namespace: str,
        *,
        party_id: str,
        from_: typing.Optional[dt.date] = None,
        to: typing.Optional[dt.date] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[LifecareDocument]:
        """
        The applicant's Lifecare documents over the period — metadata only (id, title, date, type, owner). Fetch a single document's content via the /documents/{documentId}/content endpoint. The applicant is identified by partyId (resolved to a personnummer via the citizen service). The period defaults to the last 24 months up to today when from/to are omitted.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        party_id : str
            The applicant's partyId (personId GUID)

        from_ : typing.Optional[dt.date]
            Inclusive start of the listing period (ISO date). Defaults to 24 months before 'to'.

        to : typing.Optional[dt.date]
            Inclusive end of the listing period (ISO date). Defaults to today.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[LifecareDocument]
            Successful Operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.financial_assistance_lifecare_history.list_documents(
                municipality_id="municipalityId",
                namespace="namespace",
                party_id="partyId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_documents(
            municipality_id, namespace, party_id=party_id, from_=from_, to=to, request_options=request_options
        )
        return _response.data

    async def read_document_content(
        self,
        municipality_id: str,
        namespace: str,
        document_id: str,
        *,
        party_id: str,
        from_: typing.Optional[dt.date] = None,
        to: typing.Optional[dt.date] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[bytes]:
        """
        Streams a single Lifecare document's content (the generated PDF) straight from Lifecare. caremanagement only forwards the bytes. The document must belong to the given applicant (partyId) — a document id not in that applicant's list for the period yields 404, so a caller cannot read another applicant's document by its Lifecare id. 502 when Lifecare is unreachable; Lifecare answers 404 when the document has no generated PDF (content exists only for PDF-backed document types).

        Parameters
        ----------
        municipality_id : str

        namespace : str

        document_id : str
            The Lifecare document id

        party_id : str
            The applicant's partyId (personId GUID) that owns the document

        from_ : typing.Optional[dt.date]
            Inclusive start of the ownership-check period (ISO date). Defaults to 24 months before 'to'.

        to : typing.Optional[dt.date]
            Inclusive end of the ownership-check period (ISO date). Defaults to today.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]
            Successful Operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.financial_assistance_lifecare_history.read_document_content(
                municipality_id="municipalityId",
                namespace="namespace",
                document_id="documentId",
                party_id="partyId",
            )


        asyncio.run(main())
        """
        async with self._raw_client.read_document_content(
            municipality_id,
            namespace,
            document_id,
            party_id=party_id,
            from_=from_,
            to=to,
            request_options=request_options,
        ) as r:
            async for _chunk in r.data:
                yield _chunk

    async def list_decisions(
        self,
        municipality_id: str,
        namespace: str,
        *,
        party_id: str,
        from_: typing.Optional[dt.date] = None,
        to: typing.Optional[dt.date] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[LifecareDecision]:
        """
        The applicant's Lifecare decisions over the period — the decision header plus the persons each concerned — served straight from Lifecare. The applicant is identified by partyId (resolved to a personnummer via the citizen service). The period defaults to the last 24 months up to today when from/to are omitted.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        party_id : str
            The applicant's partyId (personId GUID)

        from_ : typing.Optional[dt.date]
            Inclusive start of the listing period (ISO date). Defaults to 24 months before 'to'.

        to : typing.Optional[dt.date]
            Inclusive end of the listing period (ISO date). Defaults to today.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[LifecareDecision]
            Successful Operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.financial_assistance_lifecare_history.list_decisions(
                municipality_id="municipalityId",
                namespace="namespace",
                party_id="partyId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_decisions(
            municipality_id, namespace, party_id=party_id, from_=from_, to=to, request_options=request_options
        )
        return _response.data

    async def list_calculations(
        self,
        municipality_id: str,
        namespace: str,
        *,
        party_id: str,
        from_: typing.Optional[dt.date] = None,
        to: typing.Optional[dt.date] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[LifecareCalculation]:
        """
        The applicant's Lifecare calculations over the period — the full breakdown (header sums plus income, expense, special-expense and household-member rows) the frontend renders straight from Lifecare. The applicant is identified by partyId (resolved to a personnummer via the citizen service). The period defaults to the last 24 months up to today when from/to are omitted.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        party_id : str
            The applicant's partyId (personId GUID)

        from_ : typing.Optional[dt.date]
            Inclusive start of the listing period (ISO date). Defaults to 24 months before 'to'.

        to : typing.Optional[dt.date]
            Inclusive end of the listing period (ISO date). Defaults to today.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[LifecareCalculation]
            Successful Operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.financial_assistance_lifecare_history.list_calculations(
                municipality_id="municipalityId",
                namespace="namespace",
                party_id="partyId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_calculations(
            municipality_id, namespace, party_id=party_id, from_=from_, to=to, request_options=request_options
        )
        return _response.data

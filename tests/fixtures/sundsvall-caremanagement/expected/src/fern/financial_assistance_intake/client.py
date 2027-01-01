

import datetime as dt
import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.actualisation import Actualisation
from ..types.actualisation_response import ActualisationResponse
from ..types.archive_actualisation_request import ArchiveActualisationRequest
from ..types.eligibility_response import EligibilityResponse
from ..types.financial_assistance_metadata import FinancialAssistanceMetadata
from ..types.renewal_prefill import RenewalPrefill
from .raw_client import AsyncRawFinancialAssistanceIntakeClient, RawFinancialAssistanceIntakeClient


OMIT = typing.cast(typing.Any, ...)


class FinancialAssistanceIntakeClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawFinancialAssistanceIntakeClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawFinancialAssistanceIntakeClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawFinancialAssistanceIntakeClient
        """
        return self._raw_client

    def check_eligibility(
        self,
        municipality_id: str,
        namespace: str,
        *,
        applicant: str,
        co_applicant: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EligibilityResponse:
        """
        Given an applicant (and an optional co-applicant) suggests which application — new application / renewal / supplementary application — to offer, checking this system and Lifecare (best-effort).

        Parameters
        ----------
        municipality_id : str

        namespace : str

        applicant : str
            The applicant's partyId (personId GUID)

        co_applicant : typing.Optional[str]
            The co-applicant's (co-applicant) partyId (personId GUID), when applying together with a partner

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EligibilityResponse
            Successful Operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.financial_assistance_intake.check_eligibility(
            municipality_id="municipalityId",
            namespace="namespace",
            applicant="f47ac10b-58cc-4372-a567-0e02b2c3d479",
        )
        """
        _response = self._raw_client.check_eligibility(
            municipality_id, namespace, applicant=applicant, co_applicant=co_applicant, request_options=request_options
        )
        return _response.data

    def archive_to_actualisation(
        self,
        municipality_id: str,
        namespace: str,
        actualisation_id: int,
        *,
        party_id: str,
        file: core.File,
        request: typing.Optional[ArchiveActualisationRequest] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Binds an uploaded document (e.g. a supplementary application) as an attachment to a specific Lifecare actualisation. The target actualisation must belong to the given applicant (partyId) — a foreign actualisation id yields 404 before anything is uploaded. Multipart request: the 'file' part carries the document; the optional 'request' part carries the metadata (errandId, title, documentType, documentSenderType, senderName) — title/documentType/documentSenderType/senderName each fall back to a server default, and the title defaults to the uploaded file name. caremanagement only forwards the bytes to Lifecare. When 'request.errandId' is set, the target actualisation id is recorded on that errand as a Decision(ACTUALISATION), setting the errand's Lifecare actualisation to the one archived to.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        actualisation_id : int
            The target Lifecare actualisation id

        party_id : str
            The applicant's partyId (personId GUID) that owns the target actualisation

        file : core.File
            See core.File for more documentation

        request : typing.Optional[ArchiveActualisationRequest]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.financial_assistance_intake.archive_to_actualisation(
            municipality_id="municipalityId",
            namespace="namespace",
            actualisation_id=1,
            party_id="partyId",
        )
        """
        _response = self._raw_client.archive_to_actualisation(
            municipality_id,
            namespace,
            actualisation_id,
            party_id=party_id,
            file=file,
            request=request,
            request_options=request_options,
        )
        return _response.data

    def create_actualisation(
        self,
        municipality_id: str,
        namespace: str,
        *,
        applicant: str,
        application_month: str,
        errand_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ActualisationResponse:
        """
        Builds the actualisation against the applicant's Lifecare FamilyCare actualisation proposal and creates it in Lifecare, returning the created actualisation id. When the request carries an errandId, the creation is recorded on the errand as a Decision(ACTUALISATION) for the audit trail.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        applicant : str
            The applicant's partyId (personId GUID)

        application_month : str
            The application month (ISO year-month, yyyy-MM); the actualisation's intake date is the first day of this month

        errand_id : typing.Optional[str]
            The id of the caremanagement errand the actualisation concerns. When present, a Decision(ACTUALISATION) recording the created Lifecare actualisation id is added to the errand's audit trail; when omitted, the actualisation is created without recording anything on an errand.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActualisationResponse
            Successful Operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.financial_assistance_intake.create_actualisation(
            municipality_id="municipalityId",
            namespace="namespace",
            applicant="f47ac10b-58cc-4372-a567-0e02b2c3d479",
            application_month="2026-06",
        )
        """
        _response = self._raw_client.create_actualisation(
            municipality_id,
            namespace,
            applicant=applicant,
            application_month=application_month,
            errand_id=errand_id,
            request_options=request_options,
        )
        return _response.data

    def prefill(
        self,
        municipality_id: str,
        namespace: str,
        *,
        party_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RenewalPrefill:
        """
        Returns the household children from the applicant's most recent Lifecare calculation to pre-fill a financial assistance renewal. The applicant is identified by partyId (resolved to a personnummer via the citizen service). Only children are pre-filled — the applicant is the logged-in citizen and the co-applicant comes from the portal. Best-effort — degrades to an empty result (lifecareChecked=false) when the partyId cannot be resolved or Lifecare is unreachable.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        party_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RenewalPrefill
            Successful Operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.financial_assistance_intake.prefill(
            municipality_id="municipalityId",
            namespace="namespace",
            party_id="partyId",
        )
        """
        _response = self._raw_client.prefill(
            municipality_id, namespace, party_id=party_id, request_options=request_options
        )
        return _response.data

    def get_metadata(
        self, municipality_id: str, namespace: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> FinancialAssistanceMetadata:
        """
        The complete income and cost type catalogue the frontend feeds its financial assistance dropdowns from. Each type carries a code, the citizen Mina-sidor label (externalDisplayName), the matching Lifecare caseworker dropdown label (internalDisplayName), the Mina-sidor form group as a stable code (HOUSING / WORK_AND_STUDIES / HEALTH / OTHER — null for income) and citizenReportable. citizenReportable=true types are the Mina-sidor form (code = the Income.incomeType / Cost.costType value, externalDisplayName set); citizenReportable=false types are caseworker-only Lifecare dropdowns (internalDisplayName only, externalDisplayName null, their codes are NOT citizen payload values). Static; a label/grouping layer that never changes the payload codes.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FinancialAssistanceMetadata
            Successful Operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.financial_assistance_intake.get_metadata(
            municipality_id="municipalityId",
            namespace="namespace",
        )
        """
        _response = self._raw_client.get_metadata(municipality_id, namespace, request_options=request_options)
        return _response.data

    def list_actualisations(
        self,
        municipality_id: str,
        namespace: str,
        *,
        party_id: str,
        from_: typing.Optional[dt.date] = None,
        to: typing.Optional[dt.date] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Actualisation]:
        """
        The Lifecare actualisations (case intakes) registered on the applicant — what the frontend lists so a caseworker can pick which actualisation to archive a supplementary application to. The applicant is identified by partyId (resolved to a personnummer via the citizen service). The period defaults to the last 24 months up to today when from/to are omitted.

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
        typing.List[Actualisation]
            Successful Operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.financial_assistance_intake.list_actualisations(
            municipality_id="municipalityId",
            namespace="namespace",
            party_id="partyId",
        )
        """
        _response = self._raw_client.list_actualisations(
            municipality_id, namespace, party_id=party_id, from_=from_, to=to, request_options=request_options
        )
        return _response.data


class AsyncFinancialAssistanceIntakeClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawFinancialAssistanceIntakeClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawFinancialAssistanceIntakeClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFinancialAssistanceIntakeClient
        """
        return self._raw_client

    async def check_eligibility(
        self,
        municipality_id: str,
        namespace: str,
        *,
        applicant: str,
        co_applicant: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EligibilityResponse:
        """
        Given an applicant (and an optional co-applicant) suggests which application — new application / renewal / supplementary application — to offer, checking this system and Lifecare (best-effort).

        Parameters
        ----------
        municipality_id : str

        namespace : str

        applicant : str
            The applicant's partyId (personId GUID)

        co_applicant : typing.Optional[str]
            The co-applicant's (co-applicant) partyId (personId GUID), when applying together with a partner

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EligibilityResponse
            Successful Operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.financial_assistance_intake.check_eligibility(
                municipality_id="municipalityId",
                namespace="namespace",
                applicant="f47ac10b-58cc-4372-a567-0e02b2c3d479",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.check_eligibility(
            municipality_id, namespace, applicant=applicant, co_applicant=co_applicant, request_options=request_options
        )
        return _response.data

    async def archive_to_actualisation(
        self,
        municipality_id: str,
        namespace: str,
        actualisation_id: int,
        *,
        party_id: str,
        file: core.File,
        request: typing.Optional[ArchiveActualisationRequest] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Binds an uploaded document (e.g. a supplementary application) as an attachment to a specific Lifecare actualisation. The target actualisation must belong to the given applicant (partyId) — a foreign actualisation id yields 404 before anything is uploaded. Multipart request: the 'file' part carries the document; the optional 'request' part carries the metadata (errandId, title, documentType, documentSenderType, senderName) — title/documentType/documentSenderType/senderName each fall back to a server default, and the title defaults to the uploaded file name. caremanagement only forwards the bytes to Lifecare. When 'request.errandId' is set, the target actualisation id is recorded on that errand as a Decision(ACTUALISATION), setting the errand's Lifecare actualisation to the one archived to.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        actualisation_id : int
            The target Lifecare actualisation id

        party_id : str
            The applicant's partyId (personId GUID) that owns the target actualisation

        file : core.File
            See core.File for more documentation

        request : typing.Optional[ArchiveActualisationRequest]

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
            await client.financial_assistance_intake.archive_to_actualisation(
                municipality_id="municipalityId",
                namespace="namespace",
                actualisation_id=1,
                party_id="partyId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.archive_to_actualisation(
            municipality_id,
            namespace,
            actualisation_id,
            party_id=party_id,
            file=file,
            request=request,
            request_options=request_options,
        )
        return _response.data

    async def create_actualisation(
        self,
        municipality_id: str,
        namespace: str,
        *,
        applicant: str,
        application_month: str,
        errand_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ActualisationResponse:
        """
        Builds the actualisation against the applicant's Lifecare FamilyCare actualisation proposal and creates it in Lifecare, returning the created actualisation id. When the request carries an errandId, the creation is recorded on the errand as a Decision(ACTUALISATION) for the audit trail.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        applicant : str
            The applicant's partyId (personId GUID)

        application_month : str
            The application month (ISO year-month, yyyy-MM); the actualisation's intake date is the first day of this month

        errand_id : typing.Optional[str]
            The id of the caremanagement errand the actualisation concerns. When present, a Decision(ACTUALISATION) recording the created Lifecare actualisation id is added to the errand's audit trail; when omitted, the actualisation is created without recording anything on an errand.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActualisationResponse
            Successful Operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.financial_assistance_intake.create_actualisation(
                municipality_id="municipalityId",
                namespace="namespace",
                applicant="f47ac10b-58cc-4372-a567-0e02b2c3d479",
                application_month="2026-06",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_actualisation(
            municipality_id,
            namespace,
            applicant=applicant,
            application_month=application_month,
            errand_id=errand_id,
            request_options=request_options,
        )
        return _response.data

    async def prefill(
        self,
        municipality_id: str,
        namespace: str,
        *,
        party_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RenewalPrefill:
        """
        Returns the household children from the applicant's most recent Lifecare calculation to pre-fill a financial assistance renewal. The applicant is identified by partyId (resolved to a personnummer via the citizen service). Only children are pre-filled — the applicant is the logged-in citizen and the co-applicant comes from the portal. Best-effort — degrades to an empty result (lifecareChecked=false) when the partyId cannot be resolved or Lifecare is unreachable.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        party_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RenewalPrefill
            Successful Operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.financial_assistance_intake.prefill(
                municipality_id="municipalityId",
                namespace="namespace",
                party_id="partyId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.prefill(
            municipality_id, namespace, party_id=party_id, request_options=request_options
        )
        return _response.data

    async def get_metadata(
        self, municipality_id: str, namespace: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> FinancialAssistanceMetadata:
        """
        The complete income and cost type catalogue the frontend feeds its financial assistance dropdowns from. Each type carries a code, the citizen Mina-sidor label (externalDisplayName), the matching Lifecare caseworker dropdown label (internalDisplayName), the Mina-sidor form group as a stable code (HOUSING / WORK_AND_STUDIES / HEALTH / OTHER — null for income) and citizenReportable. citizenReportable=true types are the Mina-sidor form (code = the Income.incomeType / Cost.costType value, externalDisplayName set); citizenReportable=false types are caseworker-only Lifecare dropdowns (internalDisplayName only, externalDisplayName null, their codes are NOT citizen payload values). Static; a label/grouping layer that never changes the payload codes.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FinancialAssistanceMetadata
            Successful Operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.financial_assistance_intake.get_metadata(
                municipality_id="municipalityId",
                namespace="namespace",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_metadata(municipality_id, namespace, request_options=request_options)
        return _response.data

    async def list_actualisations(
        self,
        municipality_id: str,
        namespace: str,
        *,
        party_id: str,
        from_: typing.Optional[dt.date] = None,
        to: typing.Optional[dt.date] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Actualisation]:
        """
        The Lifecare actualisations (case intakes) registered on the applicant — what the frontend lists so a caseworker can pick which actualisation to archive a supplementary application to. The applicant is identified by partyId (resolved to a personnummer via the citizen service). The period defaults to the last 24 months up to today when from/to are omitted.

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
        typing.List[Actualisation]
            Successful Operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.financial_assistance_intake.list_actualisations(
                municipality_id="municipalityId",
                namespace="namespace",
                party_id="partyId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_actualisations(
            municipality_id, namespace, party_id=party_id, from_=from_, to=to, request_options=request_options
        )
        return _response.data

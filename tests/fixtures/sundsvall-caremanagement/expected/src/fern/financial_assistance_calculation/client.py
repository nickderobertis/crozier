

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.calculation_draft import CalculationDraft
from ..types.calculation_response import CalculationResponse
from .raw_client import AsyncRawFinancialAssistanceCalculationClient, RawFinancialAssistanceCalculationClient
from .types.norm_header_input_norm_type_item import NormHeaderInputNormTypeItem


OMIT = typing.cast(typing.Any, ...)


class FinancialAssistanceCalculationClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawFinancialAssistanceCalculationClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawFinancialAssistanceCalculationClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawFinancialAssistanceCalculationClient
        """
        return self._raw_client

    def prepare_calculation(
        self,
        municipality_id: str,
        namespace: str,
        *,
        applicant: str,
        application_month: str,
        errand_id: str,
        co_applicant: typing.Optional[str] = OMIT,
        classified_incomes: typing.Optional[str] = OMIT,
        unhandled_incomes: typing.Optional[typing.Sequence[str]] = OMIT,
        change_warnings: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CalculationResponse:
        """
        Reports whether this month's classified incomes cover every income type the previous calculation had (informationComplete + missingIncomeTypes), records the income warnings on the errand as a single Decision(RECOMMENDATION), and reflects completeness in the errand status (SUPPLEMENT_REQUESTED ⇄ AWAITING_DECISION). Does NOT create a calculation in Lifecare — the financial assistance process calls this each daily loop. Use /commit after a decision to create it in Lifecare.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        applicant : str
            The applicant's partyId (personId GUID)

        application_month : str
            The application month (ISO year-month, yyyy-MM)

        errand_id : str
            The id of the caremanagement errand the calculation concerns — used to load the errand and, on the daily prepare, to record the Decision(RECOMMENDATION) the caseworker reviews.

        co_applicant : typing.Optional[str]
            The co-applicant's (co-applicant) partyId (personId GUID), when applying together with a partner

        classified_incomes : typing.Optional[str]
            The incomes classified by the operaton rules (the evaluate-income-rules worker output), as JSON. When present, caremanagement maps these to FamilyCare income rows instead of fetching SSBTEK and evaluating the raw list itself.

        unhandled_incomes : typing.Optional[typing.Sequence[str]]
            The unhandled-income warnings from the operaton rules, recorded on the errand recommendation

        change_warnings : typing.Optional[typing.Sequence[str]]
            The period-over-period change warnings from the operaton rules, recorded on the errand recommendation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CalculationResponse
            Successful Operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.financial_assistance_calculation.prepare_calculation(
            municipality_id="municipalityId",
            namespace="namespace",
            applicant="f47ac10b-58cc-4372-a567-0e02b2c3d479",
            application_month="2026-06",
            errand_id="cb20c51f-fcf3-42c0-b613-de563634a8ec",
        )
        """
        _response = self._raw_client.prepare_calculation(
            municipality_id,
            namespace,
            applicant=applicant,
            application_month=application_month,
            errand_id=errand_id,
            co_applicant=co_applicant,
            classified_incomes=classified_incomes,
            unhandled_incomes=unhandled_incomes,
            change_warnings=change_warnings,
            request_options=request_options,
        )
        return _response.data

    def commit_from_application(
        self,
        municipality_id: str,
        namespace: str,
        *,
        applicant: str,
        application_month: str,
        errand_id: str,
        co_applicant: typing.Optional[str] = OMIT,
        classified_incomes: typing.Optional[str] = OMIT,
        unhandled_incomes: typing.Optional[typing.Sequence[str]] = OMIT,
        change_warnings: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CalculationResponse:
        """
        Builds the calculation from the data the citizen declared in the application — incomes resolved to FamilyCare types by name, expenses and household from the same feeder the renewal path uses — and creates it in Lifecare FamilyCare in one shot, returning the created calculation id. No SSBTEK, no daily loop, no caseworker draft. Used by the new application process.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        applicant : str
            The applicant's partyId (personId GUID)

        application_month : str
            The application month (ISO year-month, yyyy-MM)

        errand_id : str
            The id of the caremanagement errand the calculation concerns — used to load the errand and, on the daily prepare, to record the Decision(RECOMMENDATION) the caseworker reviews.

        co_applicant : typing.Optional[str]
            The co-applicant's (co-applicant) partyId (personId GUID), when applying together with a partner

        classified_incomes : typing.Optional[str]
            The incomes classified by the operaton rules (the evaluate-income-rules worker output), as JSON. When present, caremanagement maps these to FamilyCare income rows instead of fetching SSBTEK and evaluating the raw list itself.

        unhandled_incomes : typing.Optional[typing.Sequence[str]]
            The unhandled-income warnings from the operaton rules, recorded on the errand recommendation

        change_warnings : typing.Optional[typing.Sequence[str]]
            The period-over-period change warnings from the operaton rules, recorded on the errand recommendation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CalculationResponse
            Successful Operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.financial_assistance_calculation.commit_from_application(
            municipality_id="municipalityId",
            namespace="namespace",
            applicant="f47ac10b-58cc-4372-a567-0e02b2c3d479",
            application_month="2026-06",
            errand_id="cb20c51f-fcf3-42c0-b613-de563634a8ec",
        )
        """
        _response = self._raw_client.commit_from_application(
            municipality_id,
            namespace,
            applicant=applicant,
            application_month=application_month,
            errand_id=errand_id,
            co_applicant=co_applicant,
            classified_incomes=classified_incomes,
            unhandled_incomes=unhandled_incomes,
            change_warnings=change_warnings,
            request_options=request_options,
        )
        return _response.data

    def commit_calculation(
        self,
        municipality_id: str,
        namespace: str,
        *,
        applicant: str,
        application_month: str,
        errand_id: str,
        co_applicant: typing.Optional[str] = OMIT,
        classified_incomes: typing.Optional[str] = OMIT,
        unhandled_incomes: typing.Optional[typing.Sequence[str]] = OMIT,
        change_warnings: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CalculationResponse:
        """
        Builds the calculation from the classified incomes and creates it in Lifecare FamilyCare, returning the created calculation id. Called once a decision is taken — never during the daily SSBTEK loop.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        applicant : str
            The applicant's partyId (personId GUID)

        application_month : str
            The application month (ISO year-month, yyyy-MM)

        errand_id : str
            The id of the caremanagement errand the calculation concerns — used to load the errand and, on the daily prepare, to record the Decision(RECOMMENDATION) the caseworker reviews.

        co_applicant : typing.Optional[str]
            The co-applicant's (co-applicant) partyId (personId GUID), when applying together with a partner

        classified_incomes : typing.Optional[str]
            The incomes classified by the operaton rules (the evaluate-income-rules worker output), as JSON. When present, caremanagement maps these to FamilyCare income rows instead of fetching SSBTEK and evaluating the raw list itself.

        unhandled_incomes : typing.Optional[typing.Sequence[str]]
            The unhandled-income warnings from the operaton rules, recorded on the errand recommendation

        change_warnings : typing.Optional[typing.Sequence[str]]
            The period-over-period change warnings from the operaton rules, recorded on the errand recommendation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CalculationResponse
            Successful Operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.financial_assistance_calculation.commit_calculation(
            municipality_id="municipalityId",
            namespace="namespace",
            applicant="f47ac10b-58cc-4372-a567-0e02b2c3d479",
            application_month="2026-06",
            errand_id="cb20c51f-fcf3-42c0-b613-de563634a8ec",
        )
        """
        _response = self._raw_client.commit_calculation(
            municipality_id,
            namespace,
            applicant=applicant,
            application_month=application_month,
            errand_id=errand_id,
            co_applicant=co_applicant,
            classified_incomes=classified_incomes,
            unhandled_incomes=unhandled_incomes,
            change_warnings=change_warnings,
            request_options=request_options,
        )
        return _response.data

    def patch_draft_header(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        norm_id: typing.Optional[int] = OMIT,
        norm_type: typing.Optional[typing.Sequence[NormHeaderInputNormTypeItem]] = OMIT,
        calculation_from_date: typing.Optional[dt.date] = OMIT,
        calculation_to_date: typing.Optional[dt.date] = OMIT,
        calculation_date: typing.Optional[dt.date] = OMIT,
        has_custom_household_size: typing.Optional[bool] = OMIT,
        household_size: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CalculationDraft:
        """
        Set the norm, the calculation date window (from/to/date) and the custom household size (common costs). 404 when no draft exists.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        norm_id : typing.Optional[int]
            The selected FamilyCare norm id (Norm)

        norm_type : typing.Optional[typing.Sequence[NormHeaderInputNormTypeItem]]

        calculation_from_date : typing.Optional[dt.date]
            Calculation period start (from)

        calculation_to_date : typing.Optional[dt.date]
            Calculation period end (to)

        calculation_date : typing.Optional[dt.date]
            Calculation date (calculation date)

        has_custom_household_size : typing.Optional[bool]
            Whether a custom household size is used

        household_size : typing.Optional[int]
            The custom household size

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CalculationDraft
            Successful Operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.financial_assistance_calculation.patch_draft_header(
            municipality_id="municipalityId",
            namespace="namespace",
            errand_id="errandId",
        )
        """
        _response = self._raw_client.patch_draft_header(
            municipality_id,
            namespace,
            errand_id,
            norm_id=norm_id,
            norm_type=norm_type,
            calculation_from_date=calculation_from_date,
            calculation_to_date=calculation_to_date,
            calculation_date=calculation_date,
            has_custom_household_size=has_custom_household_size,
            household_size=household_size,
            request_options=request_options,
        )
        return _response.data

    def get_draft(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CalculationDraft:
        """
        The FamilyCare income rows the financial assistance process prepared (not yet created in Lifecare) for the caseworker to review and edit before a decision. 404 when no draft exists yet.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CalculationDraft
            Successful Operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.financial_assistance_calculation.get_draft(
            municipality_id="municipalityId",
            namespace="namespace",
            errand_id="errandId",
        )
        """
        _response = self._raw_client.get_draft(municipality_id, namespace, errand_id, request_options=request_options)
        return _response.data


class AsyncFinancialAssistanceCalculationClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawFinancialAssistanceCalculationClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawFinancialAssistanceCalculationClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFinancialAssistanceCalculationClient
        """
        return self._raw_client

    async def prepare_calculation(
        self,
        municipality_id: str,
        namespace: str,
        *,
        applicant: str,
        application_month: str,
        errand_id: str,
        co_applicant: typing.Optional[str] = OMIT,
        classified_incomes: typing.Optional[str] = OMIT,
        unhandled_incomes: typing.Optional[typing.Sequence[str]] = OMIT,
        change_warnings: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CalculationResponse:
        """
        Reports whether this month's classified incomes cover every income type the previous calculation had (informationComplete + missingIncomeTypes), records the income warnings on the errand as a single Decision(RECOMMENDATION), and reflects completeness in the errand status (SUPPLEMENT_REQUESTED ⇄ AWAITING_DECISION). Does NOT create a calculation in Lifecare — the financial assistance process calls this each daily loop. Use /commit after a decision to create it in Lifecare.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        applicant : str
            The applicant's partyId (personId GUID)

        application_month : str
            The application month (ISO year-month, yyyy-MM)

        errand_id : str
            The id of the caremanagement errand the calculation concerns — used to load the errand and, on the daily prepare, to record the Decision(RECOMMENDATION) the caseworker reviews.

        co_applicant : typing.Optional[str]
            The co-applicant's (co-applicant) partyId (personId GUID), when applying together with a partner

        classified_incomes : typing.Optional[str]
            The incomes classified by the operaton rules (the evaluate-income-rules worker output), as JSON. When present, caremanagement maps these to FamilyCare income rows instead of fetching SSBTEK and evaluating the raw list itself.

        unhandled_incomes : typing.Optional[typing.Sequence[str]]
            The unhandled-income warnings from the operaton rules, recorded on the errand recommendation

        change_warnings : typing.Optional[typing.Sequence[str]]
            The period-over-period change warnings from the operaton rules, recorded on the errand recommendation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CalculationResponse
            Successful Operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.financial_assistance_calculation.prepare_calculation(
                municipality_id="municipalityId",
                namespace="namespace",
                applicant="f47ac10b-58cc-4372-a567-0e02b2c3d479",
                application_month="2026-06",
                errand_id="cb20c51f-fcf3-42c0-b613-de563634a8ec",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.prepare_calculation(
            municipality_id,
            namespace,
            applicant=applicant,
            application_month=application_month,
            errand_id=errand_id,
            co_applicant=co_applicant,
            classified_incomes=classified_incomes,
            unhandled_incomes=unhandled_incomes,
            change_warnings=change_warnings,
            request_options=request_options,
        )
        return _response.data

    async def commit_from_application(
        self,
        municipality_id: str,
        namespace: str,
        *,
        applicant: str,
        application_month: str,
        errand_id: str,
        co_applicant: typing.Optional[str] = OMIT,
        classified_incomes: typing.Optional[str] = OMIT,
        unhandled_incomes: typing.Optional[typing.Sequence[str]] = OMIT,
        change_warnings: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CalculationResponse:
        """
        Builds the calculation from the data the citizen declared in the application — incomes resolved to FamilyCare types by name, expenses and household from the same feeder the renewal path uses — and creates it in Lifecare FamilyCare in one shot, returning the created calculation id. No SSBTEK, no daily loop, no caseworker draft. Used by the new application process.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        applicant : str
            The applicant's partyId (personId GUID)

        application_month : str
            The application month (ISO year-month, yyyy-MM)

        errand_id : str
            The id of the caremanagement errand the calculation concerns — used to load the errand and, on the daily prepare, to record the Decision(RECOMMENDATION) the caseworker reviews.

        co_applicant : typing.Optional[str]
            The co-applicant's (co-applicant) partyId (personId GUID), when applying together with a partner

        classified_incomes : typing.Optional[str]
            The incomes classified by the operaton rules (the evaluate-income-rules worker output), as JSON. When present, caremanagement maps these to FamilyCare income rows instead of fetching SSBTEK and evaluating the raw list itself.

        unhandled_incomes : typing.Optional[typing.Sequence[str]]
            The unhandled-income warnings from the operaton rules, recorded on the errand recommendation

        change_warnings : typing.Optional[typing.Sequence[str]]
            The period-over-period change warnings from the operaton rules, recorded on the errand recommendation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CalculationResponse
            Successful Operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.financial_assistance_calculation.commit_from_application(
                municipality_id="municipalityId",
                namespace="namespace",
                applicant="f47ac10b-58cc-4372-a567-0e02b2c3d479",
                application_month="2026-06",
                errand_id="cb20c51f-fcf3-42c0-b613-de563634a8ec",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.commit_from_application(
            municipality_id,
            namespace,
            applicant=applicant,
            application_month=application_month,
            errand_id=errand_id,
            co_applicant=co_applicant,
            classified_incomes=classified_incomes,
            unhandled_incomes=unhandled_incomes,
            change_warnings=change_warnings,
            request_options=request_options,
        )
        return _response.data

    async def commit_calculation(
        self,
        municipality_id: str,
        namespace: str,
        *,
        applicant: str,
        application_month: str,
        errand_id: str,
        co_applicant: typing.Optional[str] = OMIT,
        classified_incomes: typing.Optional[str] = OMIT,
        unhandled_incomes: typing.Optional[typing.Sequence[str]] = OMIT,
        change_warnings: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CalculationResponse:
        """
        Builds the calculation from the classified incomes and creates it in Lifecare FamilyCare, returning the created calculation id. Called once a decision is taken — never during the daily SSBTEK loop.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        applicant : str
            The applicant's partyId (personId GUID)

        application_month : str
            The application month (ISO year-month, yyyy-MM)

        errand_id : str
            The id of the caremanagement errand the calculation concerns — used to load the errand and, on the daily prepare, to record the Decision(RECOMMENDATION) the caseworker reviews.

        co_applicant : typing.Optional[str]
            The co-applicant's (co-applicant) partyId (personId GUID), when applying together with a partner

        classified_incomes : typing.Optional[str]
            The incomes classified by the operaton rules (the evaluate-income-rules worker output), as JSON. When present, caremanagement maps these to FamilyCare income rows instead of fetching SSBTEK and evaluating the raw list itself.

        unhandled_incomes : typing.Optional[typing.Sequence[str]]
            The unhandled-income warnings from the operaton rules, recorded on the errand recommendation

        change_warnings : typing.Optional[typing.Sequence[str]]
            The period-over-period change warnings from the operaton rules, recorded on the errand recommendation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CalculationResponse
            Successful Operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.financial_assistance_calculation.commit_calculation(
                municipality_id="municipalityId",
                namespace="namespace",
                applicant="f47ac10b-58cc-4372-a567-0e02b2c3d479",
                application_month="2026-06",
                errand_id="cb20c51f-fcf3-42c0-b613-de563634a8ec",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.commit_calculation(
            municipality_id,
            namespace,
            applicant=applicant,
            application_month=application_month,
            errand_id=errand_id,
            co_applicant=co_applicant,
            classified_incomes=classified_incomes,
            unhandled_incomes=unhandled_incomes,
            change_warnings=change_warnings,
            request_options=request_options,
        )
        return _response.data

    async def patch_draft_header(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        norm_id: typing.Optional[int] = OMIT,
        norm_type: typing.Optional[typing.Sequence[NormHeaderInputNormTypeItem]] = OMIT,
        calculation_from_date: typing.Optional[dt.date] = OMIT,
        calculation_to_date: typing.Optional[dt.date] = OMIT,
        calculation_date: typing.Optional[dt.date] = OMIT,
        has_custom_household_size: typing.Optional[bool] = OMIT,
        household_size: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CalculationDraft:
        """
        Set the norm, the calculation date window (from/to/date) and the custom household size (common costs). 404 when no draft exists.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        norm_id : typing.Optional[int]
            The selected FamilyCare norm id (Norm)

        norm_type : typing.Optional[typing.Sequence[NormHeaderInputNormTypeItem]]

        calculation_from_date : typing.Optional[dt.date]
            Calculation period start (from)

        calculation_to_date : typing.Optional[dt.date]
            Calculation period end (to)

        calculation_date : typing.Optional[dt.date]
            Calculation date (calculation date)

        has_custom_household_size : typing.Optional[bool]
            Whether a custom household size is used

        household_size : typing.Optional[int]
            The custom household size

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CalculationDraft
            Successful Operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.financial_assistance_calculation.patch_draft_header(
                municipality_id="municipalityId",
                namespace="namespace",
                errand_id="errandId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.patch_draft_header(
            municipality_id,
            namespace,
            errand_id,
            norm_id=norm_id,
            norm_type=norm_type,
            calculation_from_date=calculation_from_date,
            calculation_to_date=calculation_to_date,
            calculation_date=calculation_date,
            has_custom_household_size=has_custom_household_size,
            household_size=household_size,
            request_options=request_options,
        )
        return _response.data

    async def get_draft(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CalculationDraft:
        """
        The FamilyCare income rows the financial assistance process prepared (not yet created in Lifecare) for the caseworker to review and edit before a decision. 404 when no draft exists yet.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CalculationDraft
            Successful Operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.financial_assistance_calculation.get_draft(
                municipality_id="municipalityId",
                namespace="namespace",
                errand_id="errandId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_draft(
            municipality_id, namespace, errand_id, request_options=request_options
        )
        return _response.data

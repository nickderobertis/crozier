

import datetime as dt
import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.asset import Asset
from ..types.child import Child
from ..types.cost import Cost
from ..types.create_financial_assistance_request import CreateFinancialAssistanceRequest
from ..types.financial_assistance_data_application_type import FinancialAssistanceDataApplicationType
from ..types.financial_assistance_data_housing_form import FinancialAssistanceDataHousingForm
from ..types.financial_assistance_data_marital_status import FinancialAssistanceDataMaritalStatus
from ..types.financial_assistance_data_norm_type_item import FinancialAssistanceDataNormTypeItem
from ..types.financial_assistance_data_period_choice import FinancialAssistanceDataPeriodChoice
from ..types.financial_assistance_view import FinancialAssistanceView
from ..types.form_snapshot import FormSnapshot
from ..types.income import Income
from ..types.job_application import JobApplication
from ..types.pending_benefit import PendingBenefit
from ..types.person import Person
from ..types.planned_activity import PlannedActivity
from ..types.planning import Planning
from .raw_client import AsyncRawFinancialAssistanceErrandsClient, RawFinancialAssistanceErrandsClient


OMIT = typing.cast(typing.Any, ...)


class FinancialAssistanceErrandsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawFinancialAssistanceErrandsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawFinancialAssistanceErrandsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawFinancialAssistanceErrandsClient
        """
        return self._raw_client

    def create_errand1(
        self,
        municipality_id: str,
        namespace: str,
        type_slug: str,
        *,
        request: CreateFinancialAssistanceRequest,
        attachments: typing.Optional[typing.List[core.File]] = OMIT,
        case_data: typing.Optional[core.File] = OMIT,
        form_snapshot: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Multipart request. The 'request' part carries the application (JSON); the optional 'attachments' part carries the citizen's supporting files (any type); the optional 'caseData' part carries the application snapshot (case data), stored as a single CASE_DATA attachment renamed to {errandNumber}.pdf; the optional 'formSnapshot' part carries the self-describing JSON snapshot of the form exactly as the applicant saw it (every question, help/info/notice text, option label and answer), captured write-once for the legal record and readable back via GET .../form-snapshot. typeSlug is one of financial-assistance-new, financial-assistance-renewal, financial-assistance-supplementary. Each attachment is stored on the errand, and a single combined PDF merging them all is generated and stored alongside.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        type_slug : str

        request : CreateFinancialAssistanceRequest

        attachments : typing.Optional[typing.List[core.File]]
            See core.File for more documentation

        case_data : typing.Optional[core.File]
            See core.File for more documentation

        form_snapshot : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import CreateFinancialAssistanceRequest, FernApi

        client = FernApi()
        client.financial_assistance_errands.create_errand1(
            municipality_id="municipalityId",
            namespace="namespace",
            type_slug="typeSlug",
            request=CreateFinancialAssistanceRequest(),
        )
        """
        _response = self._raw_client.create_errand1(
            municipality_id,
            namespace,
            type_slug,
            request=request,
            attachments=attachments,
            case_data=case_data,
            form_snapshot=form_snapshot,
            request_options=request_options,
        )
        return _response.data

    def update_data(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        application_type: typing.Optional[FinancialAssistanceDataApplicationType] = OMIT,
        marital_status: typing.Optional[FinancialAssistanceDataMaritalStatus] = OMIT,
        period_month: typing.Optional[int] = OMIT,
        period_year: typing.Optional[int] = OMIT,
        period_choice: typing.Optional[FinancialAssistanceDataPeriodChoice] = OMIT,
        norm_type: typing.Optional[typing.Sequence[FinancialAssistanceDataNormTypeItem]] = OMIT,
        other_benefit_description: typing.Optional[str] = OMIT,
        livelihood_description: typing.Optional[str] = OMIT,
        has_children_under21: typing.Optional[bool] = OMIT,
        children_residence_changed: typing.Optional[bool] = OMIT,
        children_residence_change_description: typing.Optional[str] = OMIT,
        housing_form: typing.Optional[FinancialAssistanceDataHousingForm] = OMIT,
        housing_person_count: typing.Optional[int] = OMIT,
        housing_rooms_plus_kitchen: typing.Optional[int] = OMIT,
        housing_description: typing.Optional[str] = OMIT,
        housing_changed: typing.Optional[bool] = OMIT,
        housing_change_description: typing.Optional[str] = OMIT,
        has_incomes: typing.Optional[bool] = OMIT,
        has_pending_benefits: typing.Optional[bool] = OMIT,
        has_assets: typing.Optional[bool] = OMIT,
        stays_in_municipality: typing.Optional[bool] = OMIT,
        stay_description: typing.Optional[str] = OMIT,
        attestation: typing.Optional[bool] = OMIT,
        attested_at: typing.Optional[dt.datetime] = OMIT,
        children: typing.Optional[typing.Sequence[Child]] = OMIT,
        costs: typing.Optional[typing.Sequence[Cost]] = OMIT,
        incomes: typing.Optional[typing.Sequence[Income]] = OMIT,
        pending_benefits: typing.Optional[typing.Sequence[PendingBenefit]] = OMIT,
        assets: typing.Optional[typing.Sequence[Asset]] = OMIT,
        persons: typing.Optional[typing.Sequence[Person]] = OMIT,
        plannings: typing.Optional[typing.Sequence[Planning]] = OMIT,
        planned_activities: typing.Optional[typing.Sequence[PlannedActivity]] = OMIT,
        job_applications: typing.Optional[typing.Sequence[JobApplication]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        PATCH semantics: non-null fields replace the stored values, null fields are left untouched. Server-owned fields (applicationType, lastDailyRunAt, timestamps) are never written from client data.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        application_type : typing.Optional[FinancialAssistanceDataApplicationType]
            The type of application

        marital_status : typing.Optional[FinancialAssistanceDataMaritalStatus]
            Marital status of the applicant

        period_month : typing.Optional[int]
            The month the application period concerns

        period_year : typing.Optional[int]
            The year the application period concerns

        period_choice : typing.Optional[FinancialAssistanceDataPeriodChoice]
            Choice of application period

        norm_type : typing.Optional[typing.Sequence[FinancialAssistanceDataNormTypeItem]]

        other_benefit_description : typing.Optional[str]
            Description of the other benefit

        livelihood_description : typing.Optional[str]
            Description of the applicant's livelihood

        has_children_under21 : typing.Optional[bool]
            Whether the household has children under 21

        children_residence_changed : typing.Optional[bool]
            Whether the children's residence situation has changed

        children_residence_change_description : typing.Optional[str]
            Description of the change in children's residence

        housing_form : typing.Optional[FinancialAssistanceDataHousingForm]
            The household's housing form

        housing_person_count : typing.Optional[int]
            Total number of persons (adults and children) living in the housing

        housing_rooms_plus_kitchen : typing.Optional[int]
            Number of rooms plus kitchen

        housing_description : typing.Optional[str]
            Free text description of the housing

        housing_changed : typing.Optional[bool]
            Whether the housing situation has changed

        housing_change_description : typing.Optional[str]
            Description of the housing change

        has_incomes : typing.Optional[bool]
            Whether the household has incomes

        has_pending_benefits : typing.Optional[bool]
            Whether the household has pending benefits

        has_assets : typing.Optional[bool]
            Whether the household has assets

        stays_in_municipality : typing.Optional[bool]
            Whether the applicant stays in the municipality

        stay_description : typing.Optional[str]
            Description of the applicant's stay

        attestation : typing.Optional[bool]
            Whether the applicant has attested the application

        attested_at : typing.Optional[dt.datetime]
            When the application was attested

        children : typing.Optional[typing.Sequence[Child]]
            Children included in the application

        costs : typing.Optional[typing.Sequence[Cost]]
            Costs applied for

        incomes : typing.Optional[typing.Sequence[Income]]
            Incomes reported

        pending_benefits : typing.Optional[typing.Sequence[PendingBenefit]]
            Pending benefits

        assets : typing.Optional[typing.Sequence[Asset]]
            Assets owned

        persons : typing.Optional[typing.Sequence[Person]]
            Persons on the application

        plannings : typing.Optional[typing.Sequence[Planning]]
            Plannings towards self-sufficiency

        planned_activities : typing.Optional[typing.Sequence[PlannedActivity]]
            Planned activities

        job_applications : typing.Optional[typing.Sequence[JobApplication]]
            Job applications

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.financial_assistance_errands.update_data(
            municipality_id="municipalityId",
            namespace="namespace",
            errand_id="errandId",
        )
        """
        _response = self._raw_client.update_data(
            municipality_id,
            namespace,
            errand_id,
            application_type=application_type,
            marital_status=marital_status,
            period_month=period_month,
            period_year=period_year,
            period_choice=period_choice,
            norm_type=norm_type,
            other_benefit_description=other_benefit_description,
            livelihood_description=livelihood_description,
            has_children_under21=has_children_under21,
            children_residence_changed=children_residence_changed,
            children_residence_change_description=children_residence_change_description,
            housing_form=housing_form,
            housing_person_count=housing_person_count,
            housing_rooms_plus_kitchen=housing_rooms_plus_kitchen,
            housing_description=housing_description,
            housing_changed=housing_changed,
            housing_change_description=housing_change_description,
            has_incomes=has_incomes,
            has_pending_benefits=has_pending_benefits,
            has_assets=has_assets,
            stays_in_municipality=stays_in_municipality,
            stay_description=stay_description,
            attestation=attestation,
            attested_at=attested_at,
            children=children,
            costs=costs,
            incomes=incomes,
            pending_benefits=pending_benefits,
            assets=assets,
            persons=persons,
            plannings=plannings,
            planned_activities=planned_activities,
            job_applications=job_applications,
            request_options=request_options,
        )
        return _response.data

    def read_errand1(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> FinancialAssistanceView:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FinancialAssistanceView
            Successful Operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.financial_assistance_errands.read_errand1(
            municipality_id="municipalityId",
            namespace="namespace",
            errand_id="errandId",
        )
        """
        _response = self._raw_client.read_errand1(
            municipality_id, namespace, errand_id, request_options=request_options
        )
        return _response.data

    def read_form_snapshot(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> FormSnapshot:
        """
        The immutable, self-describing snapshot of the citizen-facing application form exactly as the applicant saw and answered it — every section, question label, help/info/notice text, option label and answer — captured at submission for the legal record. A generic renderer can walk it without the frontend that produced it. 404 when no snapshot was captured for the errand.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FormSnapshot
            Successful Operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.financial_assistance_errands.read_form_snapshot(
            municipality_id="municipalityId",
            namespace="namespace",
            errand_id="errandId",
        )
        """
        _response = self._raw_client.read_form_snapshot(
            municipality_id, namespace, errand_id, request_options=request_options
        )
        return _response.data


class AsyncFinancialAssistanceErrandsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawFinancialAssistanceErrandsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawFinancialAssistanceErrandsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFinancialAssistanceErrandsClient
        """
        return self._raw_client

    async def create_errand1(
        self,
        municipality_id: str,
        namespace: str,
        type_slug: str,
        *,
        request: CreateFinancialAssistanceRequest,
        attachments: typing.Optional[typing.List[core.File]] = OMIT,
        case_data: typing.Optional[core.File] = OMIT,
        form_snapshot: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Multipart request. The 'request' part carries the application (JSON); the optional 'attachments' part carries the citizen's supporting files (any type); the optional 'caseData' part carries the application snapshot (case data), stored as a single CASE_DATA attachment renamed to {errandNumber}.pdf; the optional 'formSnapshot' part carries the self-describing JSON snapshot of the form exactly as the applicant saw it (every question, help/info/notice text, option label and answer), captured write-once for the legal record and readable back via GET .../form-snapshot. typeSlug is one of financial-assistance-new, financial-assistance-renewal, financial-assistance-supplementary. Each attachment is stored on the errand, and a single combined PDF merging them all is generated and stored alongside.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        type_slug : str

        request : CreateFinancialAssistanceRequest

        attachments : typing.Optional[typing.List[core.File]]
            See core.File for more documentation

        case_data : typing.Optional[core.File]
            See core.File for more documentation

        form_snapshot : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, CreateFinancialAssistanceRequest

        client = AsyncFernApi()


        async def main() -> None:
            await client.financial_assistance_errands.create_errand1(
                municipality_id="municipalityId",
                namespace="namespace",
                type_slug="typeSlug",
                request=CreateFinancialAssistanceRequest(),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_errand1(
            municipality_id,
            namespace,
            type_slug,
            request=request,
            attachments=attachments,
            case_data=case_data,
            form_snapshot=form_snapshot,
            request_options=request_options,
        )
        return _response.data

    async def update_data(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        application_type: typing.Optional[FinancialAssistanceDataApplicationType] = OMIT,
        marital_status: typing.Optional[FinancialAssistanceDataMaritalStatus] = OMIT,
        period_month: typing.Optional[int] = OMIT,
        period_year: typing.Optional[int] = OMIT,
        period_choice: typing.Optional[FinancialAssistanceDataPeriodChoice] = OMIT,
        norm_type: typing.Optional[typing.Sequence[FinancialAssistanceDataNormTypeItem]] = OMIT,
        other_benefit_description: typing.Optional[str] = OMIT,
        livelihood_description: typing.Optional[str] = OMIT,
        has_children_under21: typing.Optional[bool] = OMIT,
        children_residence_changed: typing.Optional[bool] = OMIT,
        children_residence_change_description: typing.Optional[str] = OMIT,
        housing_form: typing.Optional[FinancialAssistanceDataHousingForm] = OMIT,
        housing_person_count: typing.Optional[int] = OMIT,
        housing_rooms_plus_kitchen: typing.Optional[int] = OMIT,
        housing_description: typing.Optional[str] = OMIT,
        housing_changed: typing.Optional[bool] = OMIT,
        housing_change_description: typing.Optional[str] = OMIT,
        has_incomes: typing.Optional[bool] = OMIT,
        has_pending_benefits: typing.Optional[bool] = OMIT,
        has_assets: typing.Optional[bool] = OMIT,
        stays_in_municipality: typing.Optional[bool] = OMIT,
        stay_description: typing.Optional[str] = OMIT,
        attestation: typing.Optional[bool] = OMIT,
        attested_at: typing.Optional[dt.datetime] = OMIT,
        children: typing.Optional[typing.Sequence[Child]] = OMIT,
        costs: typing.Optional[typing.Sequence[Cost]] = OMIT,
        incomes: typing.Optional[typing.Sequence[Income]] = OMIT,
        pending_benefits: typing.Optional[typing.Sequence[PendingBenefit]] = OMIT,
        assets: typing.Optional[typing.Sequence[Asset]] = OMIT,
        persons: typing.Optional[typing.Sequence[Person]] = OMIT,
        plannings: typing.Optional[typing.Sequence[Planning]] = OMIT,
        planned_activities: typing.Optional[typing.Sequence[PlannedActivity]] = OMIT,
        job_applications: typing.Optional[typing.Sequence[JobApplication]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        PATCH semantics: non-null fields replace the stored values, null fields are left untouched. Server-owned fields (applicationType, lastDailyRunAt, timestamps) are never written from client data.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        application_type : typing.Optional[FinancialAssistanceDataApplicationType]
            The type of application

        marital_status : typing.Optional[FinancialAssistanceDataMaritalStatus]
            Marital status of the applicant

        period_month : typing.Optional[int]
            The month the application period concerns

        period_year : typing.Optional[int]
            The year the application period concerns

        period_choice : typing.Optional[FinancialAssistanceDataPeriodChoice]
            Choice of application period

        norm_type : typing.Optional[typing.Sequence[FinancialAssistanceDataNormTypeItem]]

        other_benefit_description : typing.Optional[str]
            Description of the other benefit

        livelihood_description : typing.Optional[str]
            Description of the applicant's livelihood

        has_children_under21 : typing.Optional[bool]
            Whether the household has children under 21

        children_residence_changed : typing.Optional[bool]
            Whether the children's residence situation has changed

        children_residence_change_description : typing.Optional[str]
            Description of the change in children's residence

        housing_form : typing.Optional[FinancialAssistanceDataHousingForm]
            The household's housing form

        housing_person_count : typing.Optional[int]
            Total number of persons (adults and children) living in the housing

        housing_rooms_plus_kitchen : typing.Optional[int]
            Number of rooms plus kitchen

        housing_description : typing.Optional[str]
            Free text description of the housing

        housing_changed : typing.Optional[bool]
            Whether the housing situation has changed

        housing_change_description : typing.Optional[str]
            Description of the housing change

        has_incomes : typing.Optional[bool]
            Whether the household has incomes

        has_pending_benefits : typing.Optional[bool]
            Whether the household has pending benefits

        has_assets : typing.Optional[bool]
            Whether the household has assets

        stays_in_municipality : typing.Optional[bool]
            Whether the applicant stays in the municipality

        stay_description : typing.Optional[str]
            Description of the applicant's stay

        attestation : typing.Optional[bool]
            Whether the applicant has attested the application

        attested_at : typing.Optional[dt.datetime]
            When the application was attested

        children : typing.Optional[typing.Sequence[Child]]
            Children included in the application

        costs : typing.Optional[typing.Sequence[Cost]]
            Costs applied for

        incomes : typing.Optional[typing.Sequence[Income]]
            Incomes reported

        pending_benefits : typing.Optional[typing.Sequence[PendingBenefit]]
            Pending benefits

        assets : typing.Optional[typing.Sequence[Asset]]
            Assets owned

        persons : typing.Optional[typing.Sequence[Person]]
            Persons on the application

        plannings : typing.Optional[typing.Sequence[Planning]]
            Plannings towards self-sufficiency

        planned_activities : typing.Optional[typing.Sequence[PlannedActivity]]
            Planned activities

        job_applications : typing.Optional[typing.Sequence[JobApplication]]
            Job applications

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
            await client.financial_assistance_errands.update_data(
                municipality_id="municipalityId",
                namespace="namespace",
                errand_id="errandId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_data(
            municipality_id,
            namespace,
            errand_id,
            application_type=application_type,
            marital_status=marital_status,
            period_month=period_month,
            period_year=period_year,
            period_choice=period_choice,
            norm_type=norm_type,
            other_benefit_description=other_benefit_description,
            livelihood_description=livelihood_description,
            has_children_under21=has_children_under21,
            children_residence_changed=children_residence_changed,
            children_residence_change_description=children_residence_change_description,
            housing_form=housing_form,
            housing_person_count=housing_person_count,
            housing_rooms_plus_kitchen=housing_rooms_plus_kitchen,
            housing_description=housing_description,
            housing_changed=housing_changed,
            housing_change_description=housing_change_description,
            has_incomes=has_incomes,
            has_pending_benefits=has_pending_benefits,
            has_assets=has_assets,
            stays_in_municipality=stays_in_municipality,
            stay_description=stay_description,
            attestation=attestation,
            attested_at=attested_at,
            children=children,
            costs=costs,
            incomes=incomes,
            pending_benefits=pending_benefits,
            assets=assets,
            persons=persons,
            plannings=plannings,
            planned_activities=planned_activities,
            job_applications=job_applications,
            request_options=request_options,
        )
        return _response.data

    async def read_errand1(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> FinancialAssistanceView:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FinancialAssistanceView
            Successful Operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.financial_assistance_errands.read_errand1(
                municipality_id="municipalityId",
                namespace="namespace",
                errand_id="errandId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.read_errand1(
            municipality_id, namespace, errand_id, request_options=request_options
        )
        return _response.data

    async def read_form_snapshot(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> FormSnapshot:
        """
        The immutable, self-describing snapshot of the citizen-facing application form exactly as the applicant saw and answered it — every section, question label, help/info/notice text, option label and answer — captured at submission for the legal record. A generic renderer can walk it without the frontend that produced it. 404 when no snapshot was captured for the errand.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FormSnapshot
            Successful Operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.financial_assistance_errands.read_form_snapshot(
                municipality_id="municipalityId",
                namespace="namespace",
                errand_id="errandId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.read_form_snapshot(
            municipality_id, namespace, errand_id, request_options=request_options
        )
        return _response.data



import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.norm_expense_input_bucket import NormExpenseInputBucket
from ..types.norm_expense_row import NormExpenseRow
from ..types.norm_income_row import NormIncomeRow
from ..types.norm_person_input_role import NormPersonInputRole
from ..types.norm_person_row import NormPersonRow
from .raw_client import AsyncRawFinancialAssistanceDraftRowsClient, RawFinancialAssistanceDraftRowsClient


OMIT = typing.cast(typing.Any, ...)


class FinancialAssistanceDraftRowsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawFinancialAssistanceDraftRowsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawFinancialAssistanceDraftRowsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawFinancialAssistanceDraftRowsClient
        """
        return self._raw_client

    def add_draft_person(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        party_id: typing.Optional[str] = OMIT,
        role: typing.Optional[NormPersonInputRole] = OMIT,
        name: typing.Optional[str] = OMIT,
        caseworker_days: typing.Optional[int] = OMIT,
        included: typing.Optional[bool] = OMIT,
        deviation_from_date: typing.Optional[dt.date] = OMIT,
        deviation_to_date: typing.Optional[dt.date] = OMIT,
        norm_interval: typing.Optional[str] = OMIT,
        job_stimulus_amount: typing.Optional[float] = OMIT,
        note: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NormPersonRow:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        party_id : typing.Optional[str]
            The party id of the household member

        role : typing.Optional[NormPersonInputRole]
            The role of the household member

        name : typing.Optional[str]
            The name of the household member

        caseworker_days : typing.Optional[int]
            The number of days the caseworker decided

        included : typing.Optional[bool]
            Whether the household member is included in the norm

        deviation_from_date : typing.Optional[dt.date]
            The start date of the member's deviation from the household

        deviation_to_date : typing.Optional[dt.date]
            The end date of the member's deviation from the household

        norm_interval : typing.Optional[str]
            The norm interval applied to the member

        job_stimulus_amount : typing.Optional[float]
            The job stimulus amount applied to the member

        note : typing.Optional[str]
            Free-text note

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NormPersonRow
            Successful Operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.financial_assistance_draft_rows.add_draft_person(
            municipality_id="municipalityId",
            namespace="namespace",
            errand_id="errandId",
        )
        """
        _response = self._raw_client.add_draft_person(
            municipality_id,
            namespace,
            errand_id,
            party_id=party_id,
            role=role,
            name=name,
            caseworker_days=caseworker_days,
            included=included,
            deviation_from_date=deviation_from_date,
            deviation_to_date=deviation_to_date,
            norm_interval=norm_interval,
            job_stimulus_amount=job_stimulus_amount,
            note=note,
            request_options=request_options,
        )
        return _response.data

    def restore_draft_person(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        row_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NormPersonRow:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        row_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NormPersonRow
            Successful Operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.financial_assistance_draft_rows.restore_draft_person(
            municipality_id="municipalityId",
            namespace="namespace",
            errand_id="errandId",
            row_id="rowId",
        )
        """
        _response = self._raw_client.restore_draft_person(
            municipality_id, namespace, errand_id, row_id, request_options=request_options
        )
        return _response.data

    def add_draft_income(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        type_id: typing.Optional[int] = OMIT,
        type_name: typing.Optional[str] = OMIT,
        applicant_caseworker_amount: typing.Optional[float] = OMIT,
        applicant_amount_date: typing.Optional[dt.datetime] = OMIT,
        coapplicant_caseworker_amount: typing.Optional[float] = OMIT,
        coapplicant_amount_date: typing.Optional[dt.datetime] = OMIT,
        note: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NormIncomeRow:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        type_id : typing.Optional[int]
            The FamilyCare income-type id

        type_name : typing.Optional[str]
            The FamilyCare income-type name

        applicant_caseworker_amount : typing.Optional[float]
            The amount the caseworker decided for the applicant

        applicant_amount_date : typing.Optional[dt.datetime]
            The date the applicant amount is attributed to

        coapplicant_caseworker_amount : typing.Optional[float]
            The amount the caseworker decided for the co-applicant

        coapplicant_amount_date : typing.Optional[dt.datetime]
            The date the co-applicant amount is attributed to

        note : typing.Optional[str]
            Free-text note

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NormIncomeRow
            Successful Operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.financial_assistance_draft_rows.add_draft_income(
            municipality_id="municipalityId",
            namespace="namespace",
            errand_id="errandId",
        )
        """
        _response = self._raw_client.add_draft_income(
            municipality_id,
            namespace,
            errand_id,
            type_id=type_id,
            type_name=type_name,
            applicant_caseworker_amount=applicant_caseworker_amount,
            applicant_amount_date=applicant_amount_date,
            coapplicant_caseworker_amount=coapplicant_caseworker_amount,
            coapplicant_amount_date=coapplicant_amount_date,
            note=note,
            request_options=request_options,
        )
        return _response.data

    def restore_draft_income(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        row_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NormIncomeRow:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        row_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NormIncomeRow
            Successful Operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.financial_assistance_draft_rows.restore_draft_income(
            municipality_id="municipalityId",
            namespace="namespace",
            errand_id="errandId",
            row_id="rowId",
        )
        """
        _response = self._raw_client.restore_draft_income(
            municipality_id, namespace, errand_id, row_id, request_options=request_options
        )
        return _response.data

    def add_draft_expense(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        cost_type: typing.Optional[str] = OMIT,
        bucket: typing.Optional[NormExpenseInputBucket] = OMIT,
        other_sub_type: typing.Optional[str] = OMIT,
        specification: typing.Optional[str] = OMIT,
        applied_amount: typing.Optional[float] = OMIT,
        caseworker_amount: typing.Optional[float] = OMIT,
        note: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NormExpenseRow:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        cost_type : typing.Optional[str]
            The cost type

        bucket : typing.Optional[NormExpenseInputBucket]
            Which Lifecare bucket the expense posts to

        other_sub_type : typing.Optional[str]
            The other sub-type (when the cost type is 'other')

        specification : typing.Optional[str]
            The cost specification

        applied_amount : typing.Optional[float]
            The amount applied for (ansökt). Honoured on both create and patch.

        caseworker_amount : typing.Optional[float]
            The amount the caseworker decided

        note : typing.Optional[str]
            Free-text note

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NormExpenseRow
            Successful Operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.financial_assistance_draft_rows.add_draft_expense(
            municipality_id="municipalityId",
            namespace="namespace",
            errand_id="errandId",
        )
        """
        _response = self._raw_client.add_draft_expense(
            municipality_id,
            namespace,
            errand_id,
            cost_type=cost_type,
            bucket=bucket,
            other_sub_type=other_sub_type,
            specification=specification,
            applied_amount=applied_amount,
            caseworker_amount=caseworker_amount,
            note=note,
            request_options=request_options,
        )
        return _response.data

    def restore_draft_expense(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        row_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NormExpenseRow:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        row_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NormExpenseRow
            Successful Operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.financial_assistance_draft_rows.restore_draft_expense(
            municipality_id="municipalityId",
            namespace="namespace",
            errand_id="errandId",
            row_id="rowId",
        )
        """
        _response = self._raw_client.restore_draft_expense(
            municipality_id, namespace, errand_id, row_id, request_options=request_options
        )
        return _response.data

    def delete_draft_person(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        row_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NormPersonRow:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        row_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NormPersonRow
            Successful Operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.financial_assistance_draft_rows.delete_draft_person(
            municipality_id="municipalityId",
            namespace="namespace",
            errand_id="errandId",
            row_id="rowId",
        )
        """
        _response = self._raw_client.delete_draft_person(
            municipality_id, namespace, errand_id, row_id, request_options=request_options
        )
        return _response.data

    def patch_draft_person(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        row_id: str,
        *,
        party_id: typing.Optional[str] = OMIT,
        role: typing.Optional[NormPersonInputRole] = OMIT,
        name: typing.Optional[str] = OMIT,
        caseworker_days: typing.Optional[int] = OMIT,
        included: typing.Optional[bool] = OMIT,
        deviation_from_date: typing.Optional[dt.date] = OMIT,
        deviation_to_date: typing.Optional[dt.date] = OMIT,
        norm_interval: typing.Optional[str] = OMIT,
        job_stimulus_amount: typing.Optional[float] = OMIT,
        note: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NormPersonRow:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        row_id : str

        party_id : typing.Optional[str]
            The party id of the household member

        role : typing.Optional[NormPersonInputRole]
            The role of the household member

        name : typing.Optional[str]
            The name of the household member

        caseworker_days : typing.Optional[int]
            The number of days the caseworker decided

        included : typing.Optional[bool]
            Whether the household member is included in the norm

        deviation_from_date : typing.Optional[dt.date]
            The start date of the member's deviation from the household

        deviation_to_date : typing.Optional[dt.date]
            The end date of the member's deviation from the household

        norm_interval : typing.Optional[str]
            The norm interval applied to the member

        job_stimulus_amount : typing.Optional[float]
            The job stimulus amount applied to the member

        note : typing.Optional[str]
            Free-text note

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NormPersonRow
            Successful Operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.financial_assistance_draft_rows.patch_draft_person(
            municipality_id="municipalityId",
            namespace="namespace",
            errand_id="errandId",
            row_id="rowId",
        )
        """
        _response = self._raw_client.patch_draft_person(
            municipality_id,
            namespace,
            errand_id,
            row_id,
            party_id=party_id,
            role=role,
            name=name,
            caseworker_days=caseworker_days,
            included=included,
            deviation_from_date=deviation_from_date,
            deviation_to_date=deviation_to_date,
            norm_interval=norm_interval,
            job_stimulus_amount=job_stimulus_amount,
            note=note,
            request_options=request_options,
        )
        return _response.data

    def delete_draft_income(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        row_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NormIncomeRow:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        row_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NormIncomeRow
            Successful Operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.financial_assistance_draft_rows.delete_draft_income(
            municipality_id="municipalityId",
            namespace="namespace",
            errand_id="errandId",
            row_id="rowId",
        )
        """
        _response = self._raw_client.delete_draft_income(
            municipality_id, namespace, errand_id, row_id, request_options=request_options
        )
        return _response.data

    def patch_draft_income(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        row_id: str,
        *,
        type_id: typing.Optional[int] = OMIT,
        type_name: typing.Optional[str] = OMIT,
        applicant_caseworker_amount: typing.Optional[float] = OMIT,
        applicant_amount_date: typing.Optional[dt.datetime] = OMIT,
        coapplicant_caseworker_amount: typing.Optional[float] = OMIT,
        coapplicant_amount_date: typing.Optional[dt.datetime] = OMIT,
        note: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NormIncomeRow:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        row_id : str

        type_id : typing.Optional[int]
            The FamilyCare income-type id

        type_name : typing.Optional[str]
            The FamilyCare income-type name

        applicant_caseworker_amount : typing.Optional[float]
            The amount the caseworker decided for the applicant

        applicant_amount_date : typing.Optional[dt.datetime]
            The date the applicant amount is attributed to

        coapplicant_caseworker_amount : typing.Optional[float]
            The amount the caseworker decided for the co-applicant

        coapplicant_amount_date : typing.Optional[dt.datetime]
            The date the co-applicant amount is attributed to

        note : typing.Optional[str]
            Free-text note

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NormIncomeRow
            Successful Operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.financial_assistance_draft_rows.patch_draft_income(
            municipality_id="municipalityId",
            namespace="namespace",
            errand_id="errandId",
            row_id="rowId",
        )
        """
        _response = self._raw_client.patch_draft_income(
            municipality_id,
            namespace,
            errand_id,
            row_id,
            type_id=type_id,
            type_name=type_name,
            applicant_caseworker_amount=applicant_caseworker_amount,
            applicant_amount_date=applicant_amount_date,
            coapplicant_caseworker_amount=coapplicant_caseworker_amount,
            coapplicant_amount_date=coapplicant_amount_date,
            note=note,
            request_options=request_options,
        )
        return _response.data

    def delete_draft_expense(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        row_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NormExpenseRow:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        row_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NormExpenseRow
            Successful Operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.financial_assistance_draft_rows.delete_draft_expense(
            municipality_id="municipalityId",
            namespace="namespace",
            errand_id="errandId",
            row_id="rowId",
        )
        """
        _response = self._raw_client.delete_draft_expense(
            municipality_id, namespace, errand_id, row_id, request_options=request_options
        )
        return _response.data

    def patch_draft_expense(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        row_id: str,
        *,
        cost_type: typing.Optional[str] = OMIT,
        bucket: typing.Optional[NormExpenseInputBucket] = OMIT,
        other_sub_type: typing.Optional[str] = OMIT,
        specification: typing.Optional[str] = OMIT,
        applied_amount: typing.Optional[float] = OMIT,
        caseworker_amount: typing.Optional[float] = OMIT,
        note: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NormExpenseRow:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        row_id : str

        cost_type : typing.Optional[str]
            The cost type

        bucket : typing.Optional[NormExpenseInputBucket]
            Which Lifecare bucket the expense posts to

        other_sub_type : typing.Optional[str]
            The other sub-type (when the cost type is 'other')

        specification : typing.Optional[str]
            The cost specification

        applied_amount : typing.Optional[float]
            The amount applied for (ansökt). Honoured on both create and patch.

        caseworker_amount : typing.Optional[float]
            The amount the caseworker decided

        note : typing.Optional[str]
            Free-text note

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NormExpenseRow
            Successful Operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.financial_assistance_draft_rows.patch_draft_expense(
            municipality_id="municipalityId",
            namespace="namespace",
            errand_id="errandId",
            row_id="rowId",
        )
        """
        _response = self._raw_client.patch_draft_expense(
            municipality_id,
            namespace,
            errand_id,
            row_id,
            cost_type=cost_type,
            bucket=bucket,
            other_sub_type=other_sub_type,
            specification=specification,
            applied_amount=applied_amount,
            caseworker_amount=caseworker_amount,
            note=note,
            request_options=request_options,
        )
        return _response.data


class AsyncFinancialAssistanceDraftRowsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawFinancialAssistanceDraftRowsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawFinancialAssistanceDraftRowsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFinancialAssistanceDraftRowsClient
        """
        return self._raw_client

    async def add_draft_person(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        party_id: typing.Optional[str] = OMIT,
        role: typing.Optional[NormPersonInputRole] = OMIT,
        name: typing.Optional[str] = OMIT,
        caseworker_days: typing.Optional[int] = OMIT,
        included: typing.Optional[bool] = OMIT,
        deviation_from_date: typing.Optional[dt.date] = OMIT,
        deviation_to_date: typing.Optional[dt.date] = OMIT,
        norm_interval: typing.Optional[str] = OMIT,
        job_stimulus_amount: typing.Optional[float] = OMIT,
        note: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NormPersonRow:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        party_id : typing.Optional[str]
            The party id of the household member

        role : typing.Optional[NormPersonInputRole]
            The role of the household member

        name : typing.Optional[str]
            The name of the household member

        caseworker_days : typing.Optional[int]
            The number of days the caseworker decided

        included : typing.Optional[bool]
            Whether the household member is included in the norm

        deviation_from_date : typing.Optional[dt.date]
            The start date of the member's deviation from the household

        deviation_to_date : typing.Optional[dt.date]
            The end date of the member's deviation from the household

        norm_interval : typing.Optional[str]
            The norm interval applied to the member

        job_stimulus_amount : typing.Optional[float]
            The job stimulus amount applied to the member

        note : typing.Optional[str]
            Free-text note

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NormPersonRow
            Successful Operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.financial_assistance_draft_rows.add_draft_person(
                municipality_id="municipalityId",
                namespace="namespace",
                errand_id="errandId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_draft_person(
            municipality_id,
            namespace,
            errand_id,
            party_id=party_id,
            role=role,
            name=name,
            caseworker_days=caseworker_days,
            included=included,
            deviation_from_date=deviation_from_date,
            deviation_to_date=deviation_to_date,
            norm_interval=norm_interval,
            job_stimulus_amount=job_stimulus_amount,
            note=note,
            request_options=request_options,
        )
        return _response.data

    async def restore_draft_person(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        row_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NormPersonRow:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        row_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NormPersonRow
            Successful Operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.financial_assistance_draft_rows.restore_draft_person(
                municipality_id="municipalityId",
                namespace="namespace",
                errand_id="errandId",
                row_id="rowId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.restore_draft_person(
            municipality_id, namespace, errand_id, row_id, request_options=request_options
        )
        return _response.data

    async def add_draft_income(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        type_id: typing.Optional[int] = OMIT,
        type_name: typing.Optional[str] = OMIT,
        applicant_caseworker_amount: typing.Optional[float] = OMIT,
        applicant_amount_date: typing.Optional[dt.datetime] = OMIT,
        coapplicant_caseworker_amount: typing.Optional[float] = OMIT,
        coapplicant_amount_date: typing.Optional[dt.datetime] = OMIT,
        note: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NormIncomeRow:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        type_id : typing.Optional[int]
            The FamilyCare income-type id

        type_name : typing.Optional[str]
            The FamilyCare income-type name

        applicant_caseworker_amount : typing.Optional[float]
            The amount the caseworker decided for the applicant

        applicant_amount_date : typing.Optional[dt.datetime]
            The date the applicant amount is attributed to

        coapplicant_caseworker_amount : typing.Optional[float]
            The amount the caseworker decided for the co-applicant

        coapplicant_amount_date : typing.Optional[dt.datetime]
            The date the co-applicant amount is attributed to

        note : typing.Optional[str]
            Free-text note

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NormIncomeRow
            Successful Operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.financial_assistance_draft_rows.add_draft_income(
                municipality_id="municipalityId",
                namespace="namespace",
                errand_id="errandId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_draft_income(
            municipality_id,
            namespace,
            errand_id,
            type_id=type_id,
            type_name=type_name,
            applicant_caseworker_amount=applicant_caseworker_amount,
            applicant_amount_date=applicant_amount_date,
            coapplicant_caseworker_amount=coapplicant_caseworker_amount,
            coapplicant_amount_date=coapplicant_amount_date,
            note=note,
            request_options=request_options,
        )
        return _response.data

    async def restore_draft_income(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        row_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NormIncomeRow:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        row_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NormIncomeRow
            Successful Operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.financial_assistance_draft_rows.restore_draft_income(
                municipality_id="municipalityId",
                namespace="namespace",
                errand_id="errandId",
                row_id="rowId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.restore_draft_income(
            municipality_id, namespace, errand_id, row_id, request_options=request_options
        )
        return _response.data

    async def add_draft_expense(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        cost_type: typing.Optional[str] = OMIT,
        bucket: typing.Optional[NormExpenseInputBucket] = OMIT,
        other_sub_type: typing.Optional[str] = OMIT,
        specification: typing.Optional[str] = OMIT,
        applied_amount: typing.Optional[float] = OMIT,
        caseworker_amount: typing.Optional[float] = OMIT,
        note: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NormExpenseRow:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        cost_type : typing.Optional[str]
            The cost type

        bucket : typing.Optional[NormExpenseInputBucket]
            Which Lifecare bucket the expense posts to

        other_sub_type : typing.Optional[str]
            The other sub-type (when the cost type is 'other')

        specification : typing.Optional[str]
            The cost specification

        applied_amount : typing.Optional[float]
            The amount applied for (ansökt). Honoured on both create and patch.

        caseworker_amount : typing.Optional[float]
            The amount the caseworker decided

        note : typing.Optional[str]
            Free-text note

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NormExpenseRow
            Successful Operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.financial_assistance_draft_rows.add_draft_expense(
                municipality_id="municipalityId",
                namespace="namespace",
                errand_id="errandId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_draft_expense(
            municipality_id,
            namespace,
            errand_id,
            cost_type=cost_type,
            bucket=bucket,
            other_sub_type=other_sub_type,
            specification=specification,
            applied_amount=applied_amount,
            caseworker_amount=caseworker_amount,
            note=note,
            request_options=request_options,
        )
        return _response.data

    async def restore_draft_expense(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        row_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NormExpenseRow:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        row_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NormExpenseRow
            Successful Operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.financial_assistance_draft_rows.restore_draft_expense(
                municipality_id="municipalityId",
                namespace="namespace",
                errand_id="errandId",
                row_id="rowId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.restore_draft_expense(
            municipality_id, namespace, errand_id, row_id, request_options=request_options
        )
        return _response.data

    async def delete_draft_person(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        row_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NormPersonRow:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        row_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NormPersonRow
            Successful Operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.financial_assistance_draft_rows.delete_draft_person(
                municipality_id="municipalityId",
                namespace="namespace",
                errand_id="errandId",
                row_id="rowId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_draft_person(
            municipality_id, namespace, errand_id, row_id, request_options=request_options
        )
        return _response.data

    async def patch_draft_person(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        row_id: str,
        *,
        party_id: typing.Optional[str] = OMIT,
        role: typing.Optional[NormPersonInputRole] = OMIT,
        name: typing.Optional[str] = OMIT,
        caseworker_days: typing.Optional[int] = OMIT,
        included: typing.Optional[bool] = OMIT,
        deviation_from_date: typing.Optional[dt.date] = OMIT,
        deviation_to_date: typing.Optional[dt.date] = OMIT,
        norm_interval: typing.Optional[str] = OMIT,
        job_stimulus_amount: typing.Optional[float] = OMIT,
        note: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NormPersonRow:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        row_id : str

        party_id : typing.Optional[str]
            The party id of the household member

        role : typing.Optional[NormPersonInputRole]
            The role of the household member

        name : typing.Optional[str]
            The name of the household member

        caseworker_days : typing.Optional[int]
            The number of days the caseworker decided

        included : typing.Optional[bool]
            Whether the household member is included in the norm

        deviation_from_date : typing.Optional[dt.date]
            The start date of the member's deviation from the household

        deviation_to_date : typing.Optional[dt.date]
            The end date of the member's deviation from the household

        norm_interval : typing.Optional[str]
            The norm interval applied to the member

        job_stimulus_amount : typing.Optional[float]
            The job stimulus amount applied to the member

        note : typing.Optional[str]
            Free-text note

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NormPersonRow
            Successful Operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.financial_assistance_draft_rows.patch_draft_person(
                municipality_id="municipalityId",
                namespace="namespace",
                errand_id="errandId",
                row_id="rowId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.patch_draft_person(
            municipality_id,
            namespace,
            errand_id,
            row_id,
            party_id=party_id,
            role=role,
            name=name,
            caseworker_days=caseworker_days,
            included=included,
            deviation_from_date=deviation_from_date,
            deviation_to_date=deviation_to_date,
            norm_interval=norm_interval,
            job_stimulus_amount=job_stimulus_amount,
            note=note,
            request_options=request_options,
        )
        return _response.data

    async def delete_draft_income(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        row_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NormIncomeRow:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        row_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NormIncomeRow
            Successful Operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.financial_assistance_draft_rows.delete_draft_income(
                municipality_id="municipalityId",
                namespace="namespace",
                errand_id="errandId",
                row_id="rowId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_draft_income(
            municipality_id, namespace, errand_id, row_id, request_options=request_options
        )
        return _response.data

    async def patch_draft_income(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        row_id: str,
        *,
        type_id: typing.Optional[int] = OMIT,
        type_name: typing.Optional[str] = OMIT,
        applicant_caseworker_amount: typing.Optional[float] = OMIT,
        applicant_amount_date: typing.Optional[dt.datetime] = OMIT,
        coapplicant_caseworker_amount: typing.Optional[float] = OMIT,
        coapplicant_amount_date: typing.Optional[dt.datetime] = OMIT,
        note: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NormIncomeRow:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        row_id : str

        type_id : typing.Optional[int]
            The FamilyCare income-type id

        type_name : typing.Optional[str]
            The FamilyCare income-type name

        applicant_caseworker_amount : typing.Optional[float]
            The amount the caseworker decided for the applicant

        applicant_amount_date : typing.Optional[dt.datetime]
            The date the applicant amount is attributed to

        coapplicant_caseworker_amount : typing.Optional[float]
            The amount the caseworker decided for the co-applicant

        coapplicant_amount_date : typing.Optional[dt.datetime]
            The date the co-applicant amount is attributed to

        note : typing.Optional[str]
            Free-text note

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NormIncomeRow
            Successful Operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.financial_assistance_draft_rows.patch_draft_income(
                municipality_id="municipalityId",
                namespace="namespace",
                errand_id="errandId",
                row_id="rowId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.patch_draft_income(
            municipality_id,
            namespace,
            errand_id,
            row_id,
            type_id=type_id,
            type_name=type_name,
            applicant_caseworker_amount=applicant_caseworker_amount,
            applicant_amount_date=applicant_amount_date,
            coapplicant_caseworker_amount=coapplicant_caseworker_amount,
            coapplicant_amount_date=coapplicant_amount_date,
            note=note,
            request_options=request_options,
        )
        return _response.data

    async def delete_draft_expense(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        row_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NormExpenseRow:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        row_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NormExpenseRow
            Successful Operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.financial_assistance_draft_rows.delete_draft_expense(
                municipality_id="municipalityId",
                namespace="namespace",
                errand_id="errandId",
                row_id="rowId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_draft_expense(
            municipality_id, namespace, errand_id, row_id, request_options=request_options
        )
        return _response.data

    async def patch_draft_expense(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        row_id: str,
        *,
        cost_type: typing.Optional[str] = OMIT,
        bucket: typing.Optional[NormExpenseInputBucket] = OMIT,
        other_sub_type: typing.Optional[str] = OMIT,
        specification: typing.Optional[str] = OMIT,
        applied_amount: typing.Optional[float] = OMIT,
        caseworker_amount: typing.Optional[float] = OMIT,
        note: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NormExpenseRow:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        row_id : str

        cost_type : typing.Optional[str]
            The cost type

        bucket : typing.Optional[NormExpenseInputBucket]
            Which Lifecare bucket the expense posts to

        other_sub_type : typing.Optional[str]
            The other sub-type (when the cost type is 'other')

        specification : typing.Optional[str]
            The cost specification

        applied_amount : typing.Optional[float]
            The amount applied for (ansökt). Honoured on both create and patch.

        caseworker_amount : typing.Optional[float]
            The amount the caseworker decided

        note : typing.Optional[str]
            Free-text note

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NormExpenseRow
            Successful Operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.financial_assistance_draft_rows.patch_draft_expense(
                municipality_id="municipalityId",
                namespace="namespace",
                errand_id="errandId",
                row_id="rowId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.patch_draft_expense(
            municipality_id,
            namespace,
            errand_id,
            row_id,
            cost_type=cost_type,
            bucket=bucket,
            other_sub_type=other_sub_type,
            specification=specification,
            applied_amount=applied_amount,
            caseworker_amount=caseworker_amount,
            note=note,
            request_options=request_options,
        )
        return _response.data

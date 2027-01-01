

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.section_approval import SectionApproval
from ..types.section_approvals import SectionApprovals
from .raw_client import AsyncRawFinancialAssistanceApprovalsClient, RawFinancialAssistanceApprovalsClient
from .types.set_section_approval_request_section import SetSectionApprovalRequestSection


OMIT = typing.cast(typing.Any, ...)


class FinancialAssistanceApprovalsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawFinancialAssistanceApprovalsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawFinancialAssistanceApprovalsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawFinancialAssistanceApprovalsClient
        """
        return self._raw_client

    def set_section_approval(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        section: SetSectionApprovalRequestSection,
        *,
        approved: bool,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SectionApproval:
        """
        A caseworker verifies one of the financial assistance view sections (CALCULATION / PAYMENT / DECISION) as approved, or withdraws an earlier approval. Approving stamps who/when; withdrawing clears them. Approving requires an identified caller (X-Sent-By) — an approval with no approver is rejected with 400.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        section : SetSectionApprovalRequestSection
            The section to approve

        approved : bool
            Whether the section is approved (true) or its approval withdrawn (false)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SectionApproval
            Successful Operation

        Examples
        --------
        from fern.financial_assistance_approvals import SetSectionApprovalRequestSection

        from fern import FernApi

        client = FernApi()
        client.financial_assistance_approvals.set_section_approval(
            municipality_id="municipalityId",
            namespace="namespace",
            errand_id="errandId",
            section=SetSectionApprovalRequestSection.CALCULATION,
            approved=True,
        )
        """
        _response = self._raw_client.set_section_approval(
            municipality_id, namespace, errand_id, section, approved=approved, request_options=request_options
        )
        return _response.data

    def get_section_approvals(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SectionApprovals:
        """
        The caseworker approval state of the three financial assistance view sections (CALCULATION = calculation, PAYMENT = payment, DECISION = decision). Always returns all three — a section never approved is present with approved=false. The same object is embedded in the errand view.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SectionApprovals
            Successful Operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.financial_assistance_approvals.get_section_approvals(
            municipality_id="municipalityId",
            namespace="namespace",
            errand_id="errandId",
        )
        """
        _response = self._raw_client.get_section_approvals(
            municipality_id, namespace, errand_id, request_options=request_options
        )
        return _response.data


class AsyncFinancialAssistanceApprovalsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawFinancialAssistanceApprovalsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawFinancialAssistanceApprovalsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFinancialAssistanceApprovalsClient
        """
        return self._raw_client

    async def set_section_approval(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        section: SetSectionApprovalRequestSection,
        *,
        approved: bool,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SectionApproval:
        """
        A caseworker verifies one of the financial assistance view sections (CALCULATION / PAYMENT / DECISION) as approved, or withdraws an earlier approval. Approving stamps who/when; withdrawing clears them. Approving requires an identified caller (X-Sent-By) — an approval with no approver is rejected with 400.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        section : SetSectionApprovalRequestSection
            The section to approve

        approved : bool
            Whether the section is approved (true) or its approval withdrawn (false)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SectionApproval
            Successful Operation

        Examples
        --------
        import asyncio

        from fern.financial_assistance_approvals import SetSectionApprovalRequestSection

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.financial_assistance_approvals.set_section_approval(
                municipality_id="municipalityId",
                namespace="namespace",
                errand_id="errandId",
                section=SetSectionApprovalRequestSection.CALCULATION,
                approved=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_section_approval(
            municipality_id, namespace, errand_id, section, approved=approved, request_options=request_options
        )
        return _response.data

    async def get_section_approvals(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SectionApprovals:
        """
        The caseworker approval state of the three financial assistance view sections (CALCULATION = calculation, PAYMENT = payment, DECISION = decision). Always returns all three — a section never approved is present with approved=false. The same object is embedded in the errand view.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SectionApprovals
            Successful Operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.financial_assistance_approvals.get_section_approvals(
                municipality_id="municipalityId",
                namespace="namespace",
                errand_id="errandId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_section_approvals(
            municipality_id, namespace, errand_id, request_options=request_options
        )
        return _response.data

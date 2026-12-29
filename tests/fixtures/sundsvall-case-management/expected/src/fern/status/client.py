

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.case_status_dto import CaseStatusDto
from .raw_client import AsyncRawStatusClient, RawStatusClient


class StatusClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawStatusClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawStatusClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawStatusClient
        """
        return self._raw_client

    def get_statuses_by_party_id(
        self, municipality_id: str, party_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[CaseStatusDto]:
        """
        Returns the case status for all cases where the specified party is involved.

        Parameters
        ----------
        municipality_id : str
            Municipality id

        party_id : str
            Party id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[CaseStatusDto]
            OK - Successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.status.get_statuses_by_party_id(
            municipality_id="municipalityId",
            party_id="partyId",
        )
        """
        _response = self._raw_client.get_statuses_by_party_id(
            municipality_id, party_id, request_options=request_options
        )
        return _response.data

    def get_status_by_org_nr(
        self, municipality_id: str, organization_number: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[CaseStatusDto]:
        """
        Returns the latest status for each of the cases where the specified organization has the role "applicant".

        Parameters
        ----------
        municipality_id : str
            Municipality id

        organization_number : str
            OrganizationNumber

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[CaseStatusDto]
            OK - Successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.status.get_status_by_org_nr(
            municipality_id="municipalityId",
            organization_number="20220622-2396",
        )
        """
        _response = self._raw_client.get_status_by_org_nr(
            municipality_id, organization_number, request_options=request_options
        )
        return _response.data

    def get_status_by_external_case_id(
        self, municipality_id: str, external_case_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CaseStatusDto:
        """
        Returns the latest status for the case in the underlying system connected to the specified externalCaseId.

        Parameters
        ----------
        municipality_id : str
            Municipality id

        external_case_id : str
            External case id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CaseStatusDto
            OK - Successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.status.get_status_by_external_case_id(
            municipality_id="municipalityId",
            external_case_id="externalCaseId",
        )
        """
        _response = self._raw_client.get_status_by_external_case_id(
            municipality_id, external_case_id, request_options=request_options
        )
        return _response.data


class AsyncStatusClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawStatusClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawStatusClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawStatusClient
        """
        return self._raw_client

    async def get_statuses_by_party_id(
        self, municipality_id: str, party_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[CaseStatusDto]:
        """
        Returns the case status for all cases where the specified party is involved.

        Parameters
        ----------
        municipality_id : str
            Municipality id

        party_id : str
            Party id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[CaseStatusDto]
            OK - Successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.status.get_statuses_by_party_id(
                municipality_id="municipalityId",
                party_id="partyId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_statuses_by_party_id(
            municipality_id, party_id, request_options=request_options
        )
        return _response.data

    async def get_status_by_org_nr(
        self, municipality_id: str, organization_number: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[CaseStatusDto]:
        """
        Returns the latest status for each of the cases where the specified organization has the role "applicant".

        Parameters
        ----------
        municipality_id : str
            Municipality id

        organization_number : str
            OrganizationNumber

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[CaseStatusDto]
            OK - Successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.status.get_status_by_org_nr(
                municipality_id="municipalityId",
                organization_number="20220622-2396",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_status_by_org_nr(
            municipality_id, organization_number, request_options=request_options
        )
        return _response.data

    async def get_status_by_external_case_id(
        self, municipality_id: str, external_case_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CaseStatusDto:
        """
        Returns the latest status for the case in the underlying system connected to the specified externalCaseId.

        Parameters
        ----------
        municipality_id : str
            Municipality id

        external_case_id : str
            External case id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CaseStatusDto
            OK - Successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.status.get_status_by_external_case_id(
                municipality_id="municipalityId",
                external_case_id="externalCaseId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_status_by_external_case_id(
            municipality_id, external_case_id, request_options=request_options
        )
        return _response.data

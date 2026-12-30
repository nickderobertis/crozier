

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.case_dto import CaseDto
from ..types.case_resource_response_dto import CaseResourceResponseDto
from .raw_client import AsyncRawCasesClient, RawCasesClient


OMIT = typing.cast(typing.Any, ...)


class CasesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCasesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCasesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCasesClient
        """
        return self._raw_client

    def put_case(
        self,
        municipality_id: str,
        external_case_id: str,
        *,
        request: CaseDto,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Update a case.

        Parameters
        ----------
        municipality_id : str
            Municipality id

        external_case_id : str
            External case id

        request : CaseDto

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import ByggRCaseDto, FernApi, OrganizationDto, StakeholderDtoType

        client = FernApi()
        client.cases.put_case(
            municipality_id="municipalityId",
            external_case_id="externalCaseId",
            request=ByggRCaseDto(
                external_case_id="caa230c6-abb4-4592-ad9a-34e263c2787b",
                case_type="NYBYGGNAD_ANSOKAN_OM_BYGGLOV",
                stakeholders=[
                    OrganizationDto(
                        type=StakeholderDtoType.PERSON,
                        organization_name="Sundsvalls testfabrik",
                        organization_number="20220622-2396",
                    )
                ],
            ),
        )
        """
        _response = self._raw_client.put_case(
            municipality_id, external_case_id, request=request, request_options=request_options
        )
        return _response.data

    def post_cases(
        self, municipality_id: str, *, request: CaseDto, request_options: typing.Optional[RequestOptions] = None
    ) -> CaseResourceResponseDto:
        """
        Creates a case in ByggR, Ecos, CaseData, EDPFuture based on caseType. Also persists a connection between externalCaseId and the created case.

        Parameters
        ----------
        municipality_id : str
            Municipality id

        request : CaseDto

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CaseResourceResponseDto
            OK

        Examples
        --------
        from fern import ByggRCaseDto, FernApi, OrganizationDto, StakeholderDtoType

        client = FernApi()
        client.cases.post_cases(
            municipality_id="municipalityId",
            request=ByggRCaseDto(
                external_case_id="caa230c6-abb4-4592-ad9a-34e263c2787b",
                case_type="NYBYGGNAD_ANSOKAN_OM_BYGGLOV",
                stakeholders=[
                    OrganizationDto(
                        type=StakeholderDtoType.PERSON,
                        organization_name="Sundsvalls testfabrik",
                        organization_number="20220622-2396",
                    )
                ],
            ),
        )
        """
        _response = self._raw_client.post_cases(municipality_id, request=request, request_options=request_options)
        return _response.data


class AsyncCasesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCasesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCasesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCasesClient
        """
        return self._raw_client

    async def put_case(
        self,
        municipality_id: str,
        external_case_id: str,
        *,
        request: CaseDto,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Update a case.

        Parameters
        ----------
        municipality_id : str
            Municipality id

        external_case_id : str
            External case id

        request : CaseDto

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, ByggRCaseDto, OrganizationDto, StakeholderDtoType

        client = AsyncFernApi()


        async def main() -> None:
            await client.cases.put_case(
                municipality_id="municipalityId",
                external_case_id="externalCaseId",
                request=ByggRCaseDto(
                    external_case_id="caa230c6-abb4-4592-ad9a-34e263c2787b",
                    case_type="NYBYGGNAD_ANSOKAN_OM_BYGGLOV",
                    stakeholders=[
                        OrganizationDto(
                            type=StakeholderDtoType.PERSON,
                            organization_name="Sundsvalls testfabrik",
                            organization_number="20220622-2396",
                        )
                    ],
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_case(
            municipality_id, external_case_id, request=request, request_options=request_options
        )
        return _response.data

    async def post_cases(
        self, municipality_id: str, *, request: CaseDto, request_options: typing.Optional[RequestOptions] = None
    ) -> CaseResourceResponseDto:
        """
        Creates a case in ByggR, Ecos, CaseData, EDPFuture based on caseType. Also persists a connection between externalCaseId and the created case.

        Parameters
        ----------
        municipality_id : str
            Municipality id

        request : CaseDto

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CaseResourceResponseDto
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, ByggRCaseDto, OrganizationDto, StakeholderDtoType

        client = AsyncFernApi()


        async def main() -> None:
            await client.cases.post_cases(
                municipality_id="municipalityId",
                request=ByggRCaseDto(
                    external_case_id="caa230c6-abb4-4592-ad9a-34e263c2787b",
                    case_type="NYBYGGNAD_ANSOKAN_OM_BYGGLOV",
                    stakeholders=[
                        OrganizationDto(
                            type=StakeholderDtoType.PERSON,
                            organization_name="Sundsvalls testfabrik",
                            organization_number="20220622-2396",
                        )
                    ],
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_cases(municipality_id, request=request, request_options=request_options)
        return _response.data

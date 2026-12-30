

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.ats_job_posting import AtsJobPosting
from .raw_client import AsyncRawAtsJobPostingsClient, RawAtsJobPostingsClient
from .types.get_v1ats_job_postings_request_status import GetV1AtsJobPostingsRequestStatus
from .types.post_v1ats_job_postings_request_contract_type import PostV1AtsJobPostingsRequestContractType
from .types.post_v1ats_job_postings_request_cover_letter_requirement import (
    PostV1AtsJobPostingsRequestCoverLetterRequirement,
)
from .types.post_v1ats_job_postings_request_cv_requirement import PostV1AtsJobPostingsRequestCvRequirement
from .types.post_v1ats_job_postings_request_phone_requirement import PostV1AtsJobPostingsRequestPhoneRequirement
from .types.post_v1ats_job_postings_request_photo_requirement import PostV1AtsJobPostingsRequestPhotoRequirement
from .types.post_v1ats_job_postings_request_salary_format import PostV1AtsJobPostingsRequestSalaryFormat
from .types.post_v1ats_job_postings_request_schedule_type import PostV1AtsJobPostingsRequestScheduleType
from .types.post_v1ats_job_postings_request_status import PostV1AtsJobPostingsRequestStatus
from .types.put_v1ats_job_postings_id_request_contract_type import PutV1AtsJobPostingsIdRequestContractType
from .types.put_v1ats_job_postings_id_request_cover_letter_requirement import (
    PutV1AtsJobPostingsIdRequestCoverLetterRequirement,
)
from .types.put_v1ats_job_postings_id_request_cv_requirement import PutV1AtsJobPostingsIdRequestCvRequirement
from .types.put_v1ats_job_postings_id_request_phone_requirement import PutV1AtsJobPostingsIdRequestPhoneRequirement
from .types.put_v1ats_job_postings_id_request_photo_requirement import PutV1AtsJobPostingsIdRequestPhotoRequirement
from .types.put_v1ats_job_postings_id_request_salary_format import PutV1AtsJobPostingsIdRequestSalaryFormat
from .types.put_v1ats_job_postings_id_request_schedule_type import PutV1AtsJobPostingsIdRequestScheduleType
from .types.put_v1ats_job_postings_id_request_status import PutV1AtsJobPostingsIdRequestStatus


OMIT = typing.cast(typing.Any, ...)


class AtsJobPostingsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAtsJobPostingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAtsJobPostingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAtsJobPostingsClient
        """
        return self._raw_client

    def get_all_job_postings(
        self,
        *,
        status: typing.Optional[GetV1AtsJobPostingsRequestStatus] = None,
        team_id: typing.Optional[int] = None,
        location_id: typing.Optional[str] = None,
        legal_entity_id: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[AtsJobPosting]:
        """
        This endpoint allows fetching all available Ats Job Postings, scoped to the user credentials and company of that user.

        Parameters
        ----------
        status : typing.Optional[GetV1AtsJobPostingsRequestStatus]
            Job posting status

        team_id : typing.Optional[int]
            An id of any teams that the ats company has in Factorial

        location_id : typing.Optional[str]
            An id of any location associated with the ats company in Factorial

        legal_entity_id : typing.Optional[int]
            An id of any legal entity associated with the company in Factorial

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[AtsJobPosting]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.ats_job_postings.get_all_job_postings()
        """
        _response = self._raw_client.get_all_job_postings(
            status=status,
            team_id=team_id,
            location_id=location_id,
            legal_entity_id=legal_entity_id,
            request_options=request_options,
        )
        return _response.data

    def create_a_job_posting(
        self,
        *,
        title: str,
        status: PostV1AtsJobPostingsRequestStatus,
        description: typing.Optional[str] = OMIT,
        contract_type: typing.Optional[PostV1AtsJobPostingsRequestContractType] = OMIT,
        remote: typing.Optional[bool] = OMIT,
        schedule_type: typing.Optional[PostV1AtsJobPostingsRequestScheduleType] = OMIT,
        team_id: typing.Optional[int] = OMIT,
        location_id: typing.Optional[int] = OMIT,
        salary_format: typing.Optional[PostV1AtsJobPostingsRequestSalaryFormat] = OMIT,
        salary_from_amount_in_cents: typing.Optional[int] = OMIT,
        salary_to_amount_in_cents: typing.Optional[int] = OMIT,
        cv_requirement: typing.Optional[PostV1AtsJobPostingsRequestCvRequirement] = OMIT,
        cover_letter_requirement: typing.Optional[PostV1AtsJobPostingsRequestCoverLetterRequirement] = OMIT,
        phone_requirement: typing.Optional[PostV1AtsJobPostingsRequestPhoneRequirement] = OMIT,
        photo_requirement: typing.Optional[PostV1AtsJobPostingsRequestPhotoRequirement] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AtsJobPosting:
        """
        This endpoint allows you create and store Ats Job Postings in Factorial.

        Parameters
        ----------
        title : str

        status : PostV1AtsJobPostingsRequestStatus

        description : typing.Optional[str]

        contract_type : typing.Optional[PostV1AtsJobPostingsRequestContractType]

        remote : typing.Optional[bool]

        schedule_type : typing.Optional[PostV1AtsJobPostingsRequestScheduleType]

        team_id : typing.Optional[int]

        location_id : typing.Optional[int]

        salary_format : typing.Optional[PostV1AtsJobPostingsRequestSalaryFormat]

        salary_from_amount_in_cents : typing.Optional[int]

        salary_to_amount_in_cents : typing.Optional[int]

        cv_requirement : typing.Optional[PostV1AtsJobPostingsRequestCvRequirement]

        cover_letter_requirement : typing.Optional[PostV1AtsJobPostingsRequestCoverLetterRequirement]

        phone_requirement : typing.Optional[PostV1AtsJobPostingsRequestPhoneRequirement]

        photo_requirement : typing.Optional[PostV1AtsJobPostingsRequestPhotoRequirement]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AtsJobPosting
            Created

        Examples
        --------
        from fern.ats_job_postings import PostV1AtsJobPostingsRequestStatus

        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.ats_job_postings.create_a_job_posting(
            title="Jr Software Developer",
            status=PostV1AtsJobPostingsRequestStatus.DRAFT,
        )
        """
        _response = self._raw_client.create_a_job_posting(
            title=title,
            status=status,
            description=description,
            contract_type=contract_type,
            remote=remote,
            schedule_type=schedule_type,
            team_id=team_id,
            location_id=location_id,
            salary_format=salary_format,
            salary_from_amount_in_cents=salary_from_amount_in_cents,
            salary_to_amount_in_cents=salary_to_amount_in_cents,
            cv_requirement=cv_requirement,
            cover_letter_requirement=cover_letter_requirement,
            phone_requirement=phone_requirement,
            photo_requirement=photo_requirement,
            request_options=request_options,
        )
        return _response.data

    def update_a_job_posting(
        self,
        id: str,
        *,
        title: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        contract_type: typing.Optional[PutV1AtsJobPostingsIdRequestContractType] = OMIT,
        remote: typing.Optional[bool] = OMIT,
        status: typing.Optional[PutV1AtsJobPostingsIdRequestStatus] = OMIT,
        schedule_type: typing.Optional[PutV1AtsJobPostingsIdRequestScheduleType] = OMIT,
        team_id: typing.Optional[int] = OMIT,
        location_id: typing.Optional[int] = OMIT,
        salary_format: typing.Optional[PutV1AtsJobPostingsIdRequestSalaryFormat] = OMIT,
        salary_from_amount_in_cents: typing.Optional[int] = OMIT,
        salary_to_amount_in_cents: typing.Optional[int] = OMIT,
        cv_requirement: typing.Optional[PutV1AtsJobPostingsIdRequestCvRequirement] = OMIT,
        cover_letter_requirement: typing.Optional[PutV1AtsJobPostingsIdRequestCoverLetterRequirement] = OMIT,
        phone_requirement: typing.Optional[PutV1AtsJobPostingsIdRequestPhoneRequirement] = OMIT,
        photo_requirement: typing.Optional[PutV1AtsJobPostingsIdRequestPhotoRequirement] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AtsJobPosting:
        """
        Update a Job Posting

        Parameters
        ----------
        id : str
            (Required)

        title : typing.Optional[str]

        description : typing.Optional[str]

        contract_type : typing.Optional[PutV1AtsJobPostingsIdRequestContractType]

        remote : typing.Optional[bool]

        status : typing.Optional[PutV1AtsJobPostingsIdRequestStatus]

        schedule_type : typing.Optional[PutV1AtsJobPostingsIdRequestScheduleType]

        team_id : typing.Optional[int]

        location_id : typing.Optional[int]

        salary_format : typing.Optional[PutV1AtsJobPostingsIdRequestSalaryFormat]

        salary_from_amount_in_cents : typing.Optional[int]

        salary_to_amount_in_cents : typing.Optional[int]

        cv_requirement : typing.Optional[PutV1AtsJobPostingsIdRequestCvRequirement]

        cover_letter_requirement : typing.Optional[PutV1AtsJobPostingsIdRequestCoverLetterRequirement]

        phone_requirement : typing.Optional[PutV1AtsJobPostingsIdRequestPhoneRequirement]

        photo_requirement : typing.Optional[PutV1AtsJobPostingsIdRequestPhotoRequirement]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AtsJobPosting
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.ats_job_postings.update_a_job_posting(
            id="id",
        )
        """
        _response = self._raw_client.update_a_job_posting(
            id,
            title=title,
            description=description,
            contract_type=contract_type,
            remote=remote,
            status=status,
            schedule_type=schedule_type,
            team_id=team_id,
            location_id=location_id,
            salary_format=salary_format,
            salary_from_amount_in_cents=salary_from_amount_in_cents,
            salary_to_amount_in_cents=salary_to_amount_in_cents,
            cv_requirement=cv_requirement,
            cover_letter_requirement=cover_letter_requirement,
            phone_requirement=phone_requirement,
            photo_requirement=photo_requirement,
            request_options=request_options,
        )
        return _response.data

    def delete_a_job_posting(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AtsJobPosting:
        """
        Deletes an existing job posting

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AtsJobPosting
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.ats_job_postings.delete_a_job_posting(
            id="id",
        )
        """
        _response = self._raw_client.delete_a_job_posting(id, request_options=request_options)
        return _response.data

    def duplicate_a_job_posting(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AtsJobPosting:
        """
        Make a duplicate of a job posting. The only parameter required for this operation is the id of the posting you wish to duplicate.
        One thing to note about this operation is that the id of the resulting posting will be different from the original, the title will have Copy appended to it, so if your origin title was Don't buy a the title of the duplicate will be Don't buy a Copy in addition to this, the status of the duplicate will default to draft. All this being said, kindly inspect the duplicate and ensure you get it into your desired state.

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AtsJobPosting
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.ats_job_postings.duplicate_a_job_posting(
            id="id",
        )
        """
        _response = self._raw_client.duplicate_a_job_posting(id, request_options=request_options)
        return _response.data


class AsyncAtsJobPostingsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAtsJobPostingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAtsJobPostingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAtsJobPostingsClient
        """
        return self._raw_client

    async def get_all_job_postings(
        self,
        *,
        status: typing.Optional[GetV1AtsJobPostingsRequestStatus] = None,
        team_id: typing.Optional[int] = None,
        location_id: typing.Optional[str] = None,
        legal_entity_id: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[AtsJobPosting]:
        """
        This endpoint allows fetching all available Ats Job Postings, scoped to the user credentials and company of that user.

        Parameters
        ----------
        status : typing.Optional[GetV1AtsJobPostingsRequestStatus]
            Job posting status

        team_id : typing.Optional[int]
            An id of any teams that the ats company has in Factorial

        location_id : typing.Optional[str]
            An id of any location associated with the ats company in Factorial

        legal_entity_id : typing.Optional[int]
            An id of any legal entity associated with the company in Factorial

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[AtsJobPosting]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.ats_job_postings.get_all_job_postings()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_job_postings(
            status=status,
            team_id=team_id,
            location_id=location_id,
            legal_entity_id=legal_entity_id,
            request_options=request_options,
        )
        return _response.data

    async def create_a_job_posting(
        self,
        *,
        title: str,
        status: PostV1AtsJobPostingsRequestStatus,
        description: typing.Optional[str] = OMIT,
        contract_type: typing.Optional[PostV1AtsJobPostingsRequestContractType] = OMIT,
        remote: typing.Optional[bool] = OMIT,
        schedule_type: typing.Optional[PostV1AtsJobPostingsRequestScheduleType] = OMIT,
        team_id: typing.Optional[int] = OMIT,
        location_id: typing.Optional[int] = OMIT,
        salary_format: typing.Optional[PostV1AtsJobPostingsRequestSalaryFormat] = OMIT,
        salary_from_amount_in_cents: typing.Optional[int] = OMIT,
        salary_to_amount_in_cents: typing.Optional[int] = OMIT,
        cv_requirement: typing.Optional[PostV1AtsJobPostingsRequestCvRequirement] = OMIT,
        cover_letter_requirement: typing.Optional[PostV1AtsJobPostingsRequestCoverLetterRequirement] = OMIT,
        phone_requirement: typing.Optional[PostV1AtsJobPostingsRequestPhoneRequirement] = OMIT,
        photo_requirement: typing.Optional[PostV1AtsJobPostingsRequestPhotoRequirement] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AtsJobPosting:
        """
        This endpoint allows you create and store Ats Job Postings in Factorial.

        Parameters
        ----------
        title : str

        status : PostV1AtsJobPostingsRequestStatus

        description : typing.Optional[str]

        contract_type : typing.Optional[PostV1AtsJobPostingsRequestContractType]

        remote : typing.Optional[bool]

        schedule_type : typing.Optional[PostV1AtsJobPostingsRequestScheduleType]

        team_id : typing.Optional[int]

        location_id : typing.Optional[int]

        salary_format : typing.Optional[PostV1AtsJobPostingsRequestSalaryFormat]

        salary_from_amount_in_cents : typing.Optional[int]

        salary_to_amount_in_cents : typing.Optional[int]

        cv_requirement : typing.Optional[PostV1AtsJobPostingsRequestCvRequirement]

        cover_letter_requirement : typing.Optional[PostV1AtsJobPostingsRequestCoverLetterRequirement]

        phone_requirement : typing.Optional[PostV1AtsJobPostingsRequestPhoneRequirement]

        photo_requirement : typing.Optional[PostV1AtsJobPostingsRequestPhotoRequirement]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AtsJobPosting
            Created

        Examples
        --------
        import asyncio

        from fern.ats_job_postings import PostV1AtsJobPostingsRequestStatus

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.ats_job_postings.create_a_job_posting(
                title="Jr Software Developer",
                status=PostV1AtsJobPostingsRequestStatus.DRAFT,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_a_job_posting(
            title=title,
            status=status,
            description=description,
            contract_type=contract_type,
            remote=remote,
            schedule_type=schedule_type,
            team_id=team_id,
            location_id=location_id,
            salary_format=salary_format,
            salary_from_amount_in_cents=salary_from_amount_in_cents,
            salary_to_amount_in_cents=salary_to_amount_in_cents,
            cv_requirement=cv_requirement,
            cover_letter_requirement=cover_letter_requirement,
            phone_requirement=phone_requirement,
            photo_requirement=photo_requirement,
            request_options=request_options,
        )
        return _response.data

    async def update_a_job_posting(
        self,
        id: str,
        *,
        title: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        contract_type: typing.Optional[PutV1AtsJobPostingsIdRequestContractType] = OMIT,
        remote: typing.Optional[bool] = OMIT,
        status: typing.Optional[PutV1AtsJobPostingsIdRequestStatus] = OMIT,
        schedule_type: typing.Optional[PutV1AtsJobPostingsIdRequestScheduleType] = OMIT,
        team_id: typing.Optional[int] = OMIT,
        location_id: typing.Optional[int] = OMIT,
        salary_format: typing.Optional[PutV1AtsJobPostingsIdRequestSalaryFormat] = OMIT,
        salary_from_amount_in_cents: typing.Optional[int] = OMIT,
        salary_to_amount_in_cents: typing.Optional[int] = OMIT,
        cv_requirement: typing.Optional[PutV1AtsJobPostingsIdRequestCvRequirement] = OMIT,
        cover_letter_requirement: typing.Optional[PutV1AtsJobPostingsIdRequestCoverLetterRequirement] = OMIT,
        phone_requirement: typing.Optional[PutV1AtsJobPostingsIdRequestPhoneRequirement] = OMIT,
        photo_requirement: typing.Optional[PutV1AtsJobPostingsIdRequestPhotoRequirement] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AtsJobPosting:
        """
        Update a Job Posting

        Parameters
        ----------
        id : str
            (Required)

        title : typing.Optional[str]

        description : typing.Optional[str]

        contract_type : typing.Optional[PutV1AtsJobPostingsIdRequestContractType]

        remote : typing.Optional[bool]

        status : typing.Optional[PutV1AtsJobPostingsIdRequestStatus]

        schedule_type : typing.Optional[PutV1AtsJobPostingsIdRequestScheduleType]

        team_id : typing.Optional[int]

        location_id : typing.Optional[int]

        salary_format : typing.Optional[PutV1AtsJobPostingsIdRequestSalaryFormat]

        salary_from_amount_in_cents : typing.Optional[int]

        salary_to_amount_in_cents : typing.Optional[int]

        cv_requirement : typing.Optional[PutV1AtsJobPostingsIdRequestCvRequirement]

        cover_letter_requirement : typing.Optional[PutV1AtsJobPostingsIdRequestCoverLetterRequirement]

        phone_requirement : typing.Optional[PutV1AtsJobPostingsIdRequestPhoneRequirement]

        photo_requirement : typing.Optional[PutV1AtsJobPostingsIdRequestPhotoRequirement]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AtsJobPosting
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.ats_job_postings.update_a_job_posting(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_a_job_posting(
            id,
            title=title,
            description=description,
            contract_type=contract_type,
            remote=remote,
            status=status,
            schedule_type=schedule_type,
            team_id=team_id,
            location_id=location_id,
            salary_format=salary_format,
            salary_from_amount_in_cents=salary_from_amount_in_cents,
            salary_to_amount_in_cents=salary_to_amount_in_cents,
            cv_requirement=cv_requirement,
            cover_letter_requirement=cover_letter_requirement,
            phone_requirement=phone_requirement,
            photo_requirement=photo_requirement,
            request_options=request_options,
        )
        return _response.data

    async def delete_a_job_posting(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AtsJobPosting:
        """
        Deletes an existing job posting

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AtsJobPosting
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.ats_job_postings.delete_a_job_posting(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_a_job_posting(id, request_options=request_options)
        return _response.data

    async def duplicate_a_job_posting(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AtsJobPosting:
        """
        Make a duplicate of a job posting. The only parameter required for this operation is the id of the posting you wish to duplicate.
        One thing to note about this operation is that the id of the resulting posting will be different from the original, the title will have Copy appended to it, so if your origin title was Don't buy a the title of the duplicate will be Don't buy a Copy in addition to this, the status of the duplicate will default to draft. All this being said, kindly inspect the duplicate and ensure you get it into your desired state.

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AtsJobPosting
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.ats_job_postings.duplicate_a_job_posting(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.duplicate_a_job_posting(id, request_options=request_options)
        return _response.data



import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.ats_application import AtsApplication
from .raw_client import AsyncRawAtsApplicationsClient, RawAtsApplicationsClient
from .types.post_v1ats_applications_request_answers_item import PostV1AtsApplicationsRequestAnswersItem
from .types.post_v1ats_applications_request_source import PostV1AtsApplicationsRequestSource
from .types.put_v1ats_applications_id_request_disqualified_reason import PutV1AtsApplicationsIdRequestDisqualifiedReason


OMIT = typing.cast(typing.Any, ...)


class AtsApplicationsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAtsApplicationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAtsApplicationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAtsApplicationsClient
        """
        return self._raw_client

    def creates_an_application(
        self,
        *,
        ats_job_posting_id: int,
        source: PostV1AtsApplicationsRequestSource,
        medium: typing.Optional[str] = OMIT,
        ats_candidate_id: typing.Optional[int] = OMIT,
        cover_letter: typing.Optional[str] = OMIT,
        first_name: typing.Optional[str] = OMIT,
        last_name: typing.Optional[str] = OMIT,
        phone: typing.Optional[str] = OMIT,
        email: typing.Optional[str] = OMIT,
        cv: typing.Optional[core.File] = OMIT,
        photo: typing.Optional[core.File] = OMIT,
        answers: typing.Optional[typing.List[PostV1AtsApplicationsRequestAnswersItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AtsApplication:
        """
        This endpoint allows a consumer to create and store Ats Applications in Factorial

        Parameters
        ----------
        ats_job_posting_id : int

        source : PostV1AtsApplicationsRequestSource

        medium : typing.Optional[str]

        ats_candidate_id : typing.Optional[int]

        cover_letter : typing.Optional[str]

        first_name : typing.Optional[str]

        last_name : typing.Optional[str]

        phone : typing.Optional[str]

        email : typing.Optional[str]

        cv : typing.Optional[core.File]
            See core.File for more documentation

        photo : typing.Optional[core.File]
            See core.File for more documentation

        answers : typing.Optional[typing.List[PostV1AtsApplicationsRequestAnswersItem]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AtsApplication
            Created

        Examples
        --------
        from fern.ats_applications import PostV1AtsApplicationsRequestSource

        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.ats_applications.creates_an_application(
            ats_job_posting_id=1,
            source=PostV1AtsApplicationsRequestSource.INDEED,
        )
        """
        _response = self._raw_client.creates_an_application(
            ats_job_posting_id=ats_job_posting_id,
            source=source,
            medium=medium,
            ats_candidate_id=ats_candidate_id,
            cover_letter=cover_letter,
            first_name=first_name,
            last_name=last_name,
            phone=phone,
            email=email,
            cv=cv,
            photo=photo,
            answers=answers,
            request_options=request_options,
        )
        return _response.data

    def update_application(
        self,
        id: str,
        *,
        ats_application_phase_id: typing.Optional[int] = OMIT,
        qualified: typing.Optional[bool] = OMIT,
        first_name: typing.Optional[str] = OMIT,
        last_name: typing.Optional[str] = OMIT,
        phone: typing.Optional[str] = OMIT,
        email: typing.Optional[str] = OMIT,
        personal_url: typing.Optional[str] = OMIT,
        disqualified_reason: typing.Optional[PutV1AtsApplicationsIdRequestDisqualifiedReason] = OMIT,
        cv: typing.Optional[bytes] = OMIT,
        photo: typing.Optional[bytes] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AtsApplication:
        """
        Update ATS Application data

        Parameters
        ----------
        id : str
            (Required)

        ats_application_phase_id : typing.Optional[int]

        qualified : typing.Optional[bool]

        first_name : typing.Optional[str]

        last_name : typing.Optional[str]

        phone : typing.Optional[str]

        email : typing.Optional[str]

        personal_url : typing.Optional[str]

        disqualified_reason : typing.Optional[PutV1AtsApplicationsIdRequestDisqualifiedReason]

        cv : typing.Optional[bytes]

        photo : typing.Optional[bytes]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AtsApplication
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.ats_applications.update_application(
            id="id",
        )
        """
        _response = self._raw_client.update_application(
            id,
            ats_application_phase_id=ats_application_phase_id,
            qualified=qualified,
            first_name=first_name,
            last_name=last_name,
            phone=phone,
            email=email,
            personal_url=personal_url,
            disqualified_reason=disqualified_reason,
            cv=cv,
            photo=photo,
            request_options=request_options,
        )
        return _response.data


class AsyncAtsApplicationsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAtsApplicationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAtsApplicationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAtsApplicationsClient
        """
        return self._raw_client

    async def creates_an_application(
        self,
        *,
        ats_job_posting_id: int,
        source: PostV1AtsApplicationsRequestSource,
        medium: typing.Optional[str] = OMIT,
        ats_candidate_id: typing.Optional[int] = OMIT,
        cover_letter: typing.Optional[str] = OMIT,
        first_name: typing.Optional[str] = OMIT,
        last_name: typing.Optional[str] = OMIT,
        phone: typing.Optional[str] = OMIT,
        email: typing.Optional[str] = OMIT,
        cv: typing.Optional[core.File] = OMIT,
        photo: typing.Optional[core.File] = OMIT,
        answers: typing.Optional[typing.List[PostV1AtsApplicationsRequestAnswersItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AtsApplication:
        """
        This endpoint allows a consumer to create and store Ats Applications in Factorial

        Parameters
        ----------
        ats_job_posting_id : int

        source : PostV1AtsApplicationsRequestSource

        medium : typing.Optional[str]

        ats_candidate_id : typing.Optional[int]

        cover_letter : typing.Optional[str]

        first_name : typing.Optional[str]

        last_name : typing.Optional[str]

        phone : typing.Optional[str]

        email : typing.Optional[str]

        cv : typing.Optional[core.File]
            See core.File for more documentation

        photo : typing.Optional[core.File]
            See core.File for more documentation

        answers : typing.Optional[typing.List[PostV1AtsApplicationsRequestAnswersItem]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AtsApplication
            Created

        Examples
        --------
        import asyncio

        from fern.ats_applications import PostV1AtsApplicationsRequestSource

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.ats_applications.creates_an_application(
                ats_job_posting_id=1,
                source=PostV1AtsApplicationsRequestSource.INDEED,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.creates_an_application(
            ats_job_posting_id=ats_job_posting_id,
            source=source,
            medium=medium,
            ats_candidate_id=ats_candidate_id,
            cover_letter=cover_letter,
            first_name=first_name,
            last_name=last_name,
            phone=phone,
            email=email,
            cv=cv,
            photo=photo,
            answers=answers,
            request_options=request_options,
        )
        return _response.data

    async def update_application(
        self,
        id: str,
        *,
        ats_application_phase_id: typing.Optional[int] = OMIT,
        qualified: typing.Optional[bool] = OMIT,
        first_name: typing.Optional[str] = OMIT,
        last_name: typing.Optional[str] = OMIT,
        phone: typing.Optional[str] = OMIT,
        email: typing.Optional[str] = OMIT,
        personal_url: typing.Optional[str] = OMIT,
        disqualified_reason: typing.Optional[PutV1AtsApplicationsIdRequestDisqualifiedReason] = OMIT,
        cv: typing.Optional[bytes] = OMIT,
        photo: typing.Optional[bytes] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AtsApplication:
        """
        Update ATS Application data

        Parameters
        ----------
        id : str
            (Required)

        ats_application_phase_id : typing.Optional[int]

        qualified : typing.Optional[bool]

        first_name : typing.Optional[str]

        last_name : typing.Optional[str]

        phone : typing.Optional[str]

        email : typing.Optional[str]

        personal_url : typing.Optional[str]

        disqualified_reason : typing.Optional[PutV1AtsApplicationsIdRequestDisqualifiedReason]

        cv : typing.Optional[bytes]

        photo : typing.Optional[bytes]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AtsApplication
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
            await client.ats_applications.update_application(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_application(
            id,
            ats_application_phase_id=ats_application_phase_id,
            qualified=qualified,
            first_name=first_name,
            last_name=last_name,
            phone=phone,
            email=email,
            personal_url=personal_url,
            disqualified_reason=disqualified_reason,
            cv=cv,
            photo=photo,
            request_options=request_options,
        )
        return _response.data

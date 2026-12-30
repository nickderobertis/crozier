

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.id_attribute import IdAttribute
from ..types.pagination_filter import PaginationFilter
from ..types.participant_response import ParticipantResponse
from ..types.participants_filter import ParticipantsFilter
from ..types.participants_response import ParticipantsResponse
from ..types.sorting_timestamps import SortingTimestamps
from .raw_client import AsyncRawParticipantsClient, RawParticipantsClient
from .types.participant_change_schedule_request_data import ParticipantChangeScheduleRequestData
from .types.participant_defer_request_data import ParticipantDeferRequestData
from .types.participant_resume_request_data import ParticipantResumeRequestData
from .types.participant_withdraw_request_data import ParticipantWithdrawRequestData


OMIT = typing.cast(typing.Any, ...)


class ParticipantsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawParticipantsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawParticipantsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawParticipantsClient
        """
        return self._raw_client

    def get_participants(
        self,
        *,
        filter: typing.Optional[ParticipantsFilter] = None,
        page: typing.Optional[PaginationFilter] = None,
        sort: typing.Optional[SortingTimestamps] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ParticipantsResponse:
        """
        Parameters
        ----------
        filter : typing.Optional[ParticipantsFilter]

        page : typing.Optional[PaginationFilter]

        sort : typing.Optional[SortingTimestamps]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ParticipantsResponse
            A list of participants

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.participants.get_participants()
        """
        _response = self._raw_client.get_participants(
            filter=filter, page=page, sort=sort, request_options=request_options
        )
        return _response.data

    def get_participant(
        self, id: IdAttribute, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ParticipantResponse:
        """
        Parameters
        ----------
        id : IdAttribute

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ParticipantResponse
            A single participant

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.participants.get_participant(
            id="d0b4a32e-a272-489e-b30a-cb17131457fc",
        )
        """
        _response = self._raw_client.get_participant(id, request_options=request_options)
        return _response.data

    def withdraw_participant(
        self,
        id: IdAttribute,
        *,
        data: ParticipantWithdrawRequestData,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ParticipantResponse:
        """
        Parameters
        ----------
        id : IdAttribute

        data : ParticipantWithdrawRequestData
            A participant withdrawal

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ParticipantResponse
            The participant being withdrawn

        Examples
        --------
        from fern.participants import (
            ParticipantWithdrawRequestData,
            ParticipantWithdrawRequestDataAttributes,
            ParticipantWithdrawRequestDataAttributesCourseIdentifier,
            ParticipantWithdrawRequestDataAttributesReason,
            ParticipantWithdrawRequestDataType,
        )

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.participants.withdraw_participant(
            id="d0b4a32e-a272-489e-b30a-cb17131457fc",
            data=ParticipantWithdrawRequestData(
                type=ParticipantWithdrawRequestDataType.PARTICIPANT_WITHDRAW,
                attributes=ParticipantWithdrawRequestDataAttributes(
                    reason=ParticipantWithdrawRequestDataAttributesReason.LEFT_TEACHING_PROFESSION,
                    course_identifier=ParticipantWithdrawRequestDataAttributesCourseIdentifier.ECF_MENTOR,
                ),
            ),
        )
        """
        _response = self._raw_client.withdraw_participant(id, data=data, request_options=request_options)
        return _response.data

    def defer_participant(
        self,
        id: IdAttribute,
        *,
        data: ParticipantDeferRequestData,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ParticipantResponse:
        """
        Parameters
        ----------
        id : IdAttribute

        data : ParticipantDeferRequestData
            A participant deferral

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ParticipantResponse
            The participant being deferred

        Examples
        --------
        from fern.participants import (
            ParticipantDeferRequestData,
            ParticipantDeferRequestDataAttributes,
            ParticipantDeferRequestDataAttributesCourseIdentifier,
            ParticipantDeferRequestDataAttributesReason,
            ParticipantDeferRequestDataType,
        )

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.participants.defer_participant(
            id="d0b4a32e-a272-489e-b30a-cb17131457fc",
            data=ParticipantDeferRequestData(
                type=ParticipantDeferRequestDataType.PARTICIPANT_DEFER,
                attributes=ParticipantDeferRequestDataAttributes(
                    reason=ParticipantDeferRequestDataAttributesReason.BEREAVEMENT,
                    course_identifier=ParticipantDeferRequestDataAttributesCourseIdentifier.ECF_MENTOR,
                ),
            ),
        )
        """
        _response = self._raw_client.defer_participant(id, data=data, request_options=request_options)
        return _response.data

    def resume_participant(
        self,
        id: IdAttribute,
        *,
        data: ParticipantResumeRequestData,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ParticipantResponse:
        """
        Parameters
        ----------
        id : IdAttribute

        data : ParticipantResumeRequestData
            A participant resumption

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ParticipantResponse
            The participant being resumed

        Examples
        --------
        from fern.participants import (
            ParticipantResumeRequestData,
            ParticipantResumeRequestDataAttributes,
            ParticipantResumeRequestDataAttributesCourseIdentifier,
            ParticipantResumeRequestDataType,
        )

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.participants.resume_participant(
            id="d0b4a32e-a272-489e-b30a-cb17131457fc",
            data=ParticipantResumeRequestData(
                type=ParticipantResumeRequestDataType.PARTICIPANT_RESUME,
                attributes=ParticipantResumeRequestDataAttributes(
                    course_identifier=ParticipantResumeRequestDataAttributesCourseIdentifier.ECF_MENTOR,
                ),
            ),
        )
        """
        _response = self._raw_client.resume_participant(id, data=data, request_options=request_options)
        return _response.data

    def change_schedule_participant(
        self,
        id: IdAttribute,
        *,
        data: ParticipantChangeScheduleRequestData,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ParticipantResponse:
        """
        Parameters
        ----------
        id : IdAttribute

        data : ParticipantChangeScheduleRequestData
            The change schedule request for a participant

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ParticipantResponse
            The participant changing schedule

        Examples
        --------
        from fern.participants import (
            ParticipantChangeScheduleRequestData,
            ParticipantChangeScheduleRequestDataAttributes,
            ParticipantChangeScheduleRequestDataAttributesCourseIdentifier,
            ParticipantChangeScheduleRequestDataAttributesScheduleIdentifier,
            ParticipantChangeScheduleRequestDataType,
        )

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.participants.change_schedule_participant(
            id="d0b4a32e-a272-489e-b30a-cb17131457fc",
            data=ParticipantChangeScheduleRequestData(
                type=ParticipantChangeScheduleRequestDataType.PARTICIPANT_CHANGE_SCHEDULE,
                attributes=ParticipantChangeScheduleRequestDataAttributes(
                    schedule_identifier=ParticipantChangeScheduleRequestDataAttributesScheduleIdentifier.ECF_STANDARD_JANUARY,
                    course_identifier=ParticipantChangeScheduleRequestDataAttributesCourseIdentifier.ECF_MENTOR,
                ),
            ),
        )
        """
        _response = self._raw_client.change_schedule_participant(id, data=data, request_options=request_options)
        return _response.data


class AsyncParticipantsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawParticipantsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawParticipantsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawParticipantsClient
        """
        return self._raw_client

    async def get_participants(
        self,
        *,
        filter: typing.Optional[ParticipantsFilter] = None,
        page: typing.Optional[PaginationFilter] = None,
        sort: typing.Optional[SortingTimestamps] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ParticipantsResponse:
        """
        Parameters
        ----------
        filter : typing.Optional[ParticipantsFilter]

        page : typing.Optional[PaginationFilter]

        sort : typing.Optional[SortingTimestamps]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ParticipantsResponse
            A list of participants

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.participants.get_participants()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_participants(
            filter=filter, page=page, sort=sort, request_options=request_options
        )
        return _response.data

    async def get_participant(
        self, id: IdAttribute, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ParticipantResponse:
        """
        Parameters
        ----------
        id : IdAttribute

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ParticipantResponse
            A single participant

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.participants.get_participant(
                id="d0b4a32e-a272-489e-b30a-cb17131457fc",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_participant(id, request_options=request_options)
        return _response.data

    async def withdraw_participant(
        self,
        id: IdAttribute,
        *,
        data: ParticipantWithdrawRequestData,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ParticipantResponse:
        """
        Parameters
        ----------
        id : IdAttribute

        data : ParticipantWithdrawRequestData
            A participant withdrawal

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ParticipantResponse
            The participant being withdrawn

        Examples
        --------
        import asyncio

        from fern.participants import (
            ParticipantWithdrawRequestData,
            ParticipantWithdrawRequestDataAttributes,
            ParticipantWithdrawRequestDataAttributesCourseIdentifier,
            ParticipantWithdrawRequestDataAttributesReason,
            ParticipantWithdrawRequestDataType,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.participants.withdraw_participant(
                id="d0b4a32e-a272-489e-b30a-cb17131457fc",
                data=ParticipantWithdrawRequestData(
                    type=ParticipantWithdrawRequestDataType.PARTICIPANT_WITHDRAW,
                    attributes=ParticipantWithdrawRequestDataAttributes(
                        reason=ParticipantWithdrawRequestDataAttributesReason.LEFT_TEACHING_PROFESSION,
                        course_identifier=ParticipantWithdrawRequestDataAttributesCourseIdentifier.ECF_MENTOR,
                    ),
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.withdraw_participant(id, data=data, request_options=request_options)
        return _response.data

    async def defer_participant(
        self,
        id: IdAttribute,
        *,
        data: ParticipantDeferRequestData,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ParticipantResponse:
        """
        Parameters
        ----------
        id : IdAttribute

        data : ParticipantDeferRequestData
            A participant deferral

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ParticipantResponse
            The participant being deferred

        Examples
        --------
        import asyncio

        from fern.participants import (
            ParticipantDeferRequestData,
            ParticipantDeferRequestDataAttributes,
            ParticipantDeferRequestDataAttributesCourseIdentifier,
            ParticipantDeferRequestDataAttributesReason,
            ParticipantDeferRequestDataType,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.participants.defer_participant(
                id="d0b4a32e-a272-489e-b30a-cb17131457fc",
                data=ParticipantDeferRequestData(
                    type=ParticipantDeferRequestDataType.PARTICIPANT_DEFER,
                    attributes=ParticipantDeferRequestDataAttributes(
                        reason=ParticipantDeferRequestDataAttributesReason.BEREAVEMENT,
                        course_identifier=ParticipantDeferRequestDataAttributesCourseIdentifier.ECF_MENTOR,
                    ),
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.defer_participant(id, data=data, request_options=request_options)
        return _response.data

    async def resume_participant(
        self,
        id: IdAttribute,
        *,
        data: ParticipantResumeRequestData,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ParticipantResponse:
        """
        Parameters
        ----------
        id : IdAttribute

        data : ParticipantResumeRequestData
            A participant resumption

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ParticipantResponse
            The participant being resumed

        Examples
        --------
        import asyncio

        from fern.participants import (
            ParticipantResumeRequestData,
            ParticipantResumeRequestDataAttributes,
            ParticipantResumeRequestDataAttributesCourseIdentifier,
            ParticipantResumeRequestDataType,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.participants.resume_participant(
                id="d0b4a32e-a272-489e-b30a-cb17131457fc",
                data=ParticipantResumeRequestData(
                    type=ParticipantResumeRequestDataType.PARTICIPANT_RESUME,
                    attributes=ParticipantResumeRequestDataAttributes(
                        course_identifier=ParticipantResumeRequestDataAttributesCourseIdentifier.ECF_MENTOR,
                    ),
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.resume_participant(id, data=data, request_options=request_options)
        return _response.data

    async def change_schedule_participant(
        self,
        id: IdAttribute,
        *,
        data: ParticipantChangeScheduleRequestData,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ParticipantResponse:
        """
        Parameters
        ----------
        id : IdAttribute

        data : ParticipantChangeScheduleRequestData
            The change schedule request for a participant

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ParticipantResponse
            The participant changing schedule

        Examples
        --------
        import asyncio

        from fern.participants import (
            ParticipantChangeScheduleRequestData,
            ParticipantChangeScheduleRequestDataAttributes,
            ParticipantChangeScheduleRequestDataAttributesCourseIdentifier,
            ParticipantChangeScheduleRequestDataAttributesScheduleIdentifier,
            ParticipantChangeScheduleRequestDataType,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.participants.change_schedule_participant(
                id="d0b4a32e-a272-489e-b30a-cb17131457fc",
                data=ParticipantChangeScheduleRequestData(
                    type=ParticipantChangeScheduleRequestDataType.PARTICIPANT_CHANGE_SCHEDULE,
                    attributes=ParticipantChangeScheduleRequestDataAttributes(
                        schedule_identifier=ParticipantChangeScheduleRequestDataAttributesScheduleIdentifier.ECF_STANDARD_JANUARY,
                        course_identifier=ParticipantChangeScheduleRequestDataAttributesCourseIdentifier.ECF_MENTOR,
                    ),
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.change_schedule_participant(id, data=data, request_options=request_options)
        return _response.data

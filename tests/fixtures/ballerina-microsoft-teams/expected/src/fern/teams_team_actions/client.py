

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.key_value_pair import KeyValuePair
from .raw_client import AsyncRawTeamsTeamActionsClient, RawTeamsTeamActionsClient
from .types.send_activity_notification_request_preview_text import SendActivityNotificationRequestPreviewText
from .types.send_activity_notification_request_recipient import SendActivityNotificationRequestRecipient
from .types.send_activity_notification_request_topic import SendActivityNotificationRequestTopic


OMIT = typing.cast(typing.Any, ...)


class TeamsTeamActionsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTeamsTeamActionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTeamsTeamActionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTeamsTeamActionsClient
        """
        return self._raw_client

    def send_activity_notification(
        self,
        team_id: str,
        *,
        teams_app_id: typing.Optional[str] = OMIT,
        icon_id: typing.Optional[str] = OMIT,
        chain_id: typing.Optional[int] = OMIT,
        template_parameters: typing.Optional[typing.Sequence[KeyValuePair]] = OMIT,
        recipient: typing.Optional[SendActivityNotificationRequestRecipient] = OMIT,
        topic: typing.Optional[SendActivityNotificationRequestTopic] = OMIT,
        activity_type: typing.Optional[str] = OMIT,
        preview_text: typing.Optional[SendActivityNotificationRequestPreviewText] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Send an activity feed notification in the scope of a team. For more information about sending notifications and the requirements for doing so, see
        sending Teams activity notifications.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        teams_app_id : typing.Optional[str]

        icon_id : typing.Optional[str]

        chain_id : typing.Optional[int]

        template_parameters : typing.Optional[typing.Sequence[KeyValuePair]]

        recipient : typing.Optional[SendActivityNotificationRequestRecipient]

        topic : typing.Optional[SendActivityNotificationRequestTopic]

        activity_type : typing.Optional[str]

        preview_text : typing.Optional[SendActivityNotificationRequestPreviewText]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_team_actions.send_activity_notification(
            team_id="teamId",
        )
        """
        _response = self._raw_client.send_activity_notification(
            team_id,
            teams_app_id=teams_app_id,
            icon_id=icon_id,
            chain_id=chain_id,
            template_parameters=template_parameters,
            recipient=recipient,
            topic=topic,
            activity_type=activity_type,
            preview_text=preview_text,
            request_options=request_options,
        )
        return _response.data


class AsyncTeamsTeamActionsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTeamsTeamActionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTeamsTeamActionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTeamsTeamActionsClient
        """
        return self._raw_client

    async def send_activity_notification(
        self,
        team_id: str,
        *,
        teams_app_id: typing.Optional[str] = OMIT,
        icon_id: typing.Optional[str] = OMIT,
        chain_id: typing.Optional[int] = OMIT,
        template_parameters: typing.Optional[typing.Sequence[KeyValuePair]] = OMIT,
        recipient: typing.Optional[SendActivityNotificationRequestRecipient] = OMIT,
        topic: typing.Optional[SendActivityNotificationRequestTopic] = OMIT,
        activity_type: typing.Optional[str] = OMIT,
        preview_text: typing.Optional[SendActivityNotificationRequestPreviewText] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Send an activity feed notification in the scope of a team. For more information about sending notifications and the requirements for doing so, see
        sending Teams activity notifications.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        teams_app_id : typing.Optional[str]

        icon_id : typing.Optional[str]

        chain_id : typing.Optional[int]

        template_parameters : typing.Optional[typing.Sequence[KeyValuePair]]

        recipient : typing.Optional[SendActivityNotificationRequestRecipient]

        topic : typing.Optional[SendActivityNotificationRequestTopic]

        activity_type : typing.Optional[str]

        preview_text : typing.Optional[SendActivityNotificationRequestPreviewText]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_team_actions.send_activity_notification(
                team_id="teamId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.send_activity_notification(
            team_id,
            teams_app_id=teams_app_id,
            icon_id=icon_id,
            chain_id=chain_id,
            template_parameters=template_parameters,
            recipient=recipient,
            topic=topic,
            activity_type=activity_type,
            preview_text=preview_text,
            request_options=request_options,
        )
        return _response.data

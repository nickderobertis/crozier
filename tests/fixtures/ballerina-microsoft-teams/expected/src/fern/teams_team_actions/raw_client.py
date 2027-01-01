

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..errors.client_request_error import ClientRequestError
from ..errors.server_error import ServerError
from ..types.key_value_pair import KeyValuePair
from ..types.o_data_errors_o_data_error import ODataErrorsODataError
from .types.send_activity_notification_request_preview_text import SendActivityNotificationRequestPreviewText
from .types.send_activity_notification_request_recipient import SendActivityNotificationRequestRecipient
from .types.send_activity_notification_request_topic import SendActivityNotificationRequestTopic
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawTeamsTeamActionsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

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
    ) -> HttpResponse[None]:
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
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"teams/{encode_path_param(team_id)}/sendActivityNotification",
            method="POST",
            json={
                "teamsAppId": teams_app_id,
                "iconId": icon_id,
                "chainId": chain_id,
                "templateParameters": convert_and_respect_annotation_metadata(
                    object_=template_parameters, annotation=typing.Sequence[KeyValuePair], direction="write"
                ),
                "recipient": convert_and_respect_annotation_metadata(
                    object_=recipient, annotation=SendActivityNotificationRequestRecipient, direction="write"
                ),
                "topic": convert_and_respect_annotation_metadata(
                    object_=topic, annotation=SendActivityNotificationRequestTopic, direction="write"
                ),
                "activityType": activity_type,
                "previewText": convert_and_respect_annotation_metadata(
                    object_=preview_text, annotation=SendActivityNotificationRequestPreviewText, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ODataErrorsODataError,
                        parse_obj_as(
                            type_=ODataErrorsODataError,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            if 500 <= _response.status_code < 600:
                raise ServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ODataErrorsODataError,
                        parse_obj_as(
                            type_=ODataErrorsODataError,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawTeamsTeamActionsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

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
    ) -> AsyncHttpResponse[None]:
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
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"teams/{encode_path_param(team_id)}/sendActivityNotification",
            method="POST",
            json={
                "teamsAppId": teams_app_id,
                "iconId": icon_id,
                "chainId": chain_id,
                "templateParameters": convert_and_respect_annotation_metadata(
                    object_=template_parameters, annotation=typing.Sequence[KeyValuePair], direction="write"
                ),
                "recipient": convert_and_respect_annotation_metadata(
                    object_=recipient, annotation=SendActivityNotificationRequestRecipient, direction="write"
                ),
                "topic": convert_and_respect_annotation_metadata(
                    object_=topic, annotation=SendActivityNotificationRequestTopic, direction="write"
                ),
                "activityType": activity_type,
                "previewText": convert_and_respect_annotation_metadata(
                    object_=preview_text, annotation=SendActivityNotificationRequestPreviewText, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ODataErrorsODataError,
                        parse_obj_as(
                            type_=ODataErrorsODataError,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            if 500 <= _response.status_code < 600:
                raise ServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ODataErrorsODataError,
                        parse_obj_as(
                            type_=ODataErrorsODataError,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

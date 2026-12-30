

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.batch_page import BatchPage
from ..types.local_time_restriction import LocalTimeRestriction
from ..types.media import Media
from ..types.recipient import Recipient
from ..types.resource_id import ResourceId
from ..types.schedule import Schedule
from ..types.text import Text
from ..types.text_auto_reply import TextAutoReply
from ..types.text_auto_reply_page import TextAutoReplyPage
from ..types.text_broadcast import TextBroadcast
from ..types.text_broadcast_big_message_strategy import TextBroadcastBigMessageStrategy
from ..types.text_broadcast_create_response import TextBroadcastCreateResponse
from ..types.text_broadcast_page import TextBroadcastPage
from ..types.text_broadcast_stats_dto import TextBroadcastStatsDto
from ..types.text_broadcast_status import TextBroadcastStatus
from ..types.text_list import TextList
from ..types.text_page import TextPage
from ..types.text_recipient import TextRecipient
from .raw_client import AsyncRawTextsClient, RawTextsClient


OMIT = typing.cast(typing.Any, ...)


class TextsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTextsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTextsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTextsClient
        """
        return self._raw_client

    def find_texts(
        self,
        *,
        id: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,
        campaign_id: typing.Optional[int] = None,
        batch_id: typing.Optional[int] = None,
        from_number: typing.Optional[str] = None,
        to_number: typing.Optional[str] = None,
        label: typing.Optional[str] = None,
        states: typing.Optional[str] = None,
        results: typing.Optional[str] = None,
        inbound: typing.Optional[bool] = None,
        interval_begin: typing.Optional[int] = None,
        interval_end: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        fields: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TextPage:
        """
        Searches for texts sent or received by user. Use "campaignId=0" parameter to query for all texts sent through the POST /texts API. See [call states and results](https://developers.callfire.com/results-responses-errors.html)

        Parameters
        ----------
        id : typing.Optional[typing.Union[int, typing.Sequence[int]]]
            List of Text ids to search for, if ids specified other query params ignored

        campaign_id : typing.Optional[int]
            An id of a campaign, queries for texts inside a particular campaign. Specify null to list texts of all campaigns or 0 for a default campaign

        batch_id : typing.Optional[int]
            An Id of a contact batch, queries for texts which are used in the particular contact batch

        from_number : typing.Optional[str]
            A phone number in E.164 format (11-digit). Example: 12132000384, 67076

        to_number : typing.Optional[str]
            A phone number in E.164 format (11-digit). Example: 12132000384, 67076

        label : typing.Optional[str]
            A label of a text message

        states : typing.Optional[str]
            Expected text statuses in comma separated string, available values: READY, SELECTED, CALLBACK, FINISHED, DISABLED, DNC, DUP, INVALID, TIMEOUT, PERIOD_LIMIT. See [call states and results](https://developers.callfire.com/results-responses-errors.html)

        results : typing.Optional[str]
            Expected text results in comma separated string, available values: SENT, RECEIVED, DNT, TOO_BIG, INTERNAL_ERROR, CARRIER_ERROR, CARRIER_TEMP_ERROR, UNDIALED. See [call states and results](https://developers.callfire.com/results-responses-errors.html)

        inbound : typing.Optional[bool]
            Specify true for inbound or false for outbounds. Do not specify this parameter if you need to get both inbound and outbound texts listed in response

        interval_begin : typing.Optional[int]
            Start of the find time interval, formatted in unix time milliseconds. Example: 1473781817000

        interval_end : typing.Optional[int]
            End of the find time interval, formatted in unix time milliseconds. Example: 1473781817000

        limit : typing.Optional[int]
            To set the maximum number of records to return in a paged list response. The default is 100

        offset : typing.Optional[int]
            Offset to the start of a given page. The default is 0. Check [pagination](https://developers.callfire.com/docs.html#pagination) page for more information about pagination in CallFire API.

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TextPage
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.texts.find_texts()
        """
        _response = self._raw_client.find_texts(
            id=id,
            campaign_id=campaign_id,
            batch_id=batch_id,
            from_number=from_number,
            to_number=to_number,
            label=label,
            states=states,
            results=results,
            inbound=inbound,
            interval_begin=interval_begin,
            interval_end=interval_end,
            limit=limit,
            offset=offset,
            fields=fields,
            request_options=request_options,
        )
        return _response.data

    def send_texts(
        self,
        *,
        request: typing.Sequence[TextRecipient],
        fields: typing.Optional[str] = None,
        campaign_id: typing.Optional[int] = None,
        default_message: typing.Optional[str] = None,
        strict_validation: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TextList:
        """
        Use the /texts API to send individual texts quickly. By default all texts are going out from CallFire's dedicated short code. Example: 67076, 818818 etc

        Parameters
        ----------
        request : typing.Sequence[TextRecipient]

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        campaign_id : typing.Optional[int]
            Specifies a campaignId to send texts through a previously created campaign

        default_message : typing.Optional[str]
            Text message can be overridden by TextRecipient.message field. If multiple recipients have the same text message to a different recipients it is better to specify a single default message and do not duplicate it in each recipient.

        strict_validation : typing.Optional[bool]
            Turns on strict validation for recipients

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TextList
            successful operation

        Examples
        --------
        from fern import FernApi, TextRecipient

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.texts.send_texts(
            request=[TextRecipient()],
        )
        """
        _response = self._raw_client.send_texts(
            request=request,
            fields=fields,
            campaign_id=campaign_id,
            default_message=default_message,
            strict_validation=strict_validation,
            request_options=request_options,
        )
        return _response.data

    def find_text_auto_replys(
        self,
        *,
        fields: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        number: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TextAutoReplyPage:
        """
        Find all text autoreplies created by user. Returns a paged list of TextAutoReply

        Parameters
        ----------
        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        limit : typing.Optional[int]
            To set the maximum number of records to return in a paged list response. The default is 100

        offset : typing.Optional[int]
            Offset to the start of a given page. The default is 0. Check [pagination](https://developers.callfire.com/docs.html#pagination) page for more information about pagination in CallFire API.

        number : typing.Optional[str]
            Phone number in E.164 format (11-digit) which contains a TextAutoReply. Example: 12132000384. If number is empty then operator returns all autoreplies configured for the user's account

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TextAutoReplyPage
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.texts.find_text_auto_replys()
        """
        _response = self._raw_client.find_text_auto_replys(
            fields=fields, limit=limit, offset=offset, number=number, request_options=request_options
        )
        return _response.data

    def create_text_auto_reply(
        self,
        *,
        id: typing.Optional[int] = OMIT,
        keyword: typing.Optional[str] = OMIT,
        match: typing.Optional[str] = OMIT,
        message: typing.Optional[str] = OMIT,
        number: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResourceId:
        """
        CallFire gives you possibility to set up auto reply messages for your numbers and keywords. You can set a general auto reply for anyone who texts your number, keyword, and/or include a text to match, so that the auto reply would be sent only to those who text the matched text

        Parameters
        ----------
        id : typing.Optional[int]
            An id of a text auto reply

        keyword : typing.Optional[str]
            Setup autoreply for a given keyword

        match : typing.Optional[str]
            Text to match. If it is set then autoreply will be sent to a person who texted message with matched text. Case insensitive, if parameter is not specified then all texts will be matched

        message : typing.Optional[str]
            A text message to return as an auto reply

        number : typing.Optional[str]
            Setup autoreply for a given phone number, E.164 format (11-digit). Example: 12132000384

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResourceId
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.texts.create_text_auto_reply()
        """
        _response = self._raw_client.create_text_auto_reply(
            id=id, keyword=keyword, match=match, message=message, number=number, request_options=request_options
        )
        return _response.data

    def get_text_auto_reply(
        self, id: int, *, fields: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> TextAutoReply:
        """
        Returns a single TextAutoReply instance for a given text auto reply id

        Parameters
        ----------
        id : int
            An id of a text auto reply

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TextAutoReply
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.texts.get_text_auto_reply(
            id=1000000,
        )
        """
        _response = self._raw_client.get_text_auto_reply(id, fields=fields, request_options=request_options)
        return _response.data

    def delete_text_auto_reply(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Deletes a text auto reply and removes the configuration. Can not delete a TextAutoReply which is currently active for a campaign

        Parameters
        ----------
        id : int
            An id of a text auto reply

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.texts.delete_text_auto_reply(
            id=1000000,
        )
        """
        _response = self._raw_client.delete_text_auto_reply(id, request_options=request_options)
        return _response.data

    def find_text_broadcasts(
        self,
        *,
        name: typing.Optional[str] = None,
        label: typing.Optional[str] = None,
        running: typing.Optional[bool] = None,
        scheduled: typing.Optional[bool] = None,
        interval_begin: typing.Optional[int] = None,
        interval_end: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        fields: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TextBroadcastPage:
        """
        Searches for all text broadcasts created by user. Can query on label, name, and the current running status of the campaign. Returns a paged list of text broadcasts

        Parameters
        ----------
        name : typing.Optional[str]
            A name of text broadcast

        label : typing.Optional[str]
            A label of a text broadcast

        running : typing.Optional[bool]
            Returns broadcasts only in running state.

        scheduled : typing.Optional[bool]
            Specify whether the campaigns should be scheduled or not

        interval_begin : typing.Optional[int]
            Start of the find time interval, formatted in unix time milliseconds. Example: 1473781817000 for Sat, 05 Jan 1985 14:03:37 GMT

        interval_end : typing.Optional[int]
            End of the find time interval, formatted in unix time milliseconds. Example: 1473781817000 for Sat, 05 Jan 1985 14:03:37 GMT

        limit : typing.Optional[int]
            To set the maximum number of records to return in a paged list response. The default is 100

        offset : typing.Optional[int]
            Offset to the start of a given page. The default is 0. Check [pagination](https://developers.callfire.com/docs.html#pagination) page for more information about pagination in CallFire API.

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TextBroadcastPage
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.texts.find_text_broadcasts()
        """
        _response = self._raw_client.find_text_broadcasts(
            name=name,
            label=label,
            running=running,
            scheduled=scheduled,
            interval_begin=interval_begin,
            interval_end=interval_end,
            limit=limit,
            offset=offset,
            fields=fields,
            request_options=request_options,
        )
        return _response.data

    def create_text_broadcast(
        self,
        *,
        start: typing.Optional[bool] = None,
        strict_validation: typing.Optional[bool] = None,
        big_message_strategy: typing.Optional[TextBroadcastBigMessageStrategy] = OMIT,
        from_number: typing.Optional[str] = OMIT,
        id: typing.Optional[int] = OMIT,
        labels: typing.Optional[typing.Sequence[str]] = OMIT,
        last_modified: typing.Optional[int] = OMIT,
        local_time_restriction: typing.Optional[LocalTimeRestriction] = OMIT,
        max_active: typing.Optional[int] = OMIT,
        media: typing.Optional[typing.Sequence[Media]] = OMIT,
        message: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        recipients: typing.Optional[typing.Sequence[TextRecipient]] = OMIT,
        resume_next_day: typing.Optional[bool] = OMIT,
        schedules: typing.Optional[typing.Sequence[Schedule]] = OMIT,
        status: typing.Optional[TextBroadcastStatus] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResourceId:
        """
        Creates a text broadcast campaign using the Text Broadcast API. Send a TextBroadcast object in the message body to detail a text broadcast campaign. A campaign can be created without contacts and with bare minimum configuration, but contacts have to be added further on to use the campaign. It supports scheduling, retry logic, pattern-based messages.

        Parameters
        ----------
        start : typing.Optional[bool]
            If true then starts the campaign immediately (not required).

        strict_validation : typing.Optional[bool]
            Turns on strict validation for recipients. System will reply with BAD_REQUEST(400) if strictValidation = true and one of numbers didn't pass validation

        big_message_strategy : typing.Optional[TextBroadcastBigMessageStrategy]
            If message length exceeds 160 characters, multiple messages will be sent, SEND_MULTIPLE strategy is chosen by default. Available values: SEND_MULTIPLE - send text as multiple messages, DO_NOT_SEND - do not send text if it exceeds 160 characters, TRIM - trims text message to 160 characters

        from_number : typing.Optional[str]
            A phone number in E.164 format (11-digit) or short code. Example: 12132000384, 67076, etc

        id : typing.Optional[int]
            A unique id of a broadcast

        labels : typing.Optional[typing.Sequence[str]]
            A labels of a broadcast

        last_modified : typing.Optional[int]
            A time when the given resource was updated, formatted in unix time milliseconds (read only). Example: 1473781817000

        local_time_restriction : typing.Optional[LocalTimeRestriction]

        max_active : typing.Optional[int]
            A maximum number of texts that CallFire dials at once

        media : typing.Optional[typing.Sequence[Media]]
            ~

        message : typing.Optional[str]
            A text message

        name : typing.Optional[str]
            A name of a broadcast

        recipients : typing.Optional[typing.Sequence[TextRecipient]]
            Recipients of a text campaign, can be an existing contacts or a new one

        resume_next_day : typing.Optional[bool]
            ~

        schedules : typing.Optional[typing.Sequence[Schedule]]
            ~

        status : typing.Optional[TextBroadcastStatus]
            A status of a broadcast. SETUP - campaign isn't configured yet; START_PENDING - waiting for contact batch population; RUNNING - campaign is running; STOPPED - campaign is stopped; FINISHED - campaign is finished; ARCHIVED - campaign was archived

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResourceId
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.texts.create_text_broadcast()
        """
        _response = self._raw_client.create_text_broadcast(
            start=start,
            strict_validation=strict_validation,
            big_message_strategy=big_message_strategy,
            from_number=from_number,
            id=id,
            labels=labels,
            last_modified=last_modified,
            local_time_restriction=local_time_restriction,
            max_active=max_active,
            media=media,
            message=message,
            name=name,
            recipients=recipients,
            resume_next_day=resume_next_day,
            schedules=schedules,
            status=status,
            request_options=request_options,
        )
        return _response.data

    def get_text_broadcast(
        self, id: int, *, fields: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> TextBroadcast:
        """
        Returns a single TextBroadcast instance for a given text broadcast id

        Parameters
        ----------
        id : int
            An id of a text broadcast

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TextBroadcast
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.texts.get_text_broadcast(
            id=1000000,
        )
        """
        _response = self._raw_client.get_text_broadcast(id, fields=fields, request_options=request_options)
        return _response.data

    def update_text_broadcast(
        self,
        id_: int,
        *,
        strict_validation: typing.Optional[bool] = None,
        big_message_strategy: typing.Optional[TextBroadcastBigMessageStrategy] = OMIT,
        from_number: typing.Optional[str] = OMIT,
        id: typing.Optional[int] = OMIT,
        labels: typing.Optional[typing.Sequence[str]] = OMIT,
        last_modified: typing.Optional[int] = OMIT,
        local_time_restriction: typing.Optional[LocalTimeRestriction] = OMIT,
        max_active: typing.Optional[int] = OMIT,
        media: typing.Optional[typing.Sequence[Media]] = OMIT,
        message: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        recipients: typing.Optional[typing.Sequence[TextRecipient]] = OMIT,
        resume_next_day: typing.Optional[bool] = OMIT,
        schedules: typing.Optional[typing.Sequence[Schedule]] = OMIT,
        status: typing.Optional[TextBroadcastStatus] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TextBroadcastCreateResponse:
        """
        Allows modifying the configuration of existing text broadcast campaign. See TextBroadcast for more information on what can/can't be updated on this API

        Parameters
        ----------
        id_ : int
            An id of a text broadcast

        strict_validation : typing.Optional[bool]
            Turns on strict validation for recipients. System will reply with BAD_REQUEST(400) if strictValidation = true and one of numbers didn't pass validation

        big_message_strategy : typing.Optional[TextBroadcastBigMessageStrategy]
            If message length exceeds 160 characters, multiple messages will be sent, SEND_MULTIPLE strategy is chosen by default. Available values: SEND_MULTIPLE - send text as multiple messages, DO_NOT_SEND - do not send text if it exceeds 160 characters, TRIM - trims text message to 160 characters

        from_number : typing.Optional[str]
            A phone number in E.164 format (11-digit) or short code. Example: 12132000384, 67076, etc

        id : typing.Optional[int]
            A unique id of a broadcast

        labels : typing.Optional[typing.Sequence[str]]
            A labels of a broadcast

        last_modified : typing.Optional[int]
            A time when the given resource was updated, formatted in unix time milliseconds (read only). Example: 1473781817000

        local_time_restriction : typing.Optional[LocalTimeRestriction]

        max_active : typing.Optional[int]
            A maximum number of texts that CallFire dials at once

        media : typing.Optional[typing.Sequence[Media]]
            ~

        message : typing.Optional[str]
            A text message

        name : typing.Optional[str]
            A name of a broadcast

        recipients : typing.Optional[typing.Sequence[TextRecipient]]
            Recipients of a text campaign, can be an existing contacts or a new one

        resume_next_day : typing.Optional[bool]
            ~

        schedules : typing.Optional[typing.Sequence[Schedule]]
            ~

        status : typing.Optional[TextBroadcastStatus]
            A status of a broadcast. SETUP - campaign isn't configured yet; START_PENDING - waiting for contact batch population; RUNNING - campaign is running; STOPPED - campaign is stopped; FINISHED - campaign is finished; ARCHIVED - campaign was archived

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TextBroadcastCreateResponse
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.texts.update_text_broadcast(
            id_=1000000,
        )
        """
        _response = self._raw_client.update_text_broadcast(
            id_,
            strict_validation=strict_validation,
            big_message_strategy=big_message_strategy,
            from_number=from_number,
            id=id,
            labels=labels,
            last_modified=last_modified,
            local_time_restriction=local_time_restriction,
            max_active=max_active,
            media=media,
            message=message,
            name=name,
            recipients=recipients,
            resume_next_day=resume_next_day,
            schedules=schedules,
            status=status,
            request_options=request_options,
        )
        return _response.data

    def archive_text_broadcast(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Archives a text broadcast (and hides it in the search results)

        Parameters
        ----------
        id : int
            An id of a text broadcast to archive

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.texts.archive_text_broadcast(
            id=1000000,
        )
        """
        _response = self._raw_client.archive_text_broadcast(id, request_options=request_options)
        return _response.data

    def get_text_broadcast_batches(
        self,
        id: int,
        *,
        fields: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BatchPage:
        """
        This endpoint will enable the user to page through all of the batches for a particular text broadcast campaign

        Parameters
        ----------
        id : int
            An id of a text broadcast

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        limit : typing.Optional[int]
            To set the maximum number of records to return in a paged list response. The default is 100

        offset : typing.Optional[int]
            Offset to the start of a given page. The default is 0. Check [pagination](https://developers.callfire.com/docs.html#pagination) page for more information about pagination in CallFire API.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BatchPage
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.texts.get_text_broadcast_batches(
            id=1000000,
        )
        """
        _response = self._raw_client.get_text_broadcast_batches(
            id, fields=fields, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    def add_text_broadcast_batch(
        self,
        id: int,
        *,
        strict_validation: typing.Optional[bool] = None,
        contact_list_id: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        recipients: typing.Optional[typing.Sequence[Recipient]] = OMIT,
        scrub_duplicates: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResourceId:
        """
        Allows adding an extra batches to an already created text broadcast campaign. The batches which being  added pass the CallFire validation process (unlike in the recipients version of this API). That is why using of a scrubDuplicates flag remove duplicates from your batch. Batches may be added as a contact list id, a list of contact ids, or a list of numbers

        Parameters
        ----------
        id : int
            An id of a text broadcast

        strict_validation : typing.Optional[bool]
            Turns on strict validation for recipients. System will reply with BAD_REQUEST(400) if strictValidation = true and one of numbers didn't pass validation

        contact_list_id : typing.Optional[int]
            An id of existing contact list

        name : typing.Optional[str]
            A name of batch

        recipients : typing.Optional[typing.Sequence[Recipient]]
            A list of Recipient objects. For each recipient you can set its phone number or existing contact id to use contact which already exists in account

        scrub_duplicates : typing.Optional[bool]
            Removes duplicate recipients from batch if true

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResourceId
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.texts.add_text_broadcast_batch(
            id=1000000,
        )
        """
        _response = self._raw_client.add_text_broadcast_batch(
            id,
            strict_validation=strict_validation,
            contact_list_id=contact_list_id,
            name=name,
            recipients=recipients,
            scrub_duplicates=scrub_duplicates,
            request_options=request_options,
        )
        return _response.data

    def add_text_broadcast_recipients(
        self,
        id: int,
        *,
        request: typing.Sequence[TextRecipient],
        fields: typing.Optional[str] = None,
        strict_validation: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TextList:
        """
        Use this API to add recipients to a text broadcast which is already created. Post a list of Recipient objects to be immediately added to the text broadcast campaign. These contacts will not go through validation process, and will be acted upon as they are added. Recipients may be added as a list of contact ids, or list of numbers

        Parameters
        ----------
        id : int
            An id of a text broadcast

        request : typing.Sequence[TextRecipient]

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        strict_validation : typing.Optional[bool]
            Turns on strict validation for recipients. System will reply with BAD_REQUEST(400) if strictValidation = true and one of numbers didn't pass validation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TextList
            successful operation

        Examples
        --------
        from fern import FernApi, TextRecipient

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.texts.add_text_broadcast_recipients(
            id=1000000,
            request=[TextRecipient()],
        )
        """
        _response = self._raw_client.add_text_broadcast_recipients(
            id, request=request, fields=fields, strict_validation=strict_validation, request_options=request_options
        )
        return _response.data

    def start_text_broadcast(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Starts a text broadcast

        Parameters
        ----------
        id : int
            An id of a text broadcast to start

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.texts.start_text_broadcast(
            id=1000000,
        )
        """
        _response = self._raw_client.start_text_broadcast(id, request_options=request_options)
        return _response.data

    def get_text_broadcast_stats(
        self,
        id: int,
        *,
        fields: typing.Optional[str] = None,
        begin: typing.Optional[int] = None,
        end: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TextBroadcastStatsDto:
        """
        Returns the broadcast statistics. Example: total number of the sent/received actions, total cost, number of remaining outbound actions, error count, etc

        Parameters
        ----------
        id : int
            An id of a text broadcast

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        begin : typing.Optional[int]
            Start of a search find time interval, formatted in unix time milliseconds. Example: 1473781817000 for Sat, 05 Jan 1985 14:03:37 GMT

        end : typing.Optional[int]
            End of a search time interval, formatted in unix time milliseconds. Example: 1473781817000 for Sat, 05 Jan 1985 14:03:37 GMT

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TextBroadcastStatsDto
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.texts.get_text_broadcast_stats(
            id=1000000,
        )
        """
        _response = self._raw_client.get_text_broadcast_stats(
            id, fields=fields, begin=begin, end=end, request_options=request_options
        )
        return _response.data

    def stop_text_broadcast(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Stops a text broadcast

        Parameters
        ----------
        id : int
            An Id of a text broadcast. To stop the broadcast

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.texts.stop_text_broadcast(
            id=1000000,
        )
        """
        _response = self._raw_client.stop_text_broadcast(id, request_options=request_options)
        return _response.data

    def get_text_broadcast_texts(
        self,
        id: int,
        *,
        batch_id: typing.Optional[int] = None,
        fields: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TextPage:
        """
        This endpoint will enable the user to page through all of the texts for a particular text broadcast campaign

        Parameters
        ----------
        id : int
            An id of a text broadcast

        batch_id : typing.Optional[int]
            ~

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        limit : typing.Optional[int]
            To set the maximum number of records to return in a paged list response. The default is 100

        offset : typing.Optional[int]
            Offset to the start of a given page. The default is 0. Check [pagination](https://developers.callfire.com/docs.html#pagination) page for more information about pagination in CallFire API.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TextPage
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.texts.get_text_broadcast_texts(
            id=1000000,
        )
        """
        _response = self._raw_client.get_text_broadcast_texts(
            id, batch_id=batch_id, fields=fields, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    def toggle_text_broadcast_recipients_status(
        self,
        id: int,
        *,
        request: typing.Sequence[Recipient],
        enable: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        This operation lets the user to disable/enable undialed contacts in created broadcast

        Parameters
        ----------
        id : int
            An id of a text broadcast

        request : typing.Sequence[Recipient]

        enable : typing.Optional[bool]
            Flag which indicate what to do with texts (true will enable texts in DISABLED status and vice versa)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi, Recipient

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.texts.toggle_text_broadcast_recipients_status(
            id=1000000,
            request=[Recipient()],
        )
        """
        _response = self._raw_client.toggle_text_broadcast_recipients_status(
            id, request=request, enable=enable, request_options=request_options
        )
        return _response.data

    def get_text(
        self, id: int, *, fields: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> Text:
        """
        Returns a single Text instance for a given text id

        Parameters
        ----------
        id : int
            An id of a text

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Text
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.texts.get_text(
            id=1000000,
        )
        """
        _response = self._raw_client.get_text(id, fields=fields, request_options=request_options)
        return _response.data


class AsyncTextsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTextsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTextsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTextsClient
        """
        return self._raw_client

    async def find_texts(
        self,
        *,
        id: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,
        campaign_id: typing.Optional[int] = None,
        batch_id: typing.Optional[int] = None,
        from_number: typing.Optional[str] = None,
        to_number: typing.Optional[str] = None,
        label: typing.Optional[str] = None,
        states: typing.Optional[str] = None,
        results: typing.Optional[str] = None,
        inbound: typing.Optional[bool] = None,
        interval_begin: typing.Optional[int] = None,
        interval_end: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        fields: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TextPage:
        """
        Searches for texts sent or received by user. Use "campaignId=0" parameter to query for all texts sent through the POST /texts API. See [call states and results](https://developers.callfire.com/results-responses-errors.html)

        Parameters
        ----------
        id : typing.Optional[typing.Union[int, typing.Sequence[int]]]
            List of Text ids to search for, if ids specified other query params ignored

        campaign_id : typing.Optional[int]
            An id of a campaign, queries for texts inside a particular campaign. Specify null to list texts of all campaigns or 0 for a default campaign

        batch_id : typing.Optional[int]
            An Id of a contact batch, queries for texts which are used in the particular contact batch

        from_number : typing.Optional[str]
            A phone number in E.164 format (11-digit). Example: 12132000384, 67076

        to_number : typing.Optional[str]
            A phone number in E.164 format (11-digit). Example: 12132000384, 67076

        label : typing.Optional[str]
            A label of a text message

        states : typing.Optional[str]
            Expected text statuses in comma separated string, available values: READY, SELECTED, CALLBACK, FINISHED, DISABLED, DNC, DUP, INVALID, TIMEOUT, PERIOD_LIMIT. See [call states and results](https://developers.callfire.com/results-responses-errors.html)

        results : typing.Optional[str]
            Expected text results in comma separated string, available values: SENT, RECEIVED, DNT, TOO_BIG, INTERNAL_ERROR, CARRIER_ERROR, CARRIER_TEMP_ERROR, UNDIALED. See [call states and results](https://developers.callfire.com/results-responses-errors.html)

        inbound : typing.Optional[bool]
            Specify true for inbound or false for outbounds. Do not specify this parameter if you need to get both inbound and outbound texts listed in response

        interval_begin : typing.Optional[int]
            Start of the find time interval, formatted in unix time milliseconds. Example: 1473781817000

        interval_end : typing.Optional[int]
            End of the find time interval, formatted in unix time milliseconds. Example: 1473781817000

        limit : typing.Optional[int]
            To set the maximum number of records to return in a paged list response. The default is 100

        offset : typing.Optional[int]
            Offset to the start of a given page. The default is 0. Check [pagination](https://developers.callfire.com/docs.html#pagination) page for more information about pagination in CallFire API.

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TextPage
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.texts.find_texts()


        asyncio.run(main())
        """
        _response = await self._raw_client.find_texts(
            id=id,
            campaign_id=campaign_id,
            batch_id=batch_id,
            from_number=from_number,
            to_number=to_number,
            label=label,
            states=states,
            results=results,
            inbound=inbound,
            interval_begin=interval_begin,
            interval_end=interval_end,
            limit=limit,
            offset=offset,
            fields=fields,
            request_options=request_options,
        )
        return _response.data

    async def send_texts(
        self,
        *,
        request: typing.Sequence[TextRecipient],
        fields: typing.Optional[str] = None,
        campaign_id: typing.Optional[int] = None,
        default_message: typing.Optional[str] = None,
        strict_validation: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TextList:
        """
        Use the /texts API to send individual texts quickly. By default all texts are going out from CallFire's dedicated short code. Example: 67076, 818818 etc

        Parameters
        ----------
        request : typing.Sequence[TextRecipient]

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        campaign_id : typing.Optional[int]
            Specifies a campaignId to send texts through a previously created campaign

        default_message : typing.Optional[str]
            Text message can be overridden by TextRecipient.message field. If multiple recipients have the same text message to a different recipients it is better to specify a single default message and do not duplicate it in each recipient.

        strict_validation : typing.Optional[bool]
            Turns on strict validation for recipients

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TextList
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, TextRecipient

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.texts.send_texts(
                request=[TextRecipient()],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.send_texts(
            request=request,
            fields=fields,
            campaign_id=campaign_id,
            default_message=default_message,
            strict_validation=strict_validation,
            request_options=request_options,
        )
        return _response.data

    async def find_text_auto_replys(
        self,
        *,
        fields: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        number: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TextAutoReplyPage:
        """
        Find all text autoreplies created by user. Returns a paged list of TextAutoReply

        Parameters
        ----------
        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        limit : typing.Optional[int]
            To set the maximum number of records to return in a paged list response. The default is 100

        offset : typing.Optional[int]
            Offset to the start of a given page. The default is 0. Check [pagination](https://developers.callfire.com/docs.html#pagination) page for more information about pagination in CallFire API.

        number : typing.Optional[str]
            Phone number in E.164 format (11-digit) which contains a TextAutoReply. Example: 12132000384. If number is empty then operator returns all autoreplies configured for the user's account

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TextAutoReplyPage
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.texts.find_text_auto_replys()


        asyncio.run(main())
        """
        _response = await self._raw_client.find_text_auto_replys(
            fields=fields, limit=limit, offset=offset, number=number, request_options=request_options
        )
        return _response.data

    async def create_text_auto_reply(
        self,
        *,
        id: typing.Optional[int] = OMIT,
        keyword: typing.Optional[str] = OMIT,
        match: typing.Optional[str] = OMIT,
        message: typing.Optional[str] = OMIT,
        number: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResourceId:
        """
        CallFire gives you possibility to set up auto reply messages for your numbers and keywords. You can set a general auto reply for anyone who texts your number, keyword, and/or include a text to match, so that the auto reply would be sent only to those who text the matched text

        Parameters
        ----------
        id : typing.Optional[int]
            An id of a text auto reply

        keyword : typing.Optional[str]
            Setup autoreply for a given keyword

        match : typing.Optional[str]
            Text to match. If it is set then autoreply will be sent to a person who texted message with matched text. Case insensitive, if parameter is not specified then all texts will be matched

        message : typing.Optional[str]
            A text message to return as an auto reply

        number : typing.Optional[str]
            Setup autoreply for a given phone number, E.164 format (11-digit). Example: 12132000384

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResourceId
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.texts.create_text_auto_reply()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_text_auto_reply(
            id=id, keyword=keyword, match=match, message=message, number=number, request_options=request_options
        )
        return _response.data

    async def get_text_auto_reply(
        self, id: int, *, fields: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> TextAutoReply:
        """
        Returns a single TextAutoReply instance for a given text auto reply id

        Parameters
        ----------
        id : int
            An id of a text auto reply

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TextAutoReply
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.texts.get_text_auto_reply(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_text_auto_reply(id, fields=fields, request_options=request_options)
        return _response.data

    async def delete_text_auto_reply(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Deletes a text auto reply and removes the configuration. Can not delete a TextAutoReply which is currently active for a campaign

        Parameters
        ----------
        id : int
            An id of a text auto reply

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
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.texts.delete_text_auto_reply(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_text_auto_reply(id, request_options=request_options)
        return _response.data

    async def find_text_broadcasts(
        self,
        *,
        name: typing.Optional[str] = None,
        label: typing.Optional[str] = None,
        running: typing.Optional[bool] = None,
        scheduled: typing.Optional[bool] = None,
        interval_begin: typing.Optional[int] = None,
        interval_end: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        fields: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TextBroadcastPage:
        """
        Searches for all text broadcasts created by user. Can query on label, name, and the current running status of the campaign. Returns a paged list of text broadcasts

        Parameters
        ----------
        name : typing.Optional[str]
            A name of text broadcast

        label : typing.Optional[str]
            A label of a text broadcast

        running : typing.Optional[bool]
            Returns broadcasts only in running state.

        scheduled : typing.Optional[bool]
            Specify whether the campaigns should be scheduled or not

        interval_begin : typing.Optional[int]
            Start of the find time interval, formatted in unix time milliseconds. Example: 1473781817000 for Sat, 05 Jan 1985 14:03:37 GMT

        interval_end : typing.Optional[int]
            End of the find time interval, formatted in unix time milliseconds. Example: 1473781817000 for Sat, 05 Jan 1985 14:03:37 GMT

        limit : typing.Optional[int]
            To set the maximum number of records to return in a paged list response. The default is 100

        offset : typing.Optional[int]
            Offset to the start of a given page. The default is 0. Check [pagination](https://developers.callfire.com/docs.html#pagination) page for more information about pagination in CallFire API.

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TextBroadcastPage
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.texts.find_text_broadcasts()


        asyncio.run(main())
        """
        _response = await self._raw_client.find_text_broadcasts(
            name=name,
            label=label,
            running=running,
            scheduled=scheduled,
            interval_begin=interval_begin,
            interval_end=interval_end,
            limit=limit,
            offset=offset,
            fields=fields,
            request_options=request_options,
        )
        return _response.data

    async def create_text_broadcast(
        self,
        *,
        start: typing.Optional[bool] = None,
        strict_validation: typing.Optional[bool] = None,
        big_message_strategy: typing.Optional[TextBroadcastBigMessageStrategy] = OMIT,
        from_number: typing.Optional[str] = OMIT,
        id: typing.Optional[int] = OMIT,
        labels: typing.Optional[typing.Sequence[str]] = OMIT,
        last_modified: typing.Optional[int] = OMIT,
        local_time_restriction: typing.Optional[LocalTimeRestriction] = OMIT,
        max_active: typing.Optional[int] = OMIT,
        media: typing.Optional[typing.Sequence[Media]] = OMIT,
        message: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        recipients: typing.Optional[typing.Sequence[TextRecipient]] = OMIT,
        resume_next_day: typing.Optional[bool] = OMIT,
        schedules: typing.Optional[typing.Sequence[Schedule]] = OMIT,
        status: typing.Optional[TextBroadcastStatus] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResourceId:
        """
        Creates a text broadcast campaign using the Text Broadcast API. Send a TextBroadcast object in the message body to detail a text broadcast campaign. A campaign can be created without contacts and with bare minimum configuration, but contacts have to be added further on to use the campaign. It supports scheduling, retry logic, pattern-based messages.

        Parameters
        ----------
        start : typing.Optional[bool]
            If true then starts the campaign immediately (not required).

        strict_validation : typing.Optional[bool]
            Turns on strict validation for recipients. System will reply with BAD_REQUEST(400) if strictValidation = true and one of numbers didn't pass validation

        big_message_strategy : typing.Optional[TextBroadcastBigMessageStrategy]
            If message length exceeds 160 characters, multiple messages will be sent, SEND_MULTIPLE strategy is chosen by default. Available values: SEND_MULTIPLE - send text as multiple messages, DO_NOT_SEND - do not send text if it exceeds 160 characters, TRIM - trims text message to 160 characters

        from_number : typing.Optional[str]
            A phone number in E.164 format (11-digit) or short code. Example: 12132000384, 67076, etc

        id : typing.Optional[int]
            A unique id of a broadcast

        labels : typing.Optional[typing.Sequence[str]]
            A labels of a broadcast

        last_modified : typing.Optional[int]
            A time when the given resource was updated, formatted in unix time milliseconds (read only). Example: 1473781817000

        local_time_restriction : typing.Optional[LocalTimeRestriction]

        max_active : typing.Optional[int]
            A maximum number of texts that CallFire dials at once

        media : typing.Optional[typing.Sequence[Media]]
            ~

        message : typing.Optional[str]
            A text message

        name : typing.Optional[str]
            A name of a broadcast

        recipients : typing.Optional[typing.Sequence[TextRecipient]]
            Recipients of a text campaign, can be an existing contacts or a new one

        resume_next_day : typing.Optional[bool]
            ~

        schedules : typing.Optional[typing.Sequence[Schedule]]
            ~

        status : typing.Optional[TextBroadcastStatus]
            A status of a broadcast. SETUP - campaign isn't configured yet; START_PENDING - waiting for contact batch population; RUNNING - campaign is running; STOPPED - campaign is stopped; FINISHED - campaign is finished; ARCHIVED - campaign was archived

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResourceId
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.texts.create_text_broadcast()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_text_broadcast(
            start=start,
            strict_validation=strict_validation,
            big_message_strategy=big_message_strategy,
            from_number=from_number,
            id=id,
            labels=labels,
            last_modified=last_modified,
            local_time_restriction=local_time_restriction,
            max_active=max_active,
            media=media,
            message=message,
            name=name,
            recipients=recipients,
            resume_next_day=resume_next_day,
            schedules=schedules,
            status=status,
            request_options=request_options,
        )
        return _response.data

    async def get_text_broadcast(
        self, id: int, *, fields: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> TextBroadcast:
        """
        Returns a single TextBroadcast instance for a given text broadcast id

        Parameters
        ----------
        id : int
            An id of a text broadcast

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TextBroadcast
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.texts.get_text_broadcast(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_text_broadcast(id, fields=fields, request_options=request_options)
        return _response.data

    async def update_text_broadcast(
        self,
        id_: int,
        *,
        strict_validation: typing.Optional[bool] = None,
        big_message_strategy: typing.Optional[TextBroadcastBigMessageStrategy] = OMIT,
        from_number: typing.Optional[str] = OMIT,
        id: typing.Optional[int] = OMIT,
        labels: typing.Optional[typing.Sequence[str]] = OMIT,
        last_modified: typing.Optional[int] = OMIT,
        local_time_restriction: typing.Optional[LocalTimeRestriction] = OMIT,
        max_active: typing.Optional[int] = OMIT,
        media: typing.Optional[typing.Sequence[Media]] = OMIT,
        message: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        recipients: typing.Optional[typing.Sequence[TextRecipient]] = OMIT,
        resume_next_day: typing.Optional[bool] = OMIT,
        schedules: typing.Optional[typing.Sequence[Schedule]] = OMIT,
        status: typing.Optional[TextBroadcastStatus] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TextBroadcastCreateResponse:
        """
        Allows modifying the configuration of existing text broadcast campaign. See TextBroadcast for more information on what can/can't be updated on this API

        Parameters
        ----------
        id_ : int
            An id of a text broadcast

        strict_validation : typing.Optional[bool]
            Turns on strict validation for recipients. System will reply with BAD_REQUEST(400) if strictValidation = true and one of numbers didn't pass validation

        big_message_strategy : typing.Optional[TextBroadcastBigMessageStrategy]
            If message length exceeds 160 characters, multiple messages will be sent, SEND_MULTIPLE strategy is chosen by default. Available values: SEND_MULTIPLE - send text as multiple messages, DO_NOT_SEND - do not send text if it exceeds 160 characters, TRIM - trims text message to 160 characters

        from_number : typing.Optional[str]
            A phone number in E.164 format (11-digit) or short code. Example: 12132000384, 67076, etc

        id : typing.Optional[int]
            A unique id of a broadcast

        labels : typing.Optional[typing.Sequence[str]]
            A labels of a broadcast

        last_modified : typing.Optional[int]
            A time when the given resource was updated, formatted in unix time milliseconds (read only). Example: 1473781817000

        local_time_restriction : typing.Optional[LocalTimeRestriction]

        max_active : typing.Optional[int]
            A maximum number of texts that CallFire dials at once

        media : typing.Optional[typing.Sequence[Media]]
            ~

        message : typing.Optional[str]
            A text message

        name : typing.Optional[str]
            A name of a broadcast

        recipients : typing.Optional[typing.Sequence[TextRecipient]]
            Recipients of a text campaign, can be an existing contacts or a new one

        resume_next_day : typing.Optional[bool]
            ~

        schedules : typing.Optional[typing.Sequence[Schedule]]
            ~

        status : typing.Optional[TextBroadcastStatus]
            A status of a broadcast. SETUP - campaign isn't configured yet; START_PENDING - waiting for contact batch population; RUNNING - campaign is running; STOPPED - campaign is stopped; FINISHED - campaign is finished; ARCHIVED - campaign was archived

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TextBroadcastCreateResponse
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.texts.update_text_broadcast(
                id_=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_text_broadcast(
            id_,
            strict_validation=strict_validation,
            big_message_strategy=big_message_strategy,
            from_number=from_number,
            id=id,
            labels=labels,
            last_modified=last_modified,
            local_time_restriction=local_time_restriction,
            max_active=max_active,
            media=media,
            message=message,
            name=name,
            recipients=recipients,
            resume_next_day=resume_next_day,
            schedules=schedules,
            status=status,
            request_options=request_options,
        )
        return _response.data

    async def archive_text_broadcast(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Archives a text broadcast (and hides it in the search results)

        Parameters
        ----------
        id : int
            An id of a text broadcast to archive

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
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.texts.archive_text_broadcast(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.archive_text_broadcast(id, request_options=request_options)
        return _response.data

    async def get_text_broadcast_batches(
        self,
        id: int,
        *,
        fields: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BatchPage:
        """
        This endpoint will enable the user to page through all of the batches for a particular text broadcast campaign

        Parameters
        ----------
        id : int
            An id of a text broadcast

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        limit : typing.Optional[int]
            To set the maximum number of records to return in a paged list response. The default is 100

        offset : typing.Optional[int]
            Offset to the start of a given page. The default is 0. Check [pagination](https://developers.callfire.com/docs.html#pagination) page for more information about pagination in CallFire API.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BatchPage
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.texts.get_text_broadcast_batches(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_text_broadcast_batches(
            id, fields=fields, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    async def add_text_broadcast_batch(
        self,
        id: int,
        *,
        strict_validation: typing.Optional[bool] = None,
        contact_list_id: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        recipients: typing.Optional[typing.Sequence[Recipient]] = OMIT,
        scrub_duplicates: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResourceId:
        """
        Allows adding an extra batches to an already created text broadcast campaign. The batches which being  added pass the CallFire validation process (unlike in the recipients version of this API). That is why using of a scrubDuplicates flag remove duplicates from your batch. Batches may be added as a contact list id, a list of contact ids, or a list of numbers

        Parameters
        ----------
        id : int
            An id of a text broadcast

        strict_validation : typing.Optional[bool]
            Turns on strict validation for recipients. System will reply with BAD_REQUEST(400) if strictValidation = true and one of numbers didn't pass validation

        contact_list_id : typing.Optional[int]
            An id of existing contact list

        name : typing.Optional[str]
            A name of batch

        recipients : typing.Optional[typing.Sequence[Recipient]]
            A list of Recipient objects. For each recipient you can set its phone number or existing contact id to use contact which already exists in account

        scrub_duplicates : typing.Optional[bool]
            Removes duplicate recipients from batch if true

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResourceId
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.texts.add_text_broadcast_batch(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_text_broadcast_batch(
            id,
            strict_validation=strict_validation,
            contact_list_id=contact_list_id,
            name=name,
            recipients=recipients,
            scrub_duplicates=scrub_duplicates,
            request_options=request_options,
        )
        return _response.data

    async def add_text_broadcast_recipients(
        self,
        id: int,
        *,
        request: typing.Sequence[TextRecipient],
        fields: typing.Optional[str] = None,
        strict_validation: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TextList:
        """
        Use this API to add recipients to a text broadcast which is already created. Post a list of Recipient objects to be immediately added to the text broadcast campaign. These contacts will not go through validation process, and will be acted upon as they are added. Recipients may be added as a list of contact ids, or list of numbers

        Parameters
        ----------
        id : int
            An id of a text broadcast

        request : typing.Sequence[TextRecipient]

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        strict_validation : typing.Optional[bool]
            Turns on strict validation for recipients. System will reply with BAD_REQUEST(400) if strictValidation = true and one of numbers didn't pass validation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TextList
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, TextRecipient

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.texts.add_text_broadcast_recipients(
                id=1000000,
                request=[TextRecipient()],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_text_broadcast_recipients(
            id, request=request, fields=fields, strict_validation=strict_validation, request_options=request_options
        )
        return _response.data

    async def start_text_broadcast(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Starts a text broadcast

        Parameters
        ----------
        id : int
            An id of a text broadcast to start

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
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.texts.start_text_broadcast(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.start_text_broadcast(id, request_options=request_options)
        return _response.data

    async def get_text_broadcast_stats(
        self,
        id: int,
        *,
        fields: typing.Optional[str] = None,
        begin: typing.Optional[int] = None,
        end: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TextBroadcastStatsDto:
        """
        Returns the broadcast statistics. Example: total number of the sent/received actions, total cost, number of remaining outbound actions, error count, etc

        Parameters
        ----------
        id : int
            An id of a text broadcast

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        begin : typing.Optional[int]
            Start of a search find time interval, formatted in unix time milliseconds. Example: 1473781817000 for Sat, 05 Jan 1985 14:03:37 GMT

        end : typing.Optional[int]
            End of a search time interval, formatted in unix time milliseconds. Example: 1473781817000 for Sat, 05 Jan 1985 14:03:37 GMT

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TextBroadcastStatsDto
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.texts.get_text_broadcast_stats(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_text_broadcast_stats(
            id, fields=fields, begin=begin, end=end, request_options=request_options
        )
        return _response.data

    async def stop_text_broadcast(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Stops a text broadcast

        Parameters
        ----------
        id : int
            An Id of a text broadcast. To stop the broadcast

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
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.texts.stop_text_broadcast(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.stop_text_broadcast(id, request_options=request_options)
        return _response.data

    async def get_text_broadcast_texts(
        self,
        id: int,
        *,
        batch_id: typing.Optional[int] = None,
        fields: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TextPage:
        """
        This endpoint will enable the user to page through all of the texts for a particular text broadcast campaign

        Parameters
        ----------
        id : int
            An id of a text broadcast

        batch_id : typing.Optional[int]
            ~

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        limit : typing.Optional[int]
            To set the maximum number of records to return in a paged list response. The default is 100

        offset : typing.Optional[int]
            Offset to the start of a given page. The default is 0. Check [pagination](https://developers.callfire.com/docs.html#pagination) page for more information about pagination in CallFire API.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TextPage
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.texts.get_text_broadcast_texts(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_text_broadcast_texts(
            id, batch_id=batch_id, fields=fields, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    async def toggle_text_broadcast_recipients_status(
        self,
        id: int,
        *,
        request: typing.Sequence[Recipient],
        enable: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        This operation lets the user to disable/enable undialed contacts in created broadcast

        Parameters
        ----------
        id : int
            An id of a text broadcast

        request : typing.Sequence[Recipient]

        enable : typing.Optional[bool]
            Flag which indicate what to do with texts (true will enable texts in DISABLED status and vice versa)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, Recipient

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.texts.toggle_text_broadcast_recipients_status(
                id=1000000,
                request=[Recipient()],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.toggle_text_broadcast_recipients_status(
            id, request=request, enable=enable, request_options=request_options
        )
        return _response.data

    async def get_text(
        self, id: int, *, fields: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> Text:
        """
        Returns a single Text instance for a given text id

        Parameters
        ----------
        id : int
            An id of a text

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Text
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.texts.get_text(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_text(id, fields=fields, request_options=request_options)
        return _response.data

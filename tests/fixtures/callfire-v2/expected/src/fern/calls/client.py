

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.batch_page import BatchPage
from ..types.call import Call
from ..types.call_broadcast import CallBroadcast
from ..types.call_broadcast_answering_machine_config import CallBroadcastAnsweringMachineConfig
from ..types.call_broadcast_page import CallBroadcastPage
from ..types.call_broadcast_sounds import CallBroadcastSounds
from ..types.call_broadcast_stats import CallBroadcastStats
from ..types.call_broadcast_status import CallBroadcastStatus
from ..types.call_list import CallList
from ..types.call_page import CallPage
from ..types.call_recipient import CallRecipient
from ..types.call_recording import CallRecording
from ..types.call_recording_list import CallRecordingList
from ..types.input_stream import InputStream
from ..types.local_time_restriction import LocalTimeRestriction
from ..types.recipient import Recipient
from ..types.resource_id import ResourceId
from ..types.retry_config import RetryConfig
from ..types.schedule import Schedule
from .raw_client import AsyncRawCallsClient, RawCallsClient
from .types.send_calls_request_default_voice import SendCallsRequestDefaultVoice


OMIT = typing.cast(typing.Any, ...)


class CallsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCallsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCallsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCallsClient
        """
        return self._raw_client

    def find_calls(
        self,
        *,
        fields: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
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
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CallPage:
        """
        To search for all calls sent or received by the user. Use "id=0" for the campaignId parameter to query for all calls sent through the POST /calls API. See [call states and results](https://developers.callfire.com/results-responses-errors.html)

        Parameters
        ----------
        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        limit : typing.Optional[int]
            To set the maximum number of records to return in a paged list response. The default is 100

        offset : typing.Optional[int]
            Offset to the start of a given page. The default is 0. Check [pagination](https://developers.callfire.com/docs.html#pagination) page for more information about pagination in CallFire API.

        id : typing.Optional[typing.Union[int, typing.Sequence[int]]]
            Lists the Call ids to search for. If calls ids are specified then other query parameters can be ignored

        campaign_id : typing.Optional[int]
            An id of a campaign, queries for calls included to a particular campaign. Specify null for all campaigns and 0 for default campaign

        batch_id : typing.Optional[int]
            An id of a contact batch, queries for calls of a particular contact batch

        from_number : typing.Optional[str]
            Phone number in E.164 format (11-digit) that call was from. Example: 12132000384

        to_number : typing.Optional[str]
            Phone number in E.164 format (11-digit) that call was sent to. Example: 12132000384

        label : typing.Optional[str]
            A label for a specific call

        states : typing.Optional[str]
            Searches for all calls which correspond to statuses listed in a comma separated string. Available values: READY, SELECTED, CALLBACK, FINISHED, DISABLED, DNC, DUP, INVALID, TIMEOUT, PERIOD_LIMIT. See [call states and results](https://developers.callfire.com/results-responses-errors.html)

        results : typing.Optional[str]
            Searches for all calls with statuses listed in a comma separated string. Available values: SENT, RECEIVED, DNT, TOO_BIG, INTERNAL_ERROR, CARRIER_ERROR, CARRIER_TEMP_ERROR, UNDIALED. See [call states and results](https://developers.callfire.com/results-responses-errors.html)

        inbound : typing.Optional[bool]
            Filters inbound calls for "true" value and outbound calls for "false" value

        interval_begin : typing.Optional[int]
            Start of the find time interval, formatted in unix time milliseconds. Example: 1473781817000 for Sat, 05 Jan 1985 14:03:37 GMT

        interval_end : typing.Optional[int]
            End of the find time interval, formatted in unix time milliseconds. Example: 1473781817000 for Sat, 05 Jan 1985 14:03:37 GMT

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CallPage
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.calls.find_calls()
        """
        _response = self._raw_client.find_calls(
            fields=fields,
            limit=limit,
            offset=offset,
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
            request_options=request_options,
        )
        return _response.data

    def send_calls(
        self,
        *,
        request: typing.Sequence[CallRecipient],
        fields: typing.Optional[str] = None,
        campaign_id: typing.Optional[int] = None,
        default_live_message: typing.Optional[str] = None,
        default_machine_message: typing.Optional[str] = None,
        default_live_message_sound_id: typing.Optional[int] = None,
        default_machine_message_sound_id: typing.Optional[int] = None,
        default_voice: typing.Optional[SendCallsRequestDefaultVoice] = None,
        strict_validation: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CallList:
        """
        Use the /calls API to send individual calls quickly. A verified Caller ID and sufficient credits are required to make a call. CallRecipient represents a single recipient identified by phone number or contact id in CallFire system. You can attach user-defined attributes to a Call action via CallRecipient.attributes property, attributes are available in Call action response

        Parameters
        ----------
        request : typing.Sequence[CallRecipient]

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        campaign_id : typing.Optional[int]
            Specifies a campaignId to send calls quickly on a previously created campaign

        default_live_message : typing.Optional[str]
            Text to be turned into a sound, this text will be played when the phone is answered. Parameter can be overridden for any particular CallRecipient

        default_machine_message : typing.Optional[str]
            Text to be turned into a sound, this text will be played when answering machine is detected. Parameter can be overridden for any particular CallRecipient

        default_live_message_sound_id : typing.Optional[int]
            Id of sound file to play if phone is answered. Parameter can be overridden for any particular CallRecipient

        default_machine_message_sound_id : typing.Optional[int]
            An id of a sound file to play if answering machine is detected. Parameter can be overridden for any particular CallRecipient

        default_voice : typing.Optional[SendCallsRequestDefaultVoice]
            The voice set by default for all text-to-speech messages defined in CallRecipient objects or as default *Message properties

        strict_validation : typing.Optional[bool]
            Turns on strict validation for recipients. System will reply with BAD_REQUEST(400) if strictValidation = true and one of numbers didn't pass validation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CallList
            successful operation

        Examples
        --------
        from fern import CallRecipient, FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.calls.send_calls(
            request=[CallRecipient()],
        )
        """
        _response = self._raw_client.send_calls(
            request=request,
            fields=fields,
            campaign_id=campaign_id,
            default_live_message=default_live_message,
            default_machine_message=default_machine_message,
            default_live_message_sound_id=default_live_message_sound_id,
            default_machine_message_sound_id=default_machine_message_sound_id,
            default_voice=default_voice,
            strict_validation=strict_validation,
            request_options=request_options,
        )
        return _response.data

    def find_call_broadcasts(
        self,
        *,
        fields: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        label: typing.Optional[str] = None,
        name: typing.Optional[str] = None,
        running: typing.Optional[bool] = None,
        scheduled: typing.Optional[bool] = None,
        interval_begin: typing.Optional[int] = None,
        interval_end: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CallBroadcastPage:
        """
        Searches for all voice broadcasts created by user. Can query on label, name, and the current running status of the campaign. Returns a paged list of voice broadcasts

        Parameters
        ----------
        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        limit : typing.Optional[int]
            To set the maximum number of records to return in a paged list response. The default is 100

        offset : typing.Optional[int]
            Offset to the start of a given page. The default is 0. Check [pagination](https://developers.callfire.com/docs.html#pagination) page for more information about pagination in CallFire API.

        label : typing.Optional[str]
            A label of a voice broadcast

        name : typing.Optional[str]
            A name of voice broadcast

        running : typing.Optional[bool]
            Specify whether the campaigns should be running or not

        scheduled : typing.Optional[bool]
            Specify whether the campaigns should be scheduled or not

        interval_begin : typing.Optional[int]
            Start of the find time interval, formatted in unix time milliseconds. Example: 1473781817000 for Sat, 05 Jan 1985 14:03:37 GMT

        interval_end : typing.Optional[int]
            End of the find time interval, formatted in unix time milliseconds. Example: 1473781817000 for Sat, 05 Jan 1985 14:03:37 GMT

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CallBroadcastPage
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.calls.find_call_broadcasts()
        """
        _response = self._raw_client.find_call_broadcasts(
            fields=fields,
            limit=limit,
            offset=offset,
            label=label,
            name=name,
            running=running,
            scheduled=scheduled,
            interval_begin=interval_begin,
            interval_end=interval_end,
            request_options=request_options,
        )
        return _response.data

    def create_call_broadcast(
        self,
        *,
        start: typing.Optional[bool] = None,
        strict_validation: typing.Optional[bool] = None,
        answering_machine_config: typing.Optional[CallBroadcastAnsweringMachineConfig] = OMIT,
        dialplan_xml: typing.Optional[str] = OMIT,
        from_number: typing.Optional[str] = OMIT,
        id: typing.Optional[int] = OMIT,
        labels: typing.Optional[typing.Sequence[str]] = OMIT,
        last_modified: typing.Optional[int] = OMIT,
        local_time_restriction: typing.Optional[LocalTimeRestriction] = OMIT,
        max_active: typing.Optional[int] = OMIT,
        max_active_transfers: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        recipients: typing.Optional[typing.Sequence[Recipient]] = OMIT,
        resume_next_day: typing.Optional[bool] = OMIT,
        retry_config: typing.Optional[RetryConfig] = OMIT,
        schedules: typing.Optional[typing.Sequence[Schedule]] = OMIT,
        sounds: typing.Optional[CallBroadcastSounds] = OMIT,
        status: typing.Optional[CallBroadcastStatus] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResourceId:
        """
        Creates a call broadcast campaign using the Call Broadcast API. Send a CallBroadcast in the message body to add details in a voice broadcast campaign. The campaign can be created without contacts and bare minimum configuration, but contacts will have to be added further on to use the campaign

        Parameters
        ----------
        start : typing.Optional[bool]
            Specify whether to immediately start this campaign (not required)

        strict_validation : typing.Optional[bool]
            Turns on strict validation for recipients. System will reply with BAD_REQUEST(400) if strictValidation = true and one of numbers didn't pass validation

        answering_machine_config : typing.Optional[CallBroadcastAnsweringMachineConfig]
            Specifies which action should be taken if answering machine was detected, default value: AM_AND_LIVE. Available values: AM_ONLY - run AMD (Answering Machine Detection), hang up if LA (Live Answer); AM_AND_LIVE - run AMD, play separate live vs. machine sound; LIVE_WITH_AMD, run AMD, hang up if machine answers; LIVE_IMMEDIATE - no AMD, play live sound immediately

        dialplan_xml : typing.Optional[str]
            IVR xml is a document which describes the dialplan to setup the IVR broadcast

        from_number : typing.Optional[str]
            Phone number in E.164 format (11-digit) or short code for text. Example: 12132000384, 67076

        id : typing.Optional[int]
            A unique id of broadcast (readonly)

        labels : typing.Optional[typing.Sequence[str]]
            Labels of a broadcast

        last_modified : typing.Optional[int]
            The time when a given resource was updated, formatted in unix time milliseconds (read only). Example: 1473781817000 for Sat, 05 Jan 1985 14:03:37 GMT

        local_time_restriction : typing.Optional[LocalTimeRestriction]

        max_active : typing.Optional[int]
            Sets a maximum number of calls to be dialed by CallFire at once

        max_active_transfers : typing.Optional[int]
            A maximum number of active transfers

        name : typing.Optional[str]
            A name of a broadcast

        recipients : typing.Optional[typing.Sequence[Recipient]]
            Recipients of a call broadcast, can be either existing contacts or a new ones

        resume_next_day : typing.Optional[bool]
            If true resumes the unfinished campaign to the next day

        retry_config : typing.Optional[RetryConfig]

        schedules : typing.Optional[typing.Sequence[Schedule]]
            A list of schedule objects which specifies a range of time when broadcast should be started and stopped. Supports the scheduling per day of week

        sounds : typing.Optional[CallBroadcastSounds]

        status : typing.Optional[CallBroadcastStatus]
            A status of a broadcast (read only). SETUP - campaign isn't configured yet; START_PENDING - waiting for contact batch population; RUNNING - campaign is running; STOPPED - campaign is stopped; FINISHED - campaign is finished; ARCHIVED - campaign was archived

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
        client.calls.create_call_broadcast()
        """
        _response = self._raw_client.create_call_broadcast(
            start=start,
            strict_validation=strict_validation,
            answering_machine_config=answering_machine_config,
            dialplan_xml=dialplan_xml,
            from_number=from_number,
            id=id,
            labels=labels,
            last_modified=last_modified,
            local_time_restriction=local_time_restriction,
            max_active=max_active,
            max_active_transfers=max_active_transfers,
            name=name,
            recipients=recipients,
            resume_next_day=resume_next_day,
            retry_config=retry_config,
            schedules=schedules,
            sounds=sounds,
            status=status,
            request_options=request_options,
        )
        return _response.data

    def get_call_broadcast(
        self, id: int, *, fields: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> CallBroadcast:
        """
        Returns a single CallBroadcast instance for a given call broadcast campaign id

        Parameters
        ----------
        id : int
            An id of a CallBroadcast

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CallBroadcast
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.calls.get_call_broadcast(
            id=1000000,
        )
        """
        _response = self._raw_client.get_call_broadcast(id, fields=fields, request_options=request_options)
        return _response.data

    def update_call_broadcast(
        self,
        id_: int,
        *,
        strict_validation: typing.Optional[bool] = None,
        answering_machine_config: typing.Optional[CallBroadcastAnsweringMachineConfig] = OMIT,
        dialplan_xml: typing.Optional[str] = OMIT,
        from_number: typing.Optional[str] = OMIT,
        id: typing.Optional[int] = OMIT,
        labels: typing.Optional[typing.Sequence[str]] = OMIT,
        last_modified: typing.Optional[int] = OMIT,
        local_time_restriction: typing.Optional[LocalTimeRestriction] = OMIT,
        max_active: typing.Optional[int] = OMIT,
        max_active_transfers: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        recipients: typing.Optional[typing.Sequence[Recipient]] = OMIT,
        resume_next_day: typing.Optional[bool] = OMIT,
        retry_config: typing.Optional[RetryConfig] = OMIT,
        schedules: typing.Optional[typing.Sequence[Schedule]] = OMIT,
        sounds: typing.Optional[CallBroadcastSounds] = OMIT,
        status: typing.Optional[CallBroadcastStatus] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        This operation lets the user modify the configuration of a voice broadcast campaign after call broadcast campaign is created. See CallBroadcast for more information on what can/can't be updated on this API

        Parameters
        ----------
        id_ : int
            An id of a voice broadcast

        strict_validation : typing.Optional[bool]
            Turns on strict validation for recipients. System will reply with BAD_REQUEST(400) if strictValidation = true and one of numbers didn't pass validation

        answering_machine_config : typing.Optional[CallBroadcastAnsweringMachineConfig]
            Specifies which action should be taken if answering machine was detected, default value: AM_AND_LIVE. Available values: AM_ONLY - run AMD (Answering Machine Detection), hang up if LA (Live Answer); AM_AND_LIVE - run AMD, play separate live vs. machine sound; LIVE_WITH_AMD, run AMD, hang up if machine answers; LIVE_IMMEDIATE - no AMD, play live sound immediately

        dialplan_xml : typing.Optional[str]
            IVR xml is a document which describes the dialplan to setup the IVR broadcast

        from_number : typing.Optional[str]
            Phone number in E.164 format (11-digit) or short code for text. Example: 12132000384, 67076

        id : typing.Optional[int]
            A unique id of broadcast (readonly)

        labels : typing.Optional[typing.Sequence[str]]
            Labels of a broadcast

        last_modified : typing.Optional[int]
            The time when a given resource was updated, formatted in unix time milliseconds (read only). Example: 1473781817000 for Sat, 05 Jan 1985 14:03:37 GMT

        local_time_restriction : typing.Optional[LocalTimeRestriction]

        max_active : typing.Optional[int]
            Sets a maximum number of calls to be dialed by CallFire at once

        max_active_transfers : typing.Optional[int]
            A maximum number of active transfers

        name : typing.Optional[str]
            A name of a broadcast

        recipients : typing.Optional[typing.Sequence[Recipient]]
            Recipients of a call broadcast, can be either existing contacts or a new ones

        resume_next_day : typing.Optional[bool]
            If true resumes the unfinished campaign to the next day

        retry_config : typing.Optional[RetryConfig]

        schedules : typing.Optional[typing.Sequence[Schedule]]
            A list of schedule objects which specifies a range of time when broadcast should be started and stopped. Supports the scheduling per day of week

        sounds : typing.Optional[CallBroadcastSounds]

        status : typing.Optional[CallBroadcastStatus]
            A status of a broadcast (read only). SETUP - campaign isn't configured yet; START_PENDING - waiting for contact batch population; RUNNING - campaign is running; STOPPED - campaign is stopped; FINISHED - campaign is finished; ARCHIVED - campaign was archived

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
        client.calls.update_call_broadcast(
            id_=1000000,
        )
        """
        _response = self._raw_client.update_call_broadcast(
            id_,
            strict_validation=strict_validation,
            answering_machine_config=answering_machine_config,
            dialplan_xml=dialplan_xml,
            from_number=from_number,
            id=id,
            labels=labels,
            last_modified=last_modified,
            local_time_restriction=local_time_restriction,
            max_active=max_active,
            max_active_transfers=max_active_transfers,
            name=name,
            recipients=recipients,
            resume_next_day=resume_next_day,
            retry_config=retry_config,
            schedules=schedules,
            sounds=sounds,
            status=status,
            request_options=request_options,
        )
        return _response.data

    def archive_voice_broadcast(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Archives a voice broadcast (voice broadcast will be hidden in search results)

        Parameters
        ----------
        id : int
            An id of a voice broadcast to archive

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
        client.calls.archive_voice_broadcast(
            id=1000000,
        )
        """
        _response = self._raw_client.archive_voice_broadcast(id, request_options=request_options)
        return _response.data

    def get_call_broadcast_batches(
        self,
        id: int,
        *,
        fields: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BatchPage:
        """
        This endpoint will enable the user to page through all of the batches for a particular voice broadcast campaign

        Parameters
        ----------
        id : int
            An id of a call broadcast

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
        client.calls.get_call_broadcast_batches(
            id=1000000,
        )
        """
        _response = self._raw_client.get_call_broadcast_batches(
            id, fields=fields, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    def add_call_broadcast_batch(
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
        The 'add batch' API allows user to add additional batches to an already created voice broadcast campaign. The added batch will go through the CallFire validation process, unlike in the recipients version of this API. That is why you can use the scrubDuplicates flag to remove duplicates from your batch. Batches may be added as a contact list id, a list of contact ids, or a list of numbers

        Parameters
        ----------
        id : int
            An id of a call broadcast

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
        client.calls.add_call_broadcast_batch(
            id=1000000,
        )
        """
        _response = self._raw_client.add_call_broadcast_batch(
            id,
            strict_validation=strict_validation,
            contact_list_id=contact_list_id,
            name=name,
            recipients=recipients,
            scrub_duplicates=scrub_duplicates,
            request_options=request_options,
        )
        return _response.data

    def get_call_broadcast_calls(
        self,
        id: int,
        *,
        batch_id: typing.Optional[int] = None,
        fields: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CallPage:
        """
        This endpoint will enable the user to page through all calls for a particular call broadcast campaign

        Parameters
        ----------
        id : int
            An Id of a call broadcast

        batch_id : typing.Optional[int]
            An id of a particular batch associated with broadcast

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
        CallPage
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.calls.get_call_broadcast_calls(
            id=1000000,
        )
        """
        _response = self._raw_client.get_call_broadcast_calls(
            id, batch_id=batch_id, fields=fields, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    def add_call_broadcast_recipients(
        self,
        id: int,
        *,
        request: typing.Sequence[Recipient],
        fields: typing.Optional[str] = None,
        strict_validation: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CallList:
        """
        Use this API to add the recipients to an existing voice broadcast. Post a list of Recipient objects to be added to the voice broadcast campaign. These contacts will not go through validation process, and will be acted upon as they are added. Recipients may be added as a list of contact ids, or list of numbers

        Parameters
        ----------
        id : int
            An id of a call broadcast

        request : typing.Sequence[Recipient]

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        strict_validation : typing.Optional[bool]
            Turns on strict validation for recipients. System will reply with BAD_REQUEST(400) if strictValidation = true and one of numbers didn't pass validation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CallList
            successful operation

        Examples
        --------
        from fern import FernApi, Recipient

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.calls.add_call_broadcast_recipients(
            id=1000000,
            request=[Recipient()],
        )
        """
        _response = self._raw_client.add_call_broadcast_recipients(
            id, request=request, fields=fields, strict_validation=strict_validation, request_options=request_options
        )
        return _response.data

    def start_voice_broadcast(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Start a voice broadcast

        Parameters
        ----------
        id : int
            An id of voice broadcast to start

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
        client.calls.start_voice_broadcast(
            id=1000000,
        )
        """
        _response = self._raw_client.start_voice_broadcast(id, request_options=request_options)
        return _response.data

    def get_call_broadcast_stats(
        self,
        id: int,
        *,
        fields: typing.Optional[str] = None,
        begin: typing.Optional[int] = None,
        end: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CallBroadcastStats:
        """
        Returns broadcast statistics like total number of sent/received actions, total cost, number of remaining outbound actions, error count, etc

        Parameters
        ----------
        id : int
            An id of a call broadcast

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        begin : typing.Optional[int]
            Start of the search time interval, formatted in unix time milliseconds. Example: 1473781817000 for Sat, 05 Jan 1985 14:03:37 GMT

        end : typing.Optional[int]
            End of the search time interval, formatted in unix time milliseconds. Example: 1473781817000 for Sat, 05 Jan 1985 14:03:37 GMT

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CallBroadcastStats
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.calls.get_call_broadcast_stats(
            id=1000000,
        )
        """
        _response = self._raw_client.get_call_broadcast_stats(
            id, fields=fields, begin=begin, end=end, request_options=request_options
        )
        return _response.data

    def stop_voice_broadcast(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Stop a voice broadcast

        Parameters
        ----------
        id : int
            An id of voice broadcast to stop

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
        client.calls.stop_voice_broadcast(
            id=1000000,
        )
        """
        _response = self._raw_client.stop_voice_broadcast(id, request_options=request_options)
        return _response.data

    def toggle_call_broadcast_recipients_status(
        self,
        id: int,
        *,
        request: typing.Sequence[Recipient],
        enable: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        This operation lets the user to disable/enable undialed recipients in created broadcast

        Parameters
        ----------
        id : int
            An id of a voice broadcast

        request : typing.Sequence[Recipient]

        enable : typing.Optional[bool]
            Flag which indicate what to do with calls (true will enable call in DISABLED status and vice versa)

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
        client.calls.toggle_call_broadcast_recipients_status(
            id=1000000,
            request=[Recipient()],
        )
        """
        _response = self._raw_client.toggle_call_broadcast_recipients_status(
            id, request=request, enable=enable, request_options=request_options
        )
        return _response.data

    def get_call_recording(
        self, id: int, *, fields: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> CallRecording:
        """
        Returns metadata of recording of a particular call. Metadata contains a link to a MP3 recording

        Parameters
        ----------
        id : int
            ~

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CallRecording
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.calls.get_call_recording(
            id=1000000,
        )
        """
        _response = self._raw_client.get_call_recording(id, fields=fields, request_options=request_options)
        return _response.data

    def get_call_recording_mp3(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> InputStream:
        """
        Returns an MP3 recording of particular call, response contains binary data, content type is 'audio/mpeg'

        Parameters
        ----------
        id : int
            An id of a call

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InputStream
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.calls.get_call_recording_mp3(
            id=1000000,
        )
        """
        _response = self._raw_client.get_call_recording_mp3(id, request_options=request_options)
        return _response.data

    def get_call(
        self, id: int, *, fields: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> Call:
        """
        Returns a single Call instance for a given call id.

        Parameters
        ----------
        id : int
            An id of a call

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Call
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.calls.get_call(
            id=1000000,
        )
        """
        _response = self._raw_client.get_call(id, fields=fields, request_options=request_options)
        return _response.data

    def get_call_recordings(
        self, id: int, *, fields: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> CallRecordingList:
        """
        Returns a list of recordings metadata of particular call. Metadata contains link to a MP3 recording

        Parameters
        ----------
        id : int
            An id of a call

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CallRecordingList
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.calls.get_call_recordings(
            id=1000000,
        )
        """
        _response = self._raw_client.get_call_recordings(id, fields=fields, request_options=request_options)
        return _response.data

    def get_call_recording_by_name(
        self,
        id: int,
        name: str,
        *,
        fields: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CallRecording:
        """
        Returns recording metadata of particular call. Metadata contains link to a MP3 recording

        Parameters
        ----------
        id : int
            An id of a call

        name : str
            A name of a recording

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CallRecording
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.calls.get_call_recording_by_name(
            id=1000000,
            name="name",
        )
        """
        _response = self._raw_client.get_call_recording_by_name(
            id, name, fields=fields, request_options=request_options
        )
        return _response.data

    def get_call_recording_mp3by_name(
        self, id: int, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[bytes]:
        """
        Returns a MP3 recording of a particular call, response contains binary data, content type is 'audio/mpeg'

        Parameters
        ----------
        id : int
            An id of a call

        name : str
            A name of a recording

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.calls.get_call_recording_mp3by_name(
            id=1000000,
            name="name",
        )
        """
        with self._raw_client.get_call_recording_mp3by_name(id, name, request_options=request_options) as r:
            yield from r.data


class AsyncCallsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCallsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCallsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCallsClient
        """
        return self._raw_client

    async def find_calls(
        self,
        *,
        fields: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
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
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CallPage:
        """
        To search for all calls sent or received by the user. Use "id=0" for the campaignId parameter to query for all calls sent through the POST /calls API. See [call states and results](https://developers.callfire.com/results-responses-errors.html)

        Parameters
        ----------
        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        limit : typing.Optional[int]
            To set the maximum number of records to return in a paged list response. The default is 100

        offset : typing.Optional[int]
            Offset to the start of a given page. The default is 0. Check [pagination](https://developers.callfire.com/docs.html#pagination) page for more information about pagination in CallFire API.

        id : typing.Optional[typing.Union[int, typing.Sequence[int]]]
            Lists the Call ids to search for. If calls ids are specified then other query parameters can be ignored

        campaign_id : typing.Optional[int]
            An id of a campaign, queries for calls included to a particular campaign. Specify null for all campaigns and 0 for default campaign

        batch_id : typing.Optional[int]
            An id of a contact batch, queries for calls of a particular contact batch

        from_number : typing.Optional[str]
            Phone number in E.164 format (11-digit) that call was from. Example: 12132000384

        to_number : typing.Optional[str]
            Phone number in E.164 format (11-digit) that call was sent to. Example: 12132000384

        label : typing.Optional[str]
            A label for a specific call

        states : typing.Optional[str]
            Searches for all calls which correspond to statuses listed in a comma separated string. Available values: READY, SELECTED, CALLBACK, FINISHED, DISABLED, DNC, DUP, INVALID, TIMEOUT, PERIOD_LIMIT. See [call states and results](https://developers.callfire.com/results-responses-errors.html)

        results : typing.Optional[str]
            Searches for all calls with statuses listed in a comma separated string. Available values: SENT, RECEIVED, DNT, TOO_BIG, INTERNAL_ERROR, CARRIER_ERROR, CARRIER_TEMP_ERROR, UNDIALED. See [call states and results](https://developers.callfire.com/results-responses-errors.html)

        inbound : typing.Optional[bool]
            Filters inbound calls for "true" value and outbound calls for "false" value

        interval_begin : typing.Optional[int]
            Start of the find time interval, formatted in unix time milliseconds. Example: 1473781817000 for Sat, 05 Jan 1985 14:03:37 GMT

        interval_end : typing.Optional[int]
            End of the find time interval, formatted in unix time milliseconds. Example: 1473781817000 for Sat, 05 Jan 1985 14:03:37 GMT

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CallPage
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
            await client.calls.find_calls()


        asyncio.run(main())
        """
        _response = await self._raw_client.find_calls(
            fields=fields,
            limit=limit,
            offset=offset,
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
            request_options=request_options,
        )
        return _response.data

    async def send_calls(
        self,
        *,
        request: typing.Sequence[CallRecipient],
        fields: typing.Optional[str] = None,
        campaign_id: typing.Optional[int] = None,
        default_live_message: typing.Optional[str] = None,
        default_machine_message: typing.Optional[str] = None,
        default_live_message_sound_id: typing.Optional[int] = None,
        default_machine_message_sound_id: typing.Optional[int] = None,
        default_voice: typing.Optional[SendCallsRequestDefaultVoice] = None,
        strict_validation: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CallList:
        """
        Use the /calls API to send individual calls quickly. A verified Caller ID and sufficient credits are required to make a call. CallRecipient represents a single recipient identified by phone number or contact id in CallFire system. You can attach user-defined attributes to a Call action via CallRecipient.attributes property, attributes are available in Call action response

        Parameters
        ----------
        request : typing.Sequence[CallRecipient]

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        campaign_id : typing.Optional[int]
            Specifies a campaignId to send calls quickly on a previously created campaign

        default_live_message : typing.Optional[str]
            Text to be turned into a sound, this text will be played when the phone is answered. Parameter can be overridden for any particular CallRecipient

        default_machine_message : typing.Optional[str]
            Text to be turned into a sound, this text will be played when answering machine is detected. Parameter can be overridden for any particular CallRecipient

        default_live_message_sound_id : typing.Optional[int]
            Id of sound file to play if phone is answered. Parameter can be overridden for any particular CallRecipient

        default_machine_message_sound_id : typing.Optional[int]
            An id of a sound file to play if answering machine is detected. Parameter can be overridden for any particular CallRecipient

        default_voice : typing.Optional[SendCallsRequestDefaultVoice]
            The voice set by default for all text-to-speech messages defined in CallRecipient objects or as default *Message properties

        strict_validation : typing.Optional[bool]
            Turns on strict validation for recipients. System will reply with BAD_REQUEST(400) if strictValidation = true and one of numbers didn't pass validation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CallList
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, CallRecipient

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.calls.send_calls(
                request=[CallRecipient()],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.send_calls(
            request=request,
            fields=fields,
            campaign_id=campaign_id,
            default_live_message=default_live_message,
            default_machine_message=default_machine_message,
            default_live_message_sound_id=default_live_message_sound_id,
            default_machine_message_sound_id=default_machine_message_sound_id,
            default_voice=default_voice,
            strict_validation=strict_validation,
            request_options=request_options,
        )
        return _response.data

    async def find_call_broadcasts(
        self,
        *,
        fields: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        label: typing.Optional[str] = None,
        name: typing.Optional[str] = None,
        running: typing.Optional[bool] = None,
        scheduled: typing.Optional[bool] = None,
        interval_begin: typing.Optional[int] = None,
        interval_end: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CallBroadcastPage:
        """
        Searches for all voice broadcasts created by user. Can query on label, name, and the current running status of the campaign. Returns a paged list of voice broadcasts

        Parameters
        ----------
        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        limit : typing.Optional[int]
            To set the maximum number of records to return in a paged list response. The default is 100

        offset : typing.Optional[int]
            Offset to the start of a given page. The default is 0. Check [pagination](https://developers.callfire.com/docs.html#pagination) page for more information about pagination in CallFire API.

        label : typing.Optional[str]
            A label of a voice broadcast

        name : typing.Optional[str]
            A name of voice broadcast

        running : typing.Optional[bool]
            Specify whether the campaigns should be running or not

        scheduled : typing.Optional[bool]
            Specify whether the campaigns should be scheduled or not

        interval_begin : typing.Optional[int]
            Start of the find time interval, formatted in unix time milliseconds. Example: 1473781817000 for Sat, 05 Jan 1985 14:03:37 GMT

        interval_end : typing.Optional[int]
            End of the find time interval, formatted in unix time milliseconds. Example: 1473781817000 for Sat, 05 Jan 1985 14:03:37 GMT

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CallBroadcastPage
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
            await client.calls.find_call_broadcasts()


        asyncio.run(main())
        """
        _response = await self._raw_client.find_call_broadcasts(
            fields=fields,
            limit=limit,
            offset=offset,
            label=label,
            name=name,
            running=running,
            scheduled=scheduled,
            interval_begin=interval_begin,
            interval_end=interval_end,
            request_options=request_options,
        )
        return _response.data

    async def create_call_broadcast(
        self,
        *,
        start: typing.Optional[bool] = None,
        strict_validation: typing.Optional[bool] = None,
        answering_machine_config: typing.Optional[CallBroadcastAnsweringMachineConfig] = OMIT,
        dialplan_xml: typing.Optional[str] = OMIT,
        from_number: typing.Optional[str] = OMIT,
        id: typing.Optional[int] = OMIT,
        labels: typing.Optional[typing.Sequence[str]] = OMIT,
        last_modified: typing.Optional[int] = OMIT,
        local_time_restriction: typing.Optional[LocalTimeRestriction] = OMIT,
        max_active: typing.Optional[int] = OMIT,
        max_active_transfers: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        recipients: typing.Optional[typing.Sequence[Recipient]] = OMIT,
        resume_next_day: typing.Optional[bool] = OMIT,
        retry_config: typing.Optional[RetryConfig] = OMIT,
        schedules: typing.Optional[typing.Sequence[Schedule]] = OMIT,
        sounds: typing.Optional[CallBroadcastSounds] = OMIT,
        status: typing.Optional[CallBroadcastStatus] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResourceId:
        """
        Creates a call broadcast campaign using the Call Broadcast API. Send a CallBroadcast in the message body to add details in a voice broadcast campaign. The campaign can be created without contacts and bare minimum configuration, but contacts will have to be added further on to use the campaign

        Parameters
        ----------
        start : typing.Optional[bool]
            Specify whether to immediately start this campaign (not required)

        strict_validation : typing.Optional[bool]
            Turns on strict validation for recipients. System will reply with BAD_REQUEST(400) if strictValidation = true and one of numbers didn't pass validation

        answering_machine_config : typing.Optional[CallBroadcastAnsweringMachineConfig]
            Specifies which action should be taken if answering machine was detected, default value: AM_AND_LIVE. Available values: AM_ONLY - run AMD (Answering Machine Detection), hang up if LA (Live Answer); AM_AND_LIVE - run AMD, play separate live vs. machine sound; LIVE_WITH_AMD, run AMD, hang up if machine answers; LIVE_IMMEDIATE - no AMD, play live sound immediately

        dialplan_xml : typing.Optional[str]
            IVR xml is a document which describes the dialplan to setup the IVR broadcast

        from_number : typing.Optional[str]
            Phone number in E.164 format (11-digit) or short code for text. Example: 12132000384, 67076

        id : typing.Optional[int]
            A unique id of broadcast (readonly)

        labels : typing.Optional[typing.Sequence[str]]
            Labels of a broadcast

        last_modified : typing.Optional[int]
            The time when a given resource was updated, formatted in unix time milliseconds (read only). Example: 1473781817000 for Sat, 05 Jan 1985 14:03:37 GMT

        local_time_restriction : typing.Optional[LocalTimeRestriction]

        max_active : typing.Optional[int]
            Sets a maximum number of calls to be dialed by CallFire at once

        max_active_transfers : typing.Optional[int]
            A maximum number of active transfers

        name : typing.Optional[str]
            A name of a broadcast

        recipients : typing.Optional[typing.Sequence[Recipient]]
            Recipients of a call broadcast, can be either existing contacts or a new ones

        resume_next_day : typing.Optional[bool]
            If true resumes the unfinished campaign to the next day

        retry_config : typing.Optional[RetryConfig]

        schedules : typing.Optional[typing.Sequence[Schedule]]
            A list of schedule objects which specifies a range of time when broadcast should be started and stopped. Supports the scheduling per day of week

        sounds : typing.Optional[CallBroadcastSounds]

        status : typing.Optional[CallBroadcastStatus]
            A status of a broadcast (read only). SETUP - campaign isn't configured yet; START_PENDING - waiting for contact batch population; RUNNING - campaign is running; STOPPED - campaign is stopped; FINISHED - campaign is finished; ARCHIVED - campaign was archived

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
            await client.calls.create_call_broadcast()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_call_broadcast(
            start=start,
            strict_validation=strict_validation,
            answering_machine_config=answering_machine_config,
            dialplan_xml=dialplan_xml,
            from_number=from_number,
            id=id,
            labels=labels,
            last_modified=last_modified,
            local_time_restriction=local_time_restriction,
            max_active=max_active,
            max_active_transfers=max_active_transfers,
            name=name,
            recipients=recipients,
            resume_next_day=resume_next_day,
            retry_config=retry_config,
            schedules=schedules,
            sounds=sounds,
            status=status,
            request_options=request_options,
        )
        return _response.data

    async def get_call_broadcast(
        self, id: int, *, fields: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> CallBroadcast:
        """
        Returns a single CallBroadcast instance for a given call broadcast campaign id

        Parameters
        ----------
        id : int
            An id of a CallBroadcast

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CallBroadcast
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
            await client.calls.get_call_broadcast(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_call_broadcast(id, fields=fields, request_options=request_options)
        return _response.data

    async def update_call_broadcast(
        self,
        id_: int,
        *,
        strict_validation: typing.Optional[bool] = None,
        answering_machine_config: typing.Optional[CallBroadcastAnsweringMachineConfig] = OMIT,
        dialplan_xml: typing.Optional[str] = OMIT,
        from_number: typing.Optional[str] = OMIT,
        id: typing.Optional[int] = OMIT,
        labels: typing.Optional[typing.Sequence[str]] = OMIT,
        last_modified: typing.Optional[int] = OMIT,
        local_time_restriction: typing.Optional[LocalTimeRestriction] = OMIT,
        max_active: typing.Optional[int] = OMIT,
        max_active_transfers: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        recipients: typing.Optional[typing.Sequence[Recipient]] = OMIT,
        resume_next_day: typing.Optional[bool] = OMIT,
        retry_config: typing.Optional[RetryConfig] = OMIT,
        schedules: typing.Optional[typing.Sequence[Schedule]] = OMIT,
        sounds: typing.Optional[CallBroadcastSounds] = OMIT,
        status: typing.Optional[CallBroadcastStatus] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        This operation lets the user modify the configuration of a voice broadcast campaign after call broadcast campaign is created. See CallBroadcast for more information on what can/can't be updated on this API

        Parameters
        ----------
        id_ : int
            An id of a voice broadcast

        strict_validation : typing.Optional[bool]
            Turns on strict validation for recipients. System will reply with BAD_REQUEST(400) if strictValidation = true and one of numbers didn't pass validation

        answering_machine_config : typing.Optional[CallBroadcastAnsweringMachineConfig]
            Specifies which action should be taken if answering machine was detected, default value: AM_AND_LIVE. Available values: AM_ONLY - run AMD (Answering Machine Detection), hang up if LA (Live Answer); AM_AND_LIVE - run AMD, play separate live vs. machine sound; LIVE_WITH_AMD, run AMD, hang up if machine answers; LIVE_IMMEDIATE - no AMD, play live sound immediately

        dialplan_xml : typing.Optional[str]
            IVR xml is a document which describes the dialplan to setup the IVR broadcast

        from_number : typing.Optional[str]
            Phone number in E.164 format (11-digit) or short code for text. Example: 12132000384, 67076

        id : typing.Optional[int]
            A unique id of broadcast (readonly)

        labels : typing.Optional[typing.Sequence[str]]
            Labels of a broadcast

        last_modified : typing.Optional[int]
            The time when a given resource was updated, formatted in unix time milliseconds (read only). Example: 1473781817000 for Sat, 05 Jan 1985 14:03:37 GMT

        local_time_restriction : typing.Optional[LocalTimeRestriction]

        max_active : typing.Optional[int]
            Sets a maximum number of calls to be dialed by CallFire at once

        max_active_transfers : typing.Optional[int]
            A maximum number of active transfers

        name : typing.Optional[str]
            A name of a broadcast

        recipients : typing.Optional[typing.Sequence[Recipient]]
            Recipients of a call broadcast, can be either existing contacts or a new ones

        resume_next_day : typing.Optional[bool]
            If true resumes the unfinished campaign to the next day

        retry_config : typing.Optional[RetryConfig]

        schedules : typing.Optional[typing.Sequence[Schedule]]
            A list of schedule objects which specifies a range of time when broadcast should be started and stopped. Supports the scheduling per day of week

        sounds : typing.Optional[CallBroadcastSounds]

        status : typing.Optional[CallBroadcastStatus]
            A status of a broadcast (read only). SETUP - campaign isn't configured yet; START_PENDING - waiting for contact batch population; RUNNING - campaign is running; STOPPED - campaign is stopped; FINISHED - campaign is finished; ARCHIVED - campaign was archived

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
            await client.calls.update_call_broadcast(
                id_=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_call_broadcast(
            id_,
            strict_validation=strict_validation,
            answering_machine_config=answering_machine_config,
            dialplan_xml=dialplan_xml,
            from_number=from_number,
            id=id,
            labels=labels,
            last_modified=last_modified,
            local_time_restriction=local_time_restriction,
            max_active=max_active,
            max_active_transfers=max_active_transfers,
            name=name,
            recipients=recipients,
            resume_next_day=resume_next_day,
            retry_config=retry_config,
            schedules=schedules,
            sounds=sounds,
            status=status,
            request_options=request_options,
        )
        return _response.data

    async def archive_voice_broadcast(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Archives a voice broadcast (voice broadcast will be hidden in search results)

        Parameters
        ----------
        id : int
            An id of a voice broadcast to archive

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
            await client.calls.archive_voice_broadcast(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.archive_voice_broadcast(id, request_options=request_options)
        return _response.data

    async def get_call_broadcast_batches(
        self,
        id: int,
        *,
        fields: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BatchPage:
        """
        This endpoint will enable the user to page through all of the batches for a particular voice broadcast campaign

        Parameters
        ----------
        id : int
            An id of a call broadcast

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
            await client.calls.get_call_broadcast_batches(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_call_broadcast_batches(
            id, fields=fields, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    async def add_call_broadcast_batch(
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
        The 'add batch' API allows user to add additional batches to an already created voice broadcast campaign. The added batch will go through the CallFire validation process, unlike in the recipients version of this API. That is why you can use the scrubDuplicates flag to remove duplicates from your batch. Batches may be added as a contact list id, a list of contact ids, or a list of numbers

        Parameters
        ----------
        id : int
            An id of a call broadcast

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
            await client.calls.add_call_broadcast_batch(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_call_broadcast_batch(
            id,
            strict_validation=strict_validation,
            contact_list_id=contact_list_id,
            name=name,
            recipients=recipients,
            scrub_duplicates=scrub_duplicates,
            request_options=request_options,
        )
        return _response.data

    async def get_call_broadcast_calls(
        self,
        id: int,
        *,
        batch_id: typing.Optional[int] = None,
        fields: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CallPage:
        """
        This endpoint will enable the user to page through all calls for a particular call broadcast campaign

        Parameters
        ----------
        id : int
            An Id of a call broadcast

        batch_id : typing.Optional[int]
            An id of a particular batch associated with broadcast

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
        CallPage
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
            await client.calls.get_call_broadcast_calls(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_call_broadcast_calls(
            id, batch_id=batch_id, fields=fields, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    async def add_call_broadcast_recipients(
        self,
        id: int,
        *,
        request: typing.Sequence[Recipient],
        fields: typing.Optional[str] = None,
        strict_validation: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CallList:
        """
        Use this API to add the recipients to an existing voice broadcast. Post a list of Recipient objects to be added to the voice broadcast campaign. These contacts will not go through validation process, and will be acted upon as they are added. Recipients may be added as a list of contact ids, or list of numbers

        Parameters
        ----------
        id : int
            An id of a call broadcast

        request : typing.Sequence[Recipient]

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        strict_validation : typing.Optional[bool]
            Turns on strict validation for recipients. System will reply with BAD_REQUEST(400) if strictValidation = true and one of numbers didn't pass validation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CallList
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, Recipient

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.calls.add_call_broadcast_recipients(
                id=1000000,
                request=[Recipient()],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_call_broadcast_recipients(
            id, request=request, fields=fields, strict_validation=strict_validation, request_options=request_options
        )
        return _response.data

    async def start_voice_broadcast(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Start a voice broadcast

        Parameters
        ----------
        id : int
            An id of voice broadcast to start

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
            await client.calls.start_voice_broadcast(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.start_voice_broadcast(id, request_options=request_options)
        return _response.data

    async def get_call_broadcast_stats(
        self,
        id: int,
        *,
        fields: typing.Optional[str] = None,
        begin: typing.Optional[int] = None,
        end: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CallBroadcastStats:
        """
        Returns broadcast statistics like total number of sent/received actions, total cost, number of remaining outbound actions, error count, etc

        Parameters
        ----------
        id : int
            An id of a call broadcast

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        begin : typing.Optional[int]
            Start of the search time interval, formatted in unix time milliseconds. Example: 1473781817000 for Sat, 05 Jan 1985 14:03:37 GMT

        end : typing.Optional[int]
            End of the search time interval, formatted in unix time milliseconds. Example: 1473781817000 for Sat, 05 Jan 1985 14:03:37 GMT

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CallBroadcastStats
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
            await client.calls.get_call_broadcast_stats(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_call_broadcast_stats(
            id, fields=fields, begin=begin, end=end, request_options=request_options
        )
        return _response.data

    async def stop_voice_broadcast(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Stop a voice broadcast

        Parameters
        ----------
        id : int
            An id of voice broadcast to stop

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
            await client.calls.stop_voice_broadcast(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.stop_voice_broadcast(id, request_options=request_options)
        return _response.data

    async def toggle_call_broadcast_recipients_status(
        self,
        id: int,
        *,
        request: typing.Sequence[Recipient],
        enable: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        This operation lets the user to disable/enable undialed recipients in created broadcast

        Parameters
        ----------
        id : int
            An id of a voice broadcast

        request : typing.Sequence[Recipient]

        enable : typing.Optional[bool]
            Flag which indicate what to do with calls (true will enable call in DISABLED status and vice versa)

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
            await client.calls.toggle_call_broadcast_recipients_status(
                id=1000000,
                request=[Recipient()],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.toggle_call_broadcast_recipients_status(
            id, request=request, enable=enable, request_options=request_options
        )
        return _response.data

    async def get_call_recording(
        self, id: int, *, fields: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> CallRecording:
        """
        Returns metadata of recording of a particular call. Metadata contains a link to a MP3 recording

        Parameters
        ----------
        id : int
            ~

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CallRecording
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
            await client.calls.get_call_recording(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_call_recording(id, fields=fields, request_options=request_options)
        return _response.data

    async def get_call_recording_mp3(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> InputStream:
        """
        Returns an MP3 recording of particular call, response contains binary data, content type is 'audio/mpeg'

        Parameters
        ----------
        id : int
            An id of a call

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InputStream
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
            await client.calls.get_call_recording_mp3(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_call_recording_mp3(id, request_options=request_options)
        return _response.data

    async def get_call(
        self, id: int, *, fields: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> Call:
        """
        Returns a single Call instance for a given call id.

        Parameters
        ----------
        id : int
            An id of a call

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Call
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
            await client.calls.get_call(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_call(id, fields=fields, request_options=request_options)
        return _response.data

    async def get_call_recordings(
        self, id: int, *, fields: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> CallRecordingList:
        """
        Returns a list of recordings metadata of particular call. Metadata contains link to a MP3 recording

        Parameters
        ----------
        id : int
            An id of a call

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CallRecordingList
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
            await client.calls.get_call_recordings(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_call_recordings(id, fields=fields, request_options=request_options)
        return _response.data

    async def get_call_recording_by_name(
        self,
        id: int,
        name: str,
        *,
        fields: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CallRecording:
        """
        Returns recording metadata of particular call. Metadata contains link to a MP3 recording

        Parameters
        ----------
        id : int
            An id of a call

        name : str
            A name of a recording

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CallRecording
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
            await client.calls.get_call_recording_by_name(
                id=1000000,
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_call_recording_by_name(
            id, name, fields=fields, request_options=request_options
        )
        return _response.data

    async def get_call_recording_mp3by_name(
        self, id: int, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[bytes]:
        """
        Returns a MP3 recording of a particular call, response contains binary data, content type is 'audio/mpeg'

        Parameters
        ----------
        id : int
            An id of a call

        name : str
            A name of a recording

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]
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
            await client.calls.get_call_recording_mp3by_name(
                id=1000000,
                name="name",
            )


        asyncio.run(main())
        """
        async with self._raw_client.get_call_recording_mp3by_name(id, name, request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk

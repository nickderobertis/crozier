

import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.batch import Batch
from ..types.batch_status import BatchStatus
from ..types.campaign_sound import CampaignSound
from ..types.campaign_sound_page import CampaignSoundPage
from .raw_client import AsyncRawCampaignsClient, RawCampaignsClient
from .types.text_to_speech_voice import TextToSpeechVoice


OMIT = typing.cast(typing.Any, ...)


class CampaignsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCampaignsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCampaignsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCampaignsClient
        """
        return self._raw_client

    def get_campaign_batch(
        self, id: int, *, fields: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> Batch:
        """
        Returns a single Batch instance for a given batch id. This API is useful for determining the state of a validating batch

        Parameters
        ----------
        id : int
            An id of a batch

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Batch
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.campaigns.get_campaign_batch(
            id=1000000,
        )
        """
        _response = self._raw_client.get_campaign_batch(id, fields=fields, request_options=request_options)
        return _response.data

    def update_campaign_batch(
        self,
        id_: int,
        *,
        broadcast_id: typing.Optional[int] = OMIT,
        created: typing.Optional[int] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        id: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        remaining: typing.Optional[int] = OMIT,
        size: typing.Optional[int] = OMIT,
        status: typing.Optional[BatchStatus] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Updates a single Batch instance, currently batch can only be turned "on/off"

        Parameters
        ----------
        id_ : int
            An id of a batch to update

        broadcast_id : typing.Optional[int]
            An id of broadcast which batch belongs to

        created : typing.Optional[int]
            A date and time when batch was created, formatted in unix time milliseconds. Example: 1473781817000 for Sat, 05 Jan 1985 14:03:37 GMT

        enabled : typing.Optional[bool]
            An enabled batch. If batch is disabled its contacts remain undialed/untexted

        id : typing.Optional[int]
            A id of a batch

        name : typing.Optional[str]
            A batch name

        remaining : typing.Optional[int]
            A number of contacts remaining undialed/untexted

        size : typing.Optional[int]
            A total number of contacts in batch

        status : typing.Optional[BatchStatus]
            A status of batch (NEW, VALIDATING, ERRORS, SOURCE_ERROR, ACTIVE). NEW - batch is queued for validation; VALIDATING - batch is currently validating; ERRORS - batch is processed, some validation errors occurred; SOURCE_ERROR - if contact source is contact list in CallFire system and it has an error; ACTIVE - batch is processed and ready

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
        client.campaigns.update_campaign_batch(
            id_=1000000,
        )
        """
        _response = self._raw_client.update_campaign_batch(
            id_,
            broadcast_id=broadcast_id,
            created=created,
            enabled=enabled,
            id=id,
            name=name,
            remaining=remaining,
            size=size,
            status=status,
            request_options=request_options,
        )
        return _response.data

    def find_campaign_sounds(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        filter: typing.Optional[str] = None,
        include_archived: typing.Optional[bool] = None,
        include_pending: typing.Optional[bool] = None,
        include_scrubbed: typing.Optional[bool] = None,
        fields: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CampaignSoundPage:
        """
        To find all campaign sounds which were created by user. Returns all sounds available to be used in campaigns

        Parameters
        ----------
        limit : typing.Optional[int]
            To set the maximum number of records to return in a paged list response. The default is 100

        offset : typing.Optional[int]
            Offset to the start of a given page. The default is 0. Check [pagination](https://developers.callfire.com/docs.html#pagination) page for more information about pagination in CallFire API.

        filter : typing.Optional[str]
            value to filter file names again; this value is used to check if the filename contains the filter value.

        include_archived : typing.Optional[bool]
            Includes ARCHIVED sounds for "true" value

        include_pending : typing.Optional[bool]
            Includes UPLOAD/RECORDING sounds for "true" value

        include_scrubbed : typing.Optional[bool]
            Includes SCRUBBED sounds for "true" value

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CampaignSoundPage
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.campaigns.find_campaign_sounds()
        """
        _response = self._raw_client.find_campaign_sounds(
            limit=limit,
            offset=offset,
            filter=filter,
            include_archived=include_archived,
            include_pending=include_pending,
            include_scrubbed=include_scrubbed,
            fields=fields,
            request_options=request_options,
        )
        return _response.data

    def post_call_campaign_sound(
        self,
        *,
        fields: typing.Optional[str] = None,
        name: typing.Optional[str] = OMIT,
        to_number: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CampaignSound:
        """
        Use this API to create a sound via a phone call. Provide the required phone number in the CallCreateSound object inside the request, and user will receive a call shortly after with instructions on how to record a sound over the phone.

        Parameters
        ----------
        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        name : typing.Optional[str]
            Name of a sound to create

        to_number : typing.Optional[str]
            Phone number in E.164 11-digit format to call to record a sound.  Example: 12132000384

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CampaignSound
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.campaigns.post_call_campaign_sound()
        """
        _response = self._raw_client.post_call_campaign_sound(
            fields=fields, name=name, to_number=to_number, request_options=request_options
        )
        return _response.data

    def post_file_campaign_sound(
        self,
        *,
        file: core.File,
        fields: typing.Optional[str] = None,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CampaignSound:
        """
        Create a campaign sound file via a supplied .mp3 or .wav file

        Parameters
        ----------
        file : core.File
            See core.File for more documentation

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        name : typing.Optional[str]
            Optional name of a sound file, if the name is empty than it will be taken from a file

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CampaignSound
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.campaigns.post_file_campaign_sound()
        """
        _response = self._raw_client.post_file_campaign_sound(
            file=file, fields=fields, name=name, request_options=request_options
        )
        return _response.data

    def post_tts_campaign_sound(
        self,
        *,
        fields: typing.Optional[str] = None,
        message: typing.Optional[str] = OMIT,
        voice: typing.Optional[TextToSpeechVoice] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CampaignSound:
        """
        Use this API to create a sound file via a supplied string of text. Add a text in the TextToSpeech.message field, and pick a voice in the TextToSpeech.voice field. Available voices are: MALE1, FEMALE1, FEMALE2, SPANISH1, FRENCHCANADIAN1

        Parameters
        ----------
        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        message : typing.Optional[str]
            A text to be turned into sound

        voice : typing.Optional[TextToSpeechVoice]
            A voice to be used. Available values: MALE1, FEMALE1 , FEMALE2, SPANISH1, FRENCHCANADIAN1

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CampaignSound
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.campaigns.post_tts_campaign_sound()
        """
        _response = self._raw_client.post_tts_campaign_sound(
            fields=fields, message=message, voice=voice, request_options=request_options
        )
        return _response.data

    def get_campaign_sound(
        self, id: int, *, fields: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> CampaignSound:
        """
        Returns a single CampaignSound instance for a given sound id in campaign. This is a meta data to the sounds. No audio data is returned from this API

        Parameters
        ----------
        id : int
            An id of a sound campaign

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CampaignSound
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.campaigns.get_campaign_sound(
            id=1000000,
        )
        """
        _response = self._raw_client.get_campaign_sound(id, fields=fields, request_options=request_options)
        return _response.data

    def delete_campaign_sound(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Deletes a single campaign sound instance for a specific campaign sound id, this operation does not delete sound completely, it sets sound status to ARCHIVED which means that sound will no longer appear in 'find' operation results, but still accessible via 'get' operation

        Parameters
        ----------
        id : int
            An id of a campaign sound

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
        client.campaigns.delete_campaign_sound(
            id=1000000,
        )
        """
        _response = self._raw_client.delete_campaign_sound(id, request_options=request_options)
        return _response.data

    def get_campaign_sound_data_mp3(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[bytes]:
        """
        Download the MP3 version of a hosted file. This is an audio data endpoint. Returns binary response of the 'audio/mpeg' content type

        Parameters
        ----------
        id : int
            An id of a campaign sound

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
        client.campaigns.get_campaign_sound_data_mp3(
            id=1000000,
        )
        """
        with self._raw_client.get_campaign_sound_data_mp3(id, request_options=request_options) as r:
            yield from r.data

    def get_campaign_sound_data_wav(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[bytes]:
        """
        Download the WAV version of the hosted file. This is an audio data endpoint. Returns binary response of the 'audio/mpeg' content type

        Parameters
        ----------
        id : int
            An id of a campaign sound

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
        client.campaigns.get_campaign_sound_data_wav(
            id=1000000,
        )
        """
        with self._raw_client.get_campaign_sound_data_wav(id, request_options=request_options) as r:
            yield from r.data


class AsyncCampaignsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCampaignsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCampaignsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCampaignsClient
        """
        return self._raw_client

    async def get_campaign_batch(
        self, id: int, *, fields: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> Batch:
        """
        Returns a single Batch instance for a given batch id. This API is useful for determining the state of a validating batch

        Parameters
        ----------
        id : int
            An id of a batch

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Batch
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
            await client.campaigns.get_campaign_batch(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_campaign_batch(id, fields=fields, request_options=request_options)
        return _response.data

    async def update_campaign_batch(
        self,
        id_: int,
        *,
        broadcast_id: typing.Optional[int] = OMIT,
        created: typing.Optional[int] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        id: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        remaining: typing.Optional[int] = OMIT,
        size: typing.Optional[int] = OMIT,
        status: typing.Optional[BatchStatus] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Updates a single Batch instance, currently batch can only be turned "on/off"

        Parameters
        ----------
        id_ : int
            An id of a batch to update

        broadcast_id : typing.Optional[int]
            An id of broadcast which batch belongs to

        created : typing.Optional[int]
            A date and time when batch was created, formatted in unix time milliseconds. Example: 1473781817000 for Sat, 05 Jan 1985 14:03:37 GMT

        enabled : typing.Optional[bool]
            An enabled batch. If batch is disabled its contacts remain undialed/untexted

        id : typing.Optional[int]
            A id of a batch

        name : typing.Optional[str]
            A batch name

        remaining : typing.Optional[int]
            A number of contacts remaining undialed/untexted

        size : typing.Optional[int]
            A total number of contacts in batch

        status : typing.Optional[BatchStatus]
            A status of batch (NEW, VALIDATING, ERRORS, SOURCE_ERROR, ACTIVE). NEW - batch is queued for validation; VALIDATING - batch is currently validating; ERRORS - batch is processed, some validation errors occurred; SOURCE_ERROR - if contact source is contact list in CallFire system and it has an error; ACTIVE - batch is processed and ready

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
            await client.campaigns.update_campaign_batch(
                id_=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_campaign_batch(
            id_,
            broadcast_id=broadcast_id,
            created=created,
            enabled=enabled,
            id=id,
            name=name,
            remaining=remaining,
            size=size,
            status=status,
            request_options=request_options,
        )
        return _response.data

    async def find_campaign_sounds(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        filter: typing.Optional[str] = None,
        include_archived: typing.Optional[bool] = None,
        include_pending: typing.Optional[bool] = None,
        include_scrubbed: typing.Optional[bool] = None,
        fields: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CampaignSoundPage:
        """
        To find all campaign sounds which were created by user. Returns all sounds available to be used in campaigns

        Parameters
        ----------
        limit : typing.Optional[int]
            To set the maximum number of records to return in a paged list response. The default is 100

        offset : typing.Optional[int]
            Offset to the start of a given page. The default is 0. Check [pagination](https://developers.callfire.com/docs.html#pagination) page for more information about pagination in CallFire API.

        filter : typing.Optional[str]
            value to filter file names again; this value is used to check if the filename contains the filter value.

        include_archived : typing.Optional[bool]
            Includes ARCHIVED sounds for "true" value

        include_pending : typing.Optional[bool]
            Includes UPLOAD/RECORDING sounds for "true" value

        include_scrubbed : typing.Optional[bool]
            Includes SCRUBBED sounds for "true" value

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CampaignSoundPage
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
            await client.campaigns.find_campaign_sounds()


        asyncio.run(main())
        """
        _response = await self._raw_client.find_campaign_sounds(
            limit=limit,
            offset=offset,
            filter=filter,
            include_archived=include_archived,
            include_pending=include_pending,
            include_scrubbed=include_scrubbed,
            fields=fields,
            request_options=request_options,
        )
        return _response.data

    async def post_call_campaign_sound(
        self,
        *,
        fields: typing.Optional[str] = None,
        name: typing.Optional[str] = OMIT,
        to_number: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CampaignSound:
        """
        Use this API to create a sound via a phone call. Provide the required phone number in the CallCreateSound object inside the request, and user will receive a call shortly after with instructions on how to record a sound over the phone.

        Parameters
        ----------
        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        name : typing.Optional[str]
            Name of a sound to create

        to_number : typing.Optional[str]
            Phone number in E.164 11-digit format to call to record a sound.  Example: 12132000384

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CampaignSound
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
            await client.campaigns.post_call_campaign_sound()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_call_campaign_sound(
            fields=fields, name=name, to_number=to_number, request_options=request_options
        )
        return _response.data

    async def post_file_campaign_sound(
        self,
        *,
        file: core.File,
        fields: typing.Optional[str] = None,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CampaignSound:
        """
        Create a campaign sound file via a supplied .mp3 or .wav file

        Parameters
        ----------
        file : core.File
            See core.File for more documentation

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        name : typing.Optional[str]
            Optional name of a sound file, if the name is empty than it will be taken from a file

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CampaignSound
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
            await client.campaigns.post_file_campaign_sound()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_file_campaign_sound(
            file=file, fields=fields, name=name, request_options=request_options
        )
        return _response.data

    async def post_tts_campaign_sound(
        self,
        *,
        fields: typing.Optional[str] = None,
        message: typing.Optional[str] = OMIT,
        voice: typing.Optional[TextToSpeechVoice] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CampaignSound:
        """
        Use this API to create a sound file via a supplied string of text. Add a text in the TextToSpeech.message field, and pick a voice in the TextToSpeech.voice field. Available voices are: MALE1, FEMALE1, FEMALE2, SPANISH1, FRENCHCANADIAN1

        Parameters
        ----------
        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        message : typing.Optional[str]
            A text to be turned into sound

        voice : typing.Optional[TextToSpeechVoice]
            A voice to be used. Available values: MALE1, FEMALE1 , FEMALE2, SPANISH1, FRENCHCANADIAN1

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CampaignSound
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
            await client.campaigns.post_tts_campaign_sound()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_tts_campaign_sound(
            fields=fields, message=message, voice=voice, request_options=request_options
        )
        return _response.data

    async def get_campaign_sound(
        self, id: int, *, fields: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> CampaignSound:
        """
        Returns a single CampaignSound instance for a given sound id in campaign. This is a meta data to the sounds. No audio data is returned from this API

        Parameters
        ----------
        id : int
            An id of a sound campaign

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CampaignSound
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
            await client.campaigns.get_campaign_sound(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_campaign_sound(id, fields=fields, request_options=request_options)
        return _response.data

    async def delete_campaign_sound(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Deletes a single campaign sound instance for a specific campaign sound id, this operation does not delete sound completely, it sets sound status to ARCHIVED which means that sound will no longer appear in 'find' operation results, but still accessible via 'get' operation

        Parameters
        ----------
        id : int
            An id of a campaign sound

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
            await client.campaigns.delete_campaign_sound(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_campaign_sound(id, request_options=request_options)
        return _response.data

    async def get_campaign_sound_data_mp3(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[bytes]:
        """
        Download the MP3 version of a hosted file. This is an audio data endpoint. Returns binary response of the 'audio/mpeg' content type

        Parameters
        ----------
        id : int
            An id of a campaign sound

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
            await client.campaigns.get_campaign_sound_data_mp3(
                id=1000000,
            )


        asyncio.run(main())
        """
        async with self._raw_client.get_campaign_sound_data_mp3(id, request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk

    async def get_campaign_sound_data_wav(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[bytes]:
        """
        Download the WAV version of the hosted file. This is an audio data endpoint. Returns binary response of the 'audio/mpeg' content type

        Parameters
        ----------
        id : int
            An id of a campaign sound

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
            await client.campaigns.get_campaign_sound_data_wav(
                id=1000000,
            )


        asyncio.run(main())
        """
        async with self._raw_client.get_campaign_sound_data_wav(id, request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk

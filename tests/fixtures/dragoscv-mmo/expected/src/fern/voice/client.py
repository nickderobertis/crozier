

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.ok import Ok
from ..types.voice_engine import VoiceEngine
from ..types.voice_health import VoiceHealth
from ..types.voice_meta import VoiceMeta
from ..types.voice_render_result import VoiceRenderResult
from .raw_client import AsyncRawVoiceClient, RawVoiceClient
from .types.sing_voice_request_melody_item import SingVoiceRequestMelodyItem
from .types.sing_voice_request_voice import SingVoiceRequestVoice
from .types.synthesize_voice_request_voice import SynthesizeVoiceRequestVoice
from .types.voice_ace_step_generate_song_response import VoiceAceStepGenerateSongResponse
from .types.voice_ace_step_list_loras_response import VoiceAceStepListLorasResponse
from .types.voice_clap_embed_request_device import VoiceClapEmbedRequestDevice
from .types.voice_clap_embed_response import VoiceClapEmbedResponse
from .types.voice_demucs_separate_response import VoiceDemucsSeparateResponse
from .types.voice_engine_command_request_engine_id import VoiceEngineCommandRequestEngineId
from .types.voice_list_engines_response import VoiceListEnginesResponse
from .types.voice_list_voices_response import VoiceListVoicesResponse
from .types.voice_rvc_convert_response import VoiceRvcConvertResponse
from .types.voice_rvc_list_models_response import VoiceRvcListModelsResponse
from .types.voice_sing_request_melody_item import VoiceSingRequestMelodyItem
from .types.voice_stage_sample_response import VoiceStageSampleResponse


OMIT = typing.cast(typing.Any, ...)


class VoiceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawVoiceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawVoiceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawVoiceClient
        """
        return self._raw_client

    def synthesize_voice(
        self,
        *,
        text: str,
        voice: typing.Optional[SynthesizeVoiceRequestVoice] = OMIT,
        rate: typing.Optional[float] = OMIT,
        pitch_semitones: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[bytes]:
        """
        Parameters
        ----------
        text : str

        voice : typing.Optional[SynthesizeVoiceRequestVoice]

        rate : typing.Optional[float]

        pitch_semitones : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]
            WAV audio

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.voice.synthesize_voice(
            text="text",
        )
        """
        with self._raw_client.synthesize_voice(
            text=text, voice=voice, rate=rate, pitch_semitones=pitch_semitones, request_options=request_options
        ) as r:
            yield from r.data

    def sing_voice(
        self,
        *,
        text: str,
        melody: typing.Sequence[SingVoiceRequestMelodyItem],
        voice: typing.Optional[SingVoiceRequestVoice] = OMIT,
        tempo: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[bytes]:
        """
        Parameters
        ----------
        text : str

        melody : typing.Sequence[SingVoiceRequestMelodyItem]

        voice : typing.Optional[SingVoiceRequestVoice]

        tempo : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]
            WAV audio

        Examples
        --------
        from fern.voice import SingVoiceRequestMelodyItem

        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.voice.sing_voice(
            text="text",
            melody=[SingVoiceRequestMelodyItem(), SingVoiceRequestMelodyItem()],
        )
        """
        with self._raw_client.sing_voice(
            text=text, melody=melody, voice=voice, tempo=tempo, request_options=request_options
        ) as r:
            yield from r.data

    def stage_sample(
        self, *, request: bytes, request_options: typing.Optional[RequestOptions] = None
    ) -> VoiceStageSampleResponse:
        """
        Any container ffmpeg can read. Body limit 25 MB; staged clips expire after one hour.

        Parameters
        ----------
        request : bytes

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VoiceStageSampleResponse
            Staged clip

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.voice.stage_sample(
            request="string",
        )
        """
        _response = self._raw_client.stage_sample(request=request, request_options=request_options)
        return _response.data

    def list_voices(self, *, request_options: typing.Optional[RequestOptions] = None) -> VoiceListVoicesResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VoiceListVoicesResponse
            Voices

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.voice.list_voices()
        """
        _response = self._raw_client.list_voices(request_options=request_options)
        return _response.data

    def create_voice(
        self,
        *,
        staged_ids: typing.Sequence[str],
        name: typing.Optional[str] = OMIT,
        engine: typing.Optional[VoiceEngine] = OMIT,
        language: typing.Optional[str] = OMIT,
        notes: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VoiceMeta:
        """
        Parameters
        ----------
        staged_ids : typing.Sequence[str]

        name : typing.Optional[str]

        engine : typing.Optional[VoiceEngine]

        language : typing.Optional[str]

        notes : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VoiceMeta
            Created voice

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.voice.create_voice(
            staged_ids=["stagedIds"],
        )
        """
        _response = self._raw_client.create_voice(
            staged_ids=staged_ids,
            name=name,
            engine=engine,
            language=language,
            notes=notes,
            request_options=request_options,
        )
        return _response.data

    def health(self, *, request_options: typing.Optional[RequestOptions] = None) -> VoiceHealth:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VoiceHealth
            Health

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.voice.health()
        """
        _response = self._raw_client.health(request_options=request_options)
        return _response.data

    def list_engines(self, *, request_options: typing.Optional[RequestOptions] = None) -> VoiceListEnginesResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VoiceListEnginesResponse
            Engines

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.voice.list_engines()
        """
        _response = self._raw_client.list_engines(request_options=request_options)
        return _response.data

    def demucs_separate(
        self,
        *,
        input_path: str,
        model: typing.Optional[str] = OMIT,
        two_stems: typing.Optional[bool] = OMIT,
        stems: typing.Optional[str] = OMIT,
        mp3: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VoiceDemucsSeparateResponse:
        """
        Parameters
        ----------
        input_path : str

        model : typing.Optional[str]

        two_stems : typing.Optional[bool]

        stems : typing.Optional[str]

        mp3 : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VoiceDemucsSeparateResponse
            Separation result

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.voice.demucs_separate(
            input_path="inputPath",
        )
        """
        _response = self._raw_client.demucs_separate(
            input_path=input_path,
            model=model,
            two_stems=two_stems,
            stems=stems,
            mp3=mp3,
            request_options=request_options,
        )
        return _response.data

    def rvc_list_models(self, *, request_options: typing.Optional[RequestOptions] = None) -> VoiceRvcListModelsResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VoiceRvcListModelsResponse
            Models

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.voice.rvc_list_models()
        """
        _response = self._raw_client.rvc_list_models(request_options=request_options)
        return _response.data

    def rvc_convert(
        self,
        *,
        model_id: str,
        input_path: typing.Optional[str] = OMIT,
        input_staged_id: typing.Optional[str] = OMIT,
        pitch_semitones: typing.Optional[float] = OMIT,
        index_rate: typing.Optional[float] = OMIT,
        f0method: typing.Optional[str] = OMIT,
        protect: typing.Optional[float] = OMIT,
        filter_radius: typing.Optional[float] = OMIT,
        isolate_vocals_first: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VoiceRvcConvertResponse:
        """
        One of `inputPath` or `inputStagedId` is required.

        Parameters
        ----------
        model_id : str

        input_path : typing.Optional[str]

        input_staged_id : typing.Optional[str]

        pitch_semitones : typing.Optional[float]

        index_rate : typing.Optional[float]

        f0method : typing.Optional[str]

        protect : typing.Optional[float]

        filter_radius : typing.Optional[float]

        isolate_vocals_first : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VoiceRvcConvertResponse
            Conversion result

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.voice.rvc_convert(
            model_id="modelId",
        )
        """
        _response = self._raw_client.rvc_convert(
            model_id=model_id,
            input_path=input_path,
            input_staged_id=input_staged_id,
            pitch_semitones=pitch_semitones,
            index_rate=index_rate,
            f0method=f0method,
            protect=protect,
            filter_radius=filter_radius,
            isolate_vocals_first=isolate_vocals_first,
            request_options=request_options,
        )
        return _response.data

    def ace_step_list_loras(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VoiceAceStepListLorasResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VoiceAceStepListLorasResponse
            LoRAs

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.voice.ace_step_list_loras()
        """
        _response = self._raw_client.ace_step_list_loras(request_options=request_options)
        return _response.data

    def ace_step_generate_song(
        self,
        *,
        prompt: str,
        lyrics: typing.Optional[str] = OMIT,
        duration_sec: typing.Optional[float] = OMIT,
        infer_step: typing.Optional[int] = OMIT,
        guidance_scale: typing.Optional[float] = OMIT,
        seeds: typing.Optional[typing.Sequence[int]] = OMIT,
        lora_path: typing.Optional[str] = OMIT,
        lora_weight: typing.Optional[float] = OMIT,
        lora_paths: typing.Optional[typing.Sequence[str]] = OMIT,
        lora_weights: typing.Optional[typing.Sequence[float]] = OMIT,
        split_stems: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VoiceAceStepGenerateSongResponse:
        """
        Parameters
        ----------
        prompt : str

        lyrics : typing.Optional[str]

        duration_sec : typing.Optional[float]

        infer_step : typing.Optional[int]

        guidance_scale : typing.Optional[float]

        seeds : typing.Optional[typing.Sequence[int]]

        lora_path : typing.Optional[str]

        lora_weight : typing.Optional[float]

        lora_paths : typing.Optional[typing.Sequence[str]]

        lora_weights : typing.Optional[typing.Sequence[float]]

        split_stems : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VoiceAceStepGenerateSongResponse
            Generation result

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.voice.ace_step_generate_song(
            prompt="prompt",
        )
        """
        _response = self._raw_client.ace_step_generate_song(
            prompt=prompt,
            lyrics=lyrics,
            duration_sec=duration_sec,
            infer_step=infer_step,
            guidance_scale=guidance_scale,
            seeds=seeds,
            lora_path=lora_path,
            lora_weight=lora_weight,
            lora_paths=lora_paths,
            lora_weights=lora_weights,
            split_stems=split_stems,
            request_options=request_options,
        )
        return _response.data

    def engine_job_artifact(
        self, job_id: str, file: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[bytes]:
        """
        Parameters
        ----------
        job_id : str

        file : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]
            Audio

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.voice.engine_job_artifact(
            job_id="jobId",
            file="file",
        )
        """
        with self._raw_client.engine_job_artifact(job_id, file, request_options=request_options) as r:
            yield from r.data

    def clap_embed(
        self,
        *,
        input_path: str,
        device: typing.Optional[VoiceClapEmbedRequestDevice] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VoiceClapEmbedResponse:
        """
        Parameters
        ----------
        input_path : str

        device : typing.Optional[VoiceClapEmbedRequestDevice]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VoiceClapEmbedResponse
            Embedding

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.voice.clap_embed(
            input_path="inputPath",
        )
        """
        _response = self._raw_client.clap_embed(input_path=input_path, device=device, request_options=request_options)
        return _response.data

    def engine_command(
        self,
        engine_id: VoiceEngineCommandRequestEngineId,
        command: str,
        *,
        request: typing.Dict[str, typing.Any],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        `command` may be `foo` or `prefix.foo`; without a dot it is prefixed with
        the engine namespace. The body is forwarded verbatim and the sidecar
        reply is returned unchanged.

        Parameters
        ----------
        engine_id : VoiceEngineCommandRequestEngineId

        command : str

        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Sidecar reply

        Examples
        --------
        from fern.voice import VoiceEngineCommandRequestEngineId

        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.voice.engine_command(
            engine_id=VoiceEngineCommandRequestEngineId.DEMUCS,
            command="command",
            request={"key": "value"},
        )
        """
        _response = self._raw_client.engine_command(
            engine_id, command, request=request, request_options=request_options
        )
        return _response.data

    def analyze_staged_sample(
        self,
        staged_id: str,
        *,
        expected_text: typing.Optional[str] = OMIT,
        language: typing.Optional[str] = OMIT,
        intent: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        staged_id : str

        expected_text : typing.Optional[str]

        language : typing.Optional[str]

        intent : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Sidecar analysis result

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.voice.analyze_staged_sample(
            staged_id="stagedId",
        )
        """
        _response = self._raw_client.analyze_staged_sample(
            staged_id, expected_text=expected_text, language=language, intent=intent, request_options=request_options
        )
        return _response.data

    def analyze_sample(
        self,
        id: str,
        n: int,
        *,
        expected_text: typing.Optional[str] = OMIT,
        language: typing.Optional[str] = OMIT,
        intent: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        id : str

        n : int

        expected_text : typing.Optional[str]

        language : typing.Optional[str]

        intent : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Sidecar analysis result

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.voice.analyze_sample(
            id="id",
            n=1,
        )
        """
        _response = self._raw_client.analyze_sample(
            id, n, expected_text=expected_text, language=language, intent=intent, request_options=request_options
        )
        return _response.data

    def pitch_coverage(
        self,
        *,
        staged_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        voice_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        At least one of a non-empty `stagedIds` or `voiceId` is required.

        Parameters
        ----------
        staged_ids : typing.Optional[typing.Sequence[str]]

        voice_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Sidecar coverage result

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.voice.pitch_coverage()
        """
        _response = self._raw_client.pitch_coverage(
            staged_ids=staged_ids, voice_id=voice_id, request_options=request_options
        )
        return _response.data

    def get_voice(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> VoiceMeta:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VoiceMeta
            Voice

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.voice.get_voice(
            id="id",
        )
        """
        _response = self._raw_client.get_voice(id, request_options=request_options)
        return _response.data

    def delete_voice(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Ok:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Ok
            Deleted

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.voice.delete_voice(
            id="id",
        )
        """
        _response = self._raw_client.delete_voice(id, request_options=request_options)
        return _response.data

    def append_samples(
        self, id: str, *, staged_ids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> VoiceMeta:
        """
        Parameters
        ----------
        id : str

        staged_ids : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VoiceMeta
            Updated voice

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.voice.append_samples(
            id="id",
            staged_ids=["stagedIds"],
        )
        """
        _response = self._raw_client.append_samples(id, staged_ids=staged_ids, request_options=request_options)
        return _response.data

    def get_reference(
        self, id: str, *, range: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[bytes]:
        """
        Parameters
        ----------
        id : str

        range : typing.Optional[str]
            HTTP byte range, e.g. `bytes=0-`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]
            WAV audio (range-aware)

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.voice.get_reference(
            id="id",
        )
        """
        with self._raw_client.get_reference(id, range=range, request_options=request_options) as r:
            yield from r.data

    def set_reference(
        self, id: str, *, sample_index: int, request_options: typing.Optional[RequestOptions] = None
    ) -> VoiceMeta:
        """
        Parameters
        ----------
        id : str

        sample_index : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VoiceMeta
            Updated voice

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.voice.set_reference(
            id="id",
            sample_index=1,
        )
        """
        _response = self._raw_client.set_reference(id, sample_index=sample_index, request_options=request_options)
        return _response.data

    def rename(self, id: str, *, name: str, request_options: typing.Optional[RequestOptions] = None) -> VoiceMeta:
        """
        Parameters
        ----------
        id : str

        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VoiceMeta
            Updated voice

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.voice.rename(
            id="id",
            name="name",
        )
        """
        _response = self._raw_client.rename(id, name=name, request_options=request_options)
        return _response.data

    def get_sample(
        self,
        id: str,
        n: int,
        *,
        range: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[bytes]:
        """
        Parameters
        ----------
        id : str

        n : int

        range : typing.Optional[str]
            HTTP byte range, e.g. `bytes=0-`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]
            WAV audio (range-aware)

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.voice.get_sample(
            id="id",
            n=1,
        )
        """
        with self._raw_client.get_sample(id, n, range=range, request_options=request_options) as r:
            yield from r.data

    def synthesize(
        self,
        id: str,
        *,
        text: str,
        language: typing.Optional[str] = OMIT,
        engine: typing.Optional[VoiceEngine] = OMIT,
        speed: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VoiceRenderResult:
        """
        Parameters
        ----------
        id : str

        text : str

        language : typing.Optional[str]

        engine : typing.Optional[VoiceEngine]

        speed : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VoiceRenderResult
            Render

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.voice.synthesize(
            id="id",
            text="text",
        )
        """
        _response = self._raw_client.synthesize(
            id, text=text, language=language, engine=engine, speed=speed, request_options=request_options
        )
        return _response.data

    def sing(
        self,
        id: str,
        *,
        text: str,
        melody: typing.Sequence[VoiceSingRequestMelodyItem],
        language: typing.Optional[str] = OMIT,
        engine: typing.Optional[VoiceEngine] = OMIT,
        tempo: typing.Optional[float] = OMIT,
        polish: typing.Optional[bool] = OMIT,
        vibrato_cents: typing.Optional[float] = OMIT,
        vibrato_rate_hz: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VoiceRenderResult:
        """
        Parameters
        ----------
        id : str

        text : str

        melody : typing.Sequence[VoiceSingRequestMelodyItem]

        language : typing.Optional[str]

        engine : typing.Optional[VoiceEngine]

        tempo : typing.Optional[float]
            BPM; honoured only between 20 and 400.

        polish : typing.Optional[bool]

        vibrato_cents : typing.Optional[float]

        vibrato_rate_hz : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VoiceRenderResult
            Render

        Examples
        --------
        from fern.voice import VoiceSingRequestMelodyItem

        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.voice.sing(
            id="id",
            text="text",
            melody=[
                VoiceSingRequestMelodyItem(
                    beat=1.1,
                    duration_beats=1.1,
                    midi_pitch=1.1,
                )
            ],
        )
        """
        _response = self._raw_client.sing(
            id,
            text=text,
            melody=melody,
            language=language,
            engine=engine,
            tempo=tempo,
            polish=polish,
            vibrato_cents=vibrato_cents,
            vibrato_rate_hz=vibrato_rate_hz,
            request_options=request_options,
        )
        return _response.data

    def get_render(
        self,
        id: str,
        render_id: str,
        *,
        range: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[bytes]:
        """
        Parameters
        ----------
        id : str

        render_id : str

        range : typing.Optional[str]
            HTTP byte range, e.g. `bytes=0-`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]
            WAV audio (range-aware)

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.voice.get_render(
            id="id",
            render_id="renderId",
        )
        """
        with self._raw_client.get_render(id, render_id, range=range, request_options=request_options) as r:
            yield from r.data


class AsyncVoiceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawVoiceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawVoiceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawVoiceClient
        """
        return self._raw_client

    async def synthesize_voice(
        self,
        *,
        text: str,
        voice: typing.Optional[SynthesizeVoiceRequestVoice] = OMIT,
        rate: typing.Optional[float] = OMIT,
        pitch_semitones: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[bytes]:
        """
        Parameters
        ----------
        text : str

        voice : typing.Optional[SynthesizeVoiceRequestVoice]

        rate : typing.Optional[float]

        pitch_semitones : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]
            WAV audio

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.voice.synthesize_voice(
                text="text",
            )


        asyncio.run(main())
        """
        async with self._raw_client.synthesize_voice(
            text=text, voice=voice, rate=rate, pitch_semitones=pitch_semitones, request_options=request_options
        ) as r:
            async for _chunk in r.data:
                yield _chunk

    async def sing_voice(
        self,
        *,
        text: str,
        melody: typing.Sequence[SingVoiceRequestMelodyItem],
        voice: typing.Optional[SingVoiceRequestVoice] = OMIT,
        tempo: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[bytes]:
        """
        Parameters
        ----------
        text : str

        melody : typing.Sequence[SingVoiceRequestMelodyItem]

        voice : typing.Optional[SingVoiceRequestVoice]

        tempo : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]
            WAV audio

        Examples
        --------
        import asyncio

        from fern.voice import SingVoiceRequestMelodyItem

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.voice.sing_voice(
                text="text",
                melody=[SingVoiceRequestMelodyItem(), SingVoiceRequestMelodyItem()],
            )


        asyncio.run(main())
        """
        async with self._raw_client.sing_voice(
            text=text, melody=melody, voice=voice, tempo=tempo, request_options=request_options
        ) as r:
            async for _chunk in r.data:
                yield _chunk

    async def stage_sample(
        self, *, request: bytes, request_options: typing.Optional[RequestOptions] = None
    ) -> VoiceStageSampleResponse:
        """
        Any container ffmpeg can read. Body limit 25 MB; staged clips expire after one hour.

        Parameters
        ----------
        request : bytes

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VoiceStageSampleResponse
            Staged clip

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.voice.stage_sample(
                request="string",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.stage_sample(request=request, request_options=request_options)
        return _response.data

    async def list_voices(self, *, request_options: typing.Optional[RequestOptions] = None) -> VoiceListVoicesResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VoiceListVoicesResponse
            Voices

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.voice.list_voices()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_voices(request_options=request_options)
        return _response.data

    async def create_voice(
        self,
        *,
        staged_ids: typing.Sequence[str],
        name: typing.Optional[str] = OMIT,
        engine: typing.Optional[VoiceEngine] = OMIT,
        language: typing.Optional[str] = OMIT,
        notes: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VoiceMeta:
        """
        Parameters
        ----------
        staged_ids : typing.Sequence[str]

        name : typing.Optional[str]

        engine : typing.Optional[VoiceEngine]

        language : typing.Optional[str]

        notes : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VoiceMeta
            Created voice

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.voice.create_voice(
                staged_ids=["stagedIds"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_voice(
            staged_ids=staged_ids,
            name=name,
            engine=engine,
            language=language,
            notes=notes,
            request_options=request_options,
        )
        return _response.data

    async def health(self, *, request_options: typing.Optional[RequestOptions] = None) -> VoiceHealth:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VoiceHealth
            Health

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.voice.health()


        asyncio.run(main())
        """
        _response = await self._raw_client.health(request_options=request_options)
        return _response.data

    async def list_engines(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VoiceListEnginesResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VoiceListEnginesResponse
            Engines

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.voice.list_engines()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_engines(request_options=request_options)
        return _response.data

    async def demucs_separate(
        self,
        *,
        input_path: str,
        model: typing.Optional[str] = OMIT,
        two_stems: typing.Optional[bool] = OMIT,
        stems: typing.Optional[str] = OMIT,
        mp3: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VoiceDemucsSeparateResponse:
        """
        Parameters
        ----------
        input_path : str

        model : typing.Optional[str]

        two_stems : typing.Optional[bool]

        stems : typing.Optional[str]

        mp3 : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VoiceDemucsSeparateResponse
            Separation result

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.voice.demucs_separate(
                input_path="inputPath",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.demucs_separate(
            input_path=input_path,
            model=model,
            two_stems=two_stems,
            stems=stems,
            mp3=mp3,
            request_options=request_options,
        )
        return _response.data

    async def rvc_list_models(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VoiceRvcListModelsResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VoiceRvcListModelsResponse
            Models

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.voice.rvc_list_models()


        asyncio.run(main())
        """
        _response = await self._raw_client.rvc_list_models(request_options=request_options)
        return _response.data

    async def rvc_convert(
        self,
        *,
        model_id: str,
        input_path: typing.Optional[str] = OMIT,
        input_staged_id: typing.Optional[str] = OMIT,
        pitch_semitones: typing.Optional[float] = OMIT,
        index_rate: typing.Optional[float] = OMIT,
        f0method: typing.Optional[str] = OMIT,
        protect: typing.Optional[float] = OMIT,
        filter_radius: typing.Optional[float] = OMIT,
        isolate_vocals_first: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VoiceRvcConvertResponse:
        """
        One of `inputPath` or `inputStagedId` is required.

        Parameters
        ----------
        model_id : str

        input_path : typing.Optional[str]

        input_staged_id : typing.Optional[str]

        pitch_semitones : typing.Optional[float]

        index_rate : typing.Optional[float]

        f0method : typing.Optional[str]

        protect : typing.Optional[float]

        filter_radius : typing.Optional[float]

        isolate_vocals_first : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VoiceRvcConvertResponse
            Conversion result

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.voice.rvc_convert(
                model_id="modelId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.rvc_convert(
            model_id=model_id,
            input_path=input_path,
            input_staged_id=input_staged_id,
            pitch_semitones=pitch_semitones,
            index_rate=index_rate,
            f0method=f0method,
            protect=protect,
            filter_radius=filter_radius,
            isolate_vocals_first=isolate_vocals_first,
            request_options=request_options,
        )
        return _response.data

    async def ace_step_list_loras(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VoiceAceStepListLorasResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VoiceAceStepListLorasResponse
            LoRAs

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.voice.ace_step_list_loras()


        asyncio.run(main())
        """
        _response = await self._raw_client.ace_step_list_loras(request_options=request_options)
        return _response.data

    async def ace_step_generate_song(
        self,
        *,
        prompt: str,
        lyrics: typing.Optional[str] = OMIT,
        duration_sec: typing.Optional[float] = OMIT,
        infer_step: typing.Optional[int] = OMIT,
        guidance_scale: typing.Optional[float] = OMIT,
        seeds: typing.Optional[typing.Sequence[int]] = OMIT,
        lora_path: typing.Optional[str] = OMIT,
        lora_weight: typing.Optional[float] = OMIT,
        lora_paths: typing.Optional[typing.Sequence[str]] = OMIT,
        lora_weights: typing.Optional[typing.Sequence[float]] = OMIT,
        split_stems: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VoiceAceStepGenerateSongResponse:
        """
        Parameters
        ----------
        prompt : str

        lyrics : typing.Optional[str]

        duration_sec : typing.Optional[float]

        infer_step : typing.Optional[int]

        guidance_scale : typing.Optional[float]

        seeds : typing.Optional[typing.Sequence[int]]

        lora_path : typing.Optional[str]

        lora_weight : typing.Optional[float]

        lora_paths : typing.Optional[typing.Sequence[str]]

        lora_weights : typing.Optional[typing.Sequence[float]]

        split_stems : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VoiceAceStepGenerateSongResponse
            Generation result

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.voice.ace_step_generate_song(
                prompt="prompt",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ace_step_generate_song(
            prompt=prompt,
            lyrics=lyrics,
            duration_sec=duration_sec,
            infer_step=infer_step,
            guidance_scale=guidance_scale,
            seeds=seeds,
            lora_path=lora_path,
            lora_weight=lora_weight,
            lora_paths=lora_paths,
            lora_weights=lora_weights,
            split_stems=split_stems,
            request_options=request_options,
        )
        return _response.data

    async def engine_job_artifact(
        self, job_id: str, file: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[bytes]:
        """
        Parameters
        ----------
        job_id : str

        file : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]
            Audio

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.voice.engine_job_artifact(
                job_id="jobId",
                file="file",
            )


        asyncio.run(main())
        """
        async with self._raw_client.engine_job_artifact(job_id, file, request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk

    async def clap_embed(
        self,
        *,
        input_path: str,
        device: typing.Optional[VoiceClapEmbedRequestDevice] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VoiceClapEmbedResponse:
        """
        Parameters
        ----------
        input_path : str

        device : typing.Optional[VoiceClapEmbedRequestDevice]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VoiceClapEmbedResponse
            Embedding

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.voice.clap_embed(
                input_path="inputPath",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.clap_embed(
            input_path=input_path, device=device, request_options=request_options
        )
        return _response.data

    async def engine_command(
        self,
        engine_id: VoiceEngineCommandRequestEngineId,
        command: str,
        *,
        request: typing.Dict[str, typing.Any],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        `command` may be `foo` or `prefix.foo`; without a dot it is prefixed with
        the engine namespace. The body is forwarded verbatim and the sidecar
        reply is returned unchanged.

        Parameters
        ----------
        engine_id : VoiceEngineCommandRequestEngineId

        command : str

        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Sidecar reply

        Examples
        --------
        import asyncio

        from fern.voice import VoiceEngineCommandRequestEngineId

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.voice.engine_command(
                engine_id=VoiceEngineCommandRequestEngineId.DEMUCS,
                command="command",
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.engine_command(
            engine_id, command, request=request, request_options=request_options
        )
        return _response.data

    async def analyze_staged_sample(
        self,
        staged_id: str,
        *,
        expected_text: typing.Optional[str] = OMIT,
        language: typing.Optional[str] = OMIT,
        intent: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        staged_id : str

        expected_text : typing.Optional[str]

        language : typing.Optional[str]

        intent : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Sidecar analysis result

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.voice.analyze_staged_sample(
                staged_id="stagedId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.analyze_staged_sample(
            staged_id, expected_text=expected_text, language=language, intent=intent, request_options=request_options
        )
        return _response.data

    async def analyze_sample(
        self,
        id: str,
        n: int,
        *,
        expected_text: typing.Optional[str] = OMIT,
        language: typing.Optional[str] = OMIT,
        intent: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        id : str

        n : int

        expected_text : typing.Optional[str]

        language : typing.Optional[str]

        intent : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Sidecar analysis result

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.voice.analyze_sample(
                id="id",
                n=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.analyze_sample(
            id, n, expected_text=expected_text, language=language, intent=intent, request_options=request_options
        )
        return _response.data

    async def pitch_coverage(
        self,
        *,
        staged_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        voice_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        At least one of a non-empty `stagedIds` or `voiceId` is required.

        Parameters
        ----------
        staged_ids : typing.Optional[typing.Sequence[str]]

        voice_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Sidecar coverage result

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.voice.pitch_coverage()


        asyncio.run(main())
        """
        _response = await self._raw_client.pitch_coverage(
            staged_ids=staged_ids, voice_id=voice_id, request_options=request_options
        )
        return _response.data

    async def get_voice(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> VoiceMeta:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VoiceMeta
            Voice

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.voice.get_voice(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_voice(id, request_options=request_options)
        return _response.data

    async def delete_voice(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Ok:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Ok
            Deleted

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.voice.delete_voice(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_voice(id, request_options=request_options)
        return _response.data

    async def append_samples(
        self, id: str, *, staged_ids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> VoiceMeta:
        """
        Parameters
        ----------
        id : str

        staged_ids : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VoiceMeta
            Updated voice

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.voice.append_samples(
                id="id",
                staged_ids=["stagedIds"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.append_samples(id, staged_ids=staged_ids, request_options=request_options)
        return _response.data

    async def get_reference(
        self, id: str, *, range: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[bytes]:
        """
        Parameters
        ----------
        id : str

        range : typing.Optional[str]
            HTTP byte range, e.g. `bytes=0-`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]
            WAV audio (range-aware)

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.voice.get_reference(
                id="id",
            )


        asyncio.run(main())
        """
        async with self._raw_client.get_reference(id, range=range, request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk

    async def set_reference(
        self, id: str, *, sample_index: int, request_options: typing.Optional[RequestOptions] = None
    ) -> VoiceMeta:
        """
        Parameters
        ----------
        id : str

        sample_index : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VoiceMeta
            Updated voice

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.voice.set_reference(
                id="id",
                sample_index=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_reference(id, sample_index=sample_index, request_options=request_options)
        return _response.data

    async def rename(self, id: str, *, name: str, request_options: typing.Optional[RequestOptions] = None) -> VoiceMeta:
        """
        Parameters
        ----------
        id : str

        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VoiceMeta
            Updated voice

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.voice.rename(
                id="id",
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.rename(id, name=name, request_options=request_options)
        return _response.data

    async def get_sample(
        self,
        id: str,
        n: int,
        *,
        range: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[bytes]:
        """
        Parameters
        ----------
        id : str

        n : int

        range : typing.Optional[str]
            HTTP byte range, e.g. `bytes=0-`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]
            WAV audio (range-aware)

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.voice.get_sample(
                id="id",
                n=1,
            )


        asyncio.run(main())
        """
        async with self._raw_client.get_sample(id, n, range=range, request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk

    async def synthesize(
        self,
        id: str,
        *,
        text: str,
        language: typing.Optional[str] = OMIT,
        engine: typing.Optional[VoiceEngine] = OMIT,
        speed: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VoiceRenderResult:
        """
        Parameters
        ----------
        id : str

        text : str

        language : typing.Optional[str]

        engine : typing.Optional[VoiceEngine]

        speed : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VoiceRenderResult
            Render

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.voice.synthesize(
                id="id",
                text="text",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.synthesize(
            id, text=text, language=language, engine=engine, speed=speed, request_options=request_options
        )
        return _response.data

    async def sing(
        self,
        id: str,
        *,
        text: str,
        melody: typing.Sequence[VoiceSingRequestMelodyItem],
        language: typing.Optional[str] = OMIT,
        engine: typing.Optional[VoiceEngine] = OMIT,
        tempo: typing.Optional[float] = OMIT,
        polish: typing.Optional[bool] = OMIT,
        vibrato_cents: typing.Optional[float] = OMIT,
        vibrato_rate_hz: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VoiceRenderResult:
        """
        Parameters
        ----------
        id : str

        text : str

        melody : typing.Sequence[VoiceSingRequestMelodyItem]

        language : typing.Optional[str]

        engine : typing.Optional[VoiceEngine]

        tempo : typing.Optional[float]
            BPM; honoured only between 20 and 400.

        polish : typing.Optional[bool]

        vibrato_cents : typing.Optional[float]

        vibrato_rate_hz : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VoiceRenderResult
            Render

        Examples
        --------
        import asyncio

        from fern.voice import VoiceSingRequestMelodyItem

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.voice.sing(
                id="id",
                text="text",
                melody=[
                    VoiceSingRequestMelodyItem(
                        beat=1.1,
                        duration_beats=1.1,
                        midi_pitch=1.1,
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sing(
            id,
            text=text,
            melody=melody,
            language=language,
            engine=engine,
            tempo=tempo,
            polish=polish,
            vibrato_cents=vibrato_cents,
            vibrato_rate_hz=vibrato_rate_hz,
            request_options=request_options,
        )
        return _response.data

    async def get_render(
        self,
        id: str,
        render_id: str,
        *,
        range: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[bytes]:
        """
        Parameters
        ----------
        id : str

        render_id : str

        range : typing.Optional[str]
            HTTP byte range, e.g. `bytes=0-`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]
            WAV audio (range-aware)

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.voice.get_render(
                id="id",
                render_id="renderId",
            )


        asyncio.run(main())
        """
        async with self._raw_client.get_render(id, render_id, range=range, request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk

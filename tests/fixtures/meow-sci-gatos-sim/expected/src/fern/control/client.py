

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.action_key import ActionKey
from .raw_client import AsyncRawControlClient, RawControlClient
from .types.submit_command_response import SubmitCommandResponse


OMIT = typing.cast(typing.Any, ...)


class ControlClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawControlClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawControlClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawControlClient
        """
        return self._raw_client

    def submit_command(
        self,
        *,
        vessel_id: str,
        action: ActionKey,
        ordinal: typing.Optional[int] = OMIT,
        value: typing.Optional[float] = OMIT,
        values: typing.Optional[typing.Sequence[float]] = OMIT,
        token: typing.Optional[str] = OMIT,
        aux: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SubmitCommandResponse:
        """
        The single write endpoint for every action. The body is a `SimCommand`. The call is
        synchronous: it submits the command to the game-thread queue and waits for the outcome
        (subject to the configured command timeout). `debug.*` actions require the debug namespace to
        be enabled in config, else `403 EACCES`.

        Parameters
        ----------
        vessel_id : str
            Target vehicle id. `vessel` is accepted as an alias key.

        action : ActionKey

        ordinal : typing.Optional[int]
            Module instance index, or `-1` for a vessel-level action.

        value : typing.Optional[float]
            Scalar argument — a `0`/`1` flag, a `0..1` fraction, an unbounded number, or a trigger token (conventionally `1`).

        values : typing.Optional[typing.Sequence[float]]
            Vector argument (e.g. `attitude_target` quaternion `[x,y,z,w]`, `color` `[r,g,b]`, `teleport` `[x,y,z,vx,vy,vz]`, `impulse` `[x,y,z]`).

        token : typing.Optional[str]
            Symbolic-token argument (e.g. an `attitude_mode`/`attitude_frame` name, a `camera.focus`/`control_vessel` target id, the audio clip/channel target, or the `debug.impulse` frame keyword `cci`/`body` — omit for `cci`).

        aux : typing.Optional[str]
            Secondary symbolic argument — `audio.play` uses it for the caller-chosen channel `id=` (omit for an auto `#N` id); `debug.impulse` for the unit keyword `ns`/`dv` (omit for `ns`).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SubmitCommandResponse
            The command succeeded.

        Examples
        --------
        from fern import ActionKey, FernApi

        client = FernApi()
        client.control.submit_command(
            vessel_id="Vessel-1",
            action=ActionKey.VESSEL_IGNITE,
            ordinal=-1,
            value=1.0,
        )
        """
        _response = self._raw_client.submit_command(
            vessel_id=vessel_id,
            action=action,
            ordinal=ordinal,
            value=value,
            values=values,
            token=token,
            aux=aux,
            request_options=request_options,
        )
        return _response.data


class AsyncControlClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawControlClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawControlClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawControlClient
        """
        return self._raw_client

    async def submit_command(
        self,
        *,
        vessel_id: str,
        action: ActionKey,
        ordinal: typing.Optional[int] = OMIT,
        value: typing.Optional[float] = OMIT,
        values: typing.Optional[typing.Sequence[float]] = OMIT,
        token: typing.Optional[str] = OMIT,
        aux: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SubmitCommandResponse:
        """
        The single write endpoint for every action. The body is a `SimCommand`. The call is
        synchronous: it submits the command to the game-thread queue and waits for the outcome
        (subject to the configured command timeout). `debug.*` actions require the debug namespace to
        be enabled in config, else `403 EACCES`.

        Parameters
        ----------
        vessel_id : str
            Target vehicle id. `vessel` is accepted as an alias key.

        action : ActionKey

        ordinal : typing.Optional[int]
            Module instance index, or `-1` for a vessel-level action.

        value : typing.Optional[float]
            Scalar argument — a `0`/`1` flag, a `0..1` fraction, an unbounded number, or a trigger token (conventionally `1`).

        values : typing.Optional[typing.Sequence[float]]
            Vector argument (e.g. `attitude_target` quaternion `[x,y,z,w]`, `color` `[r,g,b]`, `teleport` `[x,y,z,vx,vy,vz]`, `impulse` `[x,y,z]`).

        token : typing.Optional[str]
            Symbolic-token argument (e.g. an `attitude_mode`/`attitude_frame` name, a `camera.focus`/`control_vessel` target id, the audio clip/channel target, or the `debug.impulse` frame keyword `cci`/`body` — omit for `cci`).

        aux : typing.Optional[str]
            Secondary symbolic argument — `audio.play` uses it for the caller-chosen channel `id=` (omit for an auto `#N` id); `debug.impulse` for the unit keyword `ns`/`dv` (omit for `ns`).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SubmitCommandResponse
            The command succeeded.

        Examples
        --------
        import asyncio

        from fern import ActionKey, AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.control.submit_command(
                vessel_id="Vessel-1",
                action=ActionKey.VESSEL_IGNITE,
                ordinal=-1,
                value=1.0,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.submit_command(
            vessel_id=vessel_id,
            action=action,
            ordinal=ordinal,
            value=value,
            values=values,
            token=token,
            aux=aux,
            request_options=request_options,
        )
        return _response.data

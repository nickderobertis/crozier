

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.effort_levels import EffortLevels
from .raw_client import AsyncRawEffortClient, RawEffortClient


class EffortClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawEffortClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawEffortClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawEffortClient
        """
        return self._raw_client

    def list_effort_levels(self, *, request_options: typing.Optional[RequestOptions] = None) -> EffortLevels:
        """
        The three Effort levels, least effort first, as the caller would be answered on each now. A level is asked for by its routed name wherever a session's model is named: an agent's `spec.model.name`, or the `model.name` of a session's model change. `available` says whether a message sent on the level now would be routed for the caller; when it would not, `reason` is the refusal that message would get. `next` says what the next turn on an available level costs: nothing while the level runs a free model, and credit from the wallet of the caller's context otherwise. In a person's own context Quick runs its free models first and, when none can answer, its cheapest model with a price, charged to the caller's wallet like any other level, so its `next.charge` there is `none` while a free model would run and `credit` otherwise; that model is among its `models`. `models` lists the models the level may run for the caller, in its order of preference; a session runs one of them alone when its model is given the routed name `tier/<id>/<model>`, for example `tier/thorough/deepseek/deepseek-v4-flash`, which keeps the level's reasoning and free turns and is refused `model_tier_model_not_in_level` for a model the level does not list for the caller. The name a person reads for a model is the one `GET /v1/account/data/models` declares. `auto` is present while the installation offers Auto, the routed name `tier/auto`, which picks Quick or Thorough for each message that starts a turn. With `reads` `shape` it picks by length: Quick for a message under 600 characters with no file and no link after a turn that ran no tool, Thorough otherwise. With `reads` `message` it picks by what the message asks, and by length wherever that cannot be read in time. A message with a file or an image, any message after one in the same session, and a message after a turn that ran a tool run at least at Thorough. With `reads` `message`, so does a message that names a service the person connected, such as Gmail or GitHub, and a message that reads or acts on a connected service counts as Thorough work whether or not it names it. Auto never runs Sustained by itself: with `asks` holding `sustained`, a message that looks like a long task and says its client can ask (`askable: true` on the message) is refused `auto_asks_before_sustained` with `limits.suggest`, `tier/sustained`, and `limits.ask`, a token; the client runs it on Sustained by changing the session's model to `tier/sustained` and sending it again, or on Auto, at Thorough, by sending it again with `answers` set to the token. Any other such message runs at Thorough; a session moves down from Thorough only once it has been quiet for a few minutes, and a level that cannot run for the sender is passed over for the other. Each answer on Auto records the level it ran at: the session's model carries it as `route`, in the session and in `session.model_changed`. `tier/auto/<model>` is refused `model_tier_unknown`, since Auto names no model. The answer is computed for each call, counts no turn and posts no credit. Two calls a moment apart may differ. Members are only ever added to a level.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EffortLevels
            The Effort levels.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.effort.list_effort_levels()
        """
        _response = self._raw_client.list_effort_levels(request_options=request_options)
        return _response.data


class AsyncEffortClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawEffortClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawEffortClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawEffortClient
        """
        return self._raw_client

    async def list_effort_levels(self, *, request_options: typing.Optional[RequestOptions] = None) -> EffortLevels:
        """
        The three Effort levels, least effort first, as the caller would be answered on each now. A level is asked for by its routed name wherever a session's model is named: an agent's `spec.model.name`, or the `model.name` of a session's model change. `available` says whether a message sent on the level now would be routed for the caller; when it would not, `reason` is the refusal that message would get. `next` says what the next turn on an available level costs: nothing while the level runs a free model, and credit from the wallet of the caller's context otherwise. In a person's own context Quick runs its free models first and, when none can answer, its cheapest model with a price, charged to the caller's wallet like any other level, so its `next.charge` there is `none` while a free model would run and `credit` otherwise; that model is among its `models`. `models` lists the models the level may run for the caller, in its order of preference; a session runs one of them alone when its model is given the routed name `tier/<id>/<model>`, for example `tier/thorough/deepseek/deepseek-v4-flash`, which keeps the level's reasoning and free turns and is refused `model_tier_model_not_in_level` for a model the level does not list for the caller. The name a person reads for a model is the one `GET /v1/account/data/models` declares. `auto` is present while the installation offers Auto, the routed name `tier/auto`, which picks Quick or Thorough for each message that starts a turn. With `reads` `shape` it picks by length: Quick for a message under 600 characters with no file and no link after a turn that ran no tool, Thorough otherwise. With `reads` `message` it picks by what the message asks, and by length wherever that cannot be read in time. A message with a file or an image, any message after one in the same session, and a message after a turn that ran a tool run at least at Thorough. With `reads` `message`, so does a message that names a service the person connected, such as Gmail or GitHub, and a message that reads or acts on a connected service counts as Thorough work whether or not it names it. Auto never runs Sustained by itself: with `asks` holding `sustained`, a message that looks like a long task and says its client can ask (`askable: true` on the message) is refused `auto_asks_before_sustained` with `limits.suggest`, `tier/sustained`, and `limits.ask`, a token; the client runs it on Sustained by changing the session's model to `tier/sustained` and sending it again, or on Auto, at Thorough, by sending it again with `answers` set to the token. Any other such message runs at Thorough; a session moves down from Thorough only once it has been quiet for a few minutes, and a level that cannot run for the sender is passed over for the other. Each answer on Auto records the level it ran at: the session's model carries it as `route`, in the session and in `session.model_changed`. `tier/auto/<model>` is refused `model_tier_unknown`, since Auto names no model. The answer is computed for each call, counts no turn and posts no credit. Two calls a moment apart may differ. Members are only ever added to a level.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EffortLevels
            The Effort levels.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.effort.list_effort_levels()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_effort_levels(request_options=request_options)
        return _response.data

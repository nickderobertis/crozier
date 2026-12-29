

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ActorTokenBundle(UniversalBaseModel):
    """
    A run's per-role actor tokens plus the engine machine bearer.

    Parameters
    ----------
    tokens:
        Mapping of role identifier (the worker ``agent_id`` or the supervisor
        constant) to that role's engine-minted actor token. A role only ever
        receives its own token via :meth:`actor_token`.
    engine_bearer:
        The machine bearer minted at engine boot, forwarded so a worker's
        authoring bridge can reach the engine. Optional in the wire shape only:
        a run that carries no bearer leaves the bridge unarmed, because the
        bearer is meaningful only paired with the engine origin it was minted
        for. A consumer that resolves its OWN origin may substitute the bearer
        from that same resolution (the executor's run-end session close does);
        a consumer holding a separately-supplied origin must not, since pairing
        a bearer with a foreign origin would misdirect the credential.
    """

    tokens: typing.Optional[typing.Dict[str, str]] = None
    engine_bearer: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

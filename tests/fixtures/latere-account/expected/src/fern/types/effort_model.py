

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .effort_model_charge import EffortModelCharge
from .effort_model_retention import EffortModelRetention


class EffortModel(UniversalBaseModel):
    """
    One model a level lists for the caller, which the routed name `tier/<id>/<name>` chooses.
    """

    available: bool = pydantic.Field()
    """
    Whether a message on the level with this model chosen would run now.
    """

    charge: EffortModelCharge = pydantic.Field()
    """
    `none` for a free model, whose turns count against the level's free turns; `credit` for a model with a price, charged to the wallet of the caller's context.
    """

    free_again_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    With `rate_limited`: when the free turns open again.
    """

    name: str = pydantic.Field()
    """
    The model's name in the catalog.
    """

    provider: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name a person reads for the provider that serves the model, such as `Anthropic` or `OpenRouter`, which tells apart two models of one vendor served two ways. Absent when the catalog names none.
    """

    reason: typing.Optional[str] = pydantic.Field(default=None)
    """
    Present when the model is not available: `zero_retention` while Zero data retention is on for the caller in the token's context and no endpoint that keeps nothing serves the model, `model_tier_model_unavailable` when it cannot run now, `rate_limited` for a free model while the level's free turns are used for now, and `budget_exhausted` while the wallet of the caller's context has spent past its credit.
    """

    retention: typing.Optional[EffortModelRetention] = pydantic.Field(default=None)
    """
    Whether a request on the model can be kept: `none` when no provider that serves it keeps a request, or, while Zero data retention is on, when its requests go only to such providers; `provider` when one may. Absent when not known.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

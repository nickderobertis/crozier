

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .effort_auto import EffortAuto
from .effort_level import EffortLevel
from .effort_levels_zero_retention_by import EffortLevelsZeroRetentionBy


class EffortLevels(UniversalBaseModel):
    auto: typing.Optional[EffortAuto] = None
    levels: typing.List[EffortLevel]
    zero_retention: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether Zero data retention is on for the caller in the token's context: a session's model requests go only to endpoints whose terms keep nothing of them, so every model such an endpoint serves runs and reads `retention: none`, and a model no such endpoint serves reads `available: false` with `reason` `zero_retention`, as does a level with no other. It is on while the context's organization keeps it on, which it does until an owner or an admin turns it off, or while the caller turned on their own; the stricter of the two holds. A session that took it keeps it until the session ends.
    """

    zero_retention_by: typing.Optional[EffortLevelsZeroRetentionBy] = pydantic.Field(default=None)
    """
    Present while `zero_retention` is `true`: who holds it on. `organization` while the context's organization keeps it on, whether or not the caller turned on their own; the caller cannot turn it off for themselves there. `person` while only the caller's own setting holds it.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

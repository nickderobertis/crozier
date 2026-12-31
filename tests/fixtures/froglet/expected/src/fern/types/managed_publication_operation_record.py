

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .managed_publication_capsule import ManagedPublicationCapsule
from .managed_publication_plan import ManagedPublicationPlan


class ManagedPublicationOperationRecord(UniversalBaseModel):
    """
    Durable compare-and-swap operation record containing canonical plan, operation evidence, optional capsule, state version, and creation time.
    """

    plan: ManagedPublicationPlan
    operation: typing.Dict[str, typing.Any]
    capsule: typing.Optional[ManagedPublicationCapsule] = None
    state_version: int
    created_at_epoch_seconds: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ManagedPublicationPlan(UniversalBaseModel):
    """
    `froglet.managed-publication.plan.v1`; its hash binds the package, target/profile, Provider identity, public URL, portable desired state, operator plans, compensation, and recurring-cost disclosure.
    """

    plan_hash: str
    payload: typing.Dict[str, typing.Any]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

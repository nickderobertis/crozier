

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PlanEntry(UniversalBaseModel):
    """
    A single entry in the agent's execution plan.

    Fields use plain ``str`` so the domain layer stays free of wire-protocol
    enum imports.  Values correspond to ``PlanEntryStatus`` / ``PlanEntryPriority``
    members defined in ``api.schemas.enums``.
    """

    content: str
    status: typing.Optional[str] = None
    priority: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

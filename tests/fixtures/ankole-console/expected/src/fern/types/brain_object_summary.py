

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class BrainObjectSummary(UniversalBaseModel):
    deleted_at: typing.Optional[str] = None
    effective_date: typing.Optional[str] = None
    emotional_weight: typing.Optional[float] = None
    library_managed: typing.Optional[bool] = pydantic.Field(default=None)
    """
    True when a Brain Source owns the body projection. The detail endpoint gives the exact edit block reason.
    """

    slug: str
    subtype: typing.Optional[str] = None
    title: str
    type: str
    updated_at: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

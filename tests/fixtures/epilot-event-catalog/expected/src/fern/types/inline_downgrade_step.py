

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class InlineDowngradeStep(UniversalBaseModel):
    """
    One step of an event's inline `_downgrades` chain. Maps the current-version payload to the previous version via a JSONata expression. Stamped by Event Catalog at publish time; executed by consumers during walk-back, never by EC itself.
    """

    to: str = pydantic.Field()
    """
    Version label this step downgrades to (the previous version).
    """

    jsonata: str = pydantic.Field()
    """
    JSONata expression mapping the current-shape payload to the previous-shape payload.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .filterable_knob_type import FilterableKnobType


class FilterableKnob(UniversalBaseModel):
    """
    One knob the runs list can filter on.

    ``enum_values`` is populated only for :attr:`FilterableKnobType.ENUM`, and
    is the full set of values the knob accepts.

    ``nullable`` says the knob may be left unset, so a filter control should
    offer "not set" alongside the values. A run recording null there is still
    filterable, with ``null`` as the value a condition compares against.
    """

    name: str
    knob_type: FilterableKnobType
    enum_values: typing.Optional[typing.List[str]] = None
    nullable: bool

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

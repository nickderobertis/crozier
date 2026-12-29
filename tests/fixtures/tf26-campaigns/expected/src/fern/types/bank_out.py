

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class BankOut(UniversalBaseModel):
    """
    One bank, what it publishes, and what is currently down.

    `publishes` and `maintenance` are different absences and are reported
    separately: a bank that does not sell car finance and a bank whose car
    finance endpoint is broken this morning must never look alike in the UI.
    """

    name: str = pydantic.Field()
    """
    The key every other endpoint takes.
    """

    display_name: str
    publishes: typing.List[str]
    finance_input_capabilities: typing.Optional[typing.List[str]] = None
    maintenance: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Capabilities the last health check found failing.
    """

    notes: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

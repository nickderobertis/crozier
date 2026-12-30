

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Office(UniversalBaseModel):
    id: str = pydantic.Field()
    """
    The unique identifier of the office.
    """

    name: str = pydantic.Field()
    """
    The name of the office.
    """

    address: typing.Optional[str] = pydantic.Field(default=None)
    """
    The address of the office.
    """

    city: typing.Optional[str] = pydantic.Field(default=None)
    """
    The city where the office is located.
    """

    state: typing.Optional[str] = pydantic.Field(default=None)
    """
    The state where the office is located.
    """

    zip: typing.Optional[str] = pydantic.Field(default=None)
    """
    The ZIP code of the office location.
    """

    latitude: float = pydantic.Field()
    """
    The latitude coordinate of the office location.
    """

    longitude: float = pydantic.Field()
    """
    The longitude coordinate of the office location.
    """

    open: typing.Optional[str] = pydantic.Field(default=None)
    """
    The opening time of the office.
    """

    close: typing.Optional[str] = pydantic.Field(default=None)
    """
    The closing time of the office.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

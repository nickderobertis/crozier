

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .mount import Mount


class Telescope(UniversalBaseModel):
    name: str
    aperture: float
    mount: typing.Optional[Mount] = pydantic.Field(default=None)
    """
    The mount, or null for a hand-held one.
    """

    retired: typing.Optional[str] = pydantic.Field(default=None)
    """
    When it was retired.
    """

    reserved: typing.Optional[typing.Any] = pydantic.Field(default=None)
    """
    Kept for later use.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

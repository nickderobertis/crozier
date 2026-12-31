

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Extensions(UniversalBaseModel):
    enabled: typing.Optional[bool] = None
    id: typing.Optional[str] = None
    folder: typing.Optional[str] = None
    source: typing.Optional[str] = None
    bundle: typing.Optional[str] = pydantic.Field(default=None)
    """
    Name of the bundle the extension is in.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

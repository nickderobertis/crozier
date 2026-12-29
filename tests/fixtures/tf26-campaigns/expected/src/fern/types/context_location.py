

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ContextLocation(UniversalBaseModel):
    """
    Where on the page a piece of attached context came from.
    """

    path: typing.Optional[str] = None
    page: typing.Optional[str] = None
    section: typing.Optional[str] = None
    table: typing.Optional[str] = None
    about: typing.Optional[str] = None
    row: typing.Optional[str] = None
    column: typing.Optional[str] = None
    kind: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

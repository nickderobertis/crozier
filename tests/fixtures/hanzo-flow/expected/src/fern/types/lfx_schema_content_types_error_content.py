

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .header_dict import HeaderDict


class LfxSchemaContentTypesErrorContent(UniversalBaseModel):
    """
    Content type for error messages.
    """

    duration: typing.Optional[int] = None
    header: typing.Optional[HeaderDict] = None
    component: typing.Optional[str] = None
    field: typing.Optional[str] = None
    reason: typing.Optional[str] = None
    solution: typing.Optional[str] = None
    traceback: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

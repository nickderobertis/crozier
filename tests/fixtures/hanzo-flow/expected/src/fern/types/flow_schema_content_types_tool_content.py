

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .header_dict import HeaderDict


class FlowSchemaContentTypesToolContent(UniversalBaseModel):
    """
    Content type for tool start content.
    """

    duration: typing.Optional[int] = None
    header: typing.Optional[HeaderDict] = None
    name: typing.Optional[str] = None
    input: typing.Optional[typing.Dict[str, typing.Any]] = None
    output: typing.Optional[typing.Any] = None
    error: typing.Optional[typing.Any] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

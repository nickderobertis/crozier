

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GetAlertModifiersResponseItem(UniversalBaseModel):
    modifier_id: typing.Optional[str] = None
    name: typing.Optional[str] = None
    display: typing.Optional[str] = None
    display_short: typing.Optional[str] = None
    type: typing.Optional[str] = None
    format: typing.Optional[str] = None
    operand_index: typing.Optional[int] = None
    target_types: typing.Optional[typing.List[str]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

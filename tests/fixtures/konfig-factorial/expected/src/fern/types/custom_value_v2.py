

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class CustomValueV2(UniversalBaseModel):
    id: typing.Optional[int] = None
    label: typing.Optional[str] = None
    value: typing.Optional[str] = None
    field_id: typing.Optional[int] = None
    slug_id: typing.Optional[int] = None
    slug_name: typing.Optional[str] = None
    required: typing.Optional[bool] = None
    instance_id: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

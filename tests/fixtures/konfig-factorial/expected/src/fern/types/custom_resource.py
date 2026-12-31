

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class CustomResource(UniversalBaseModel):
    id: typing.Optional[int] = None
    name: typing.Optional[str] = None
    created_at: typing.Optional[str] = None
    topic_name: typing.Optional[str] = None
    custom_resources_topic_id: typing.Optional[int] = None
    reportable: typing.Optional[bool] = None
    hidden: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

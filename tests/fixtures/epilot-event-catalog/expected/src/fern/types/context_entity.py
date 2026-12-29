

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ContextEntity(UniversalBaseModel):
    entity_schema: str = pydantic.Field()
    """
    Schema slug of the context entity
    """

    required: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether this field is required in the event payload
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

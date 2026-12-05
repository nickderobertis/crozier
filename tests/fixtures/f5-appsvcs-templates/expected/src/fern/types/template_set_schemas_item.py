

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class TemplateSetSchemasItem(UniversalBaseModel):
    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    schema name
    """

    hash: typing.Optional[str] = pydantic.Field(default=None)
    """
    A sha256 hash of the schema
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

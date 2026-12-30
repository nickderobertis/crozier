

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .meta_value_type import MetaValueType


class JobMetadataUpdate(UniversalBaseModel):
    metadata: typing.Optional[typing.Dict[str, MetaValueType]] = pydantic.Field(default=None)
    """
    Custom key-value map
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

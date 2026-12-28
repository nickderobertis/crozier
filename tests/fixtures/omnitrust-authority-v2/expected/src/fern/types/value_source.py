

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .source_param import SourceParam
from .value_source_type import ValueSourceType


class ValueSource(UniversalBaseModel):
    """
    Declares how Core resolves the content of an attribute; orthogonal to fieldMapping
    """

    kind: ValueSourceType = pydantic.Field()
    """
    How the attribute value is resolved
    """

    params: typing.Optional[typing.List[SourceParam]] = pydantic.Field(default=None)
    """
    Optional dependency filters that scope the source by other attributes' values
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

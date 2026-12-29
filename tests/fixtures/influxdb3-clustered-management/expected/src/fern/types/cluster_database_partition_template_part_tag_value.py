

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ClusterDatabasePartitionTemplatePartTagValue(UniversalBaseModel):
    """
    A tag value matcher that extracts a string value from the specified tag name

    If a row does not contain a value for the specified tag name, the NULL/missing partition key part `!` is rendered.
    """

    value: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

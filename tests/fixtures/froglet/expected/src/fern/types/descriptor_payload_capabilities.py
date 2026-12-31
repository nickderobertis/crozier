

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class DescriptorPayloadCapabilities(UniversalBaseModel):
    """
    Declared service and execution capabilities.
    """

    service_kinds: typing.Optional[typing.List[str]] = None
    execution_runtimes: typing.Optional[typing.List[str]] = None
    max_concurrent_deals: typing.Optional[int] = pydantic.Field(default=None)
    """
    Maximum concurrent deals the provider will accept. Absent means no declared limit.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

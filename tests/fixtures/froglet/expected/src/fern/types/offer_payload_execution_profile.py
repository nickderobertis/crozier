

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class OfferPayloadExecutionProfile(UniversalBaseModel):
    """
    Resource limits and runtime constraints for this offer.
    """

    runtime: typing.Optional[str] = None
    package_kind: typing.Optional[str] = None
    contract_version: typing.Optional[str] = None
    access_handles: typing.Optional[typing.List[str]] = None
    abi_version: typing.Optional[str] = None
    capabilities: typing.Optional[typing.List[str]] = None
    max_input_bytes: typing.Optional[int] = None
    max_runtime_ms: typing.Optional[int] = None
    max_memory_bytes: typing.Optional[int] = None
    max_output_bytes: typing.Optional[int] = None
    fuel_limit: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

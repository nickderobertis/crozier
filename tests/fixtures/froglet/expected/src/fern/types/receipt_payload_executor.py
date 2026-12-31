

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ReceiptPayloadExecutor(UniversalBaseModel):
    """
    Runtime context in which the workload was executed.
    """

    runtime: typing.Optional[str] = None
    runtime_version: typing.Optional[str] = None
    execution_mode: typing.Optional[str] = None
    attestation_platform: typing.Optional[str] = None
    measurement: typing.Optional[str] = None
    abi_version: typing.Optional[str] = None
    module_hash: typing.Optional[str] = None
    capabilities_granted: typing.Optional[typing.List[str]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

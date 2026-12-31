

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .python_runtime_lock_implementation import PythonRuntimeLockImplementation


class PythonRuntimeLock(UniversalBaseModel):
    implementation: PythonRuntimeLockImplementation
    version: str = pydantic.Field()
    """
    Exact CPython major.minor.patch compatibility identity.
    """

    abi: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

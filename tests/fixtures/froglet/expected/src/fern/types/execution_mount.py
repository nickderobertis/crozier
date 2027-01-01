

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .execution_mount_kind import ExecutionMountKind


class ExecutionMount(UniversalBaseModel):
    handle: str
    kind: ExecutionMountKind = pydantic.Field()
    """
    Runtime records may contain legacy s3. Capability grants remain exact to the record's kind and are not interchangeable aliases.
    """

    read_only: bool
    binding: typing.Optional[str] = pydantic.Field(default=None)
    """
    Provider-resolved binding; omitted from public catalog views.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

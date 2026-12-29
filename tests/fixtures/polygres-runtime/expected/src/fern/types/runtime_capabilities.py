

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class RuntimeCapabilities(UniversalBaseModel):
    pgcontext_installed: bool
    pgcontext_pgvector_version: typing.Optional[str] = None
    pgcontext_source_commit: typing.Optional[str] = None
    pgcontext_version: typing.Optional[str] = None
    pgvector_installed: bool
    pgvector_schema: typing.Optional[str] = None
    pgvector_version: typing.Optional[str] = None
    postgres_major: int
    same_column_bridge: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

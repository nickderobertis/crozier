

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .solver_port_kind import SolverPortKind


class SolverPort(UniversalBaseModel):
    key: str = pydantic.Field()
    """
    port identifier name
    """

    kind: SolverPortKind
    content_schema: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    jsonschema for the port's value. SEE https://json-schema.org
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

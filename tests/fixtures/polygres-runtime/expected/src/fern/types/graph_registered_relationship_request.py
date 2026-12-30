

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GraphRegisteredRelationshipRequest(UniversalBaseModel):
    bidirectional: typing.Optional[bool] = None
    from_column: str
    from_schema: typing.Optional[str] = None
    from_table: str
    label: str
    to_column: str
    to_schema: typing.Optional[str] = None
    to_table: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

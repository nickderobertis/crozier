

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class StatusResultEvidenceEmission(UniversalBaseModel):
    """
    Whether the evidence pipeline is delivering to its store, and what it is holding when it is not. Article 10 makes the pipeline declare its gaps; a store refusing appends holds them where no reader of the chain can see them.
    """

    delivering: bool
    scopes_undelivered: typing.List[str]
    undelivered_records: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

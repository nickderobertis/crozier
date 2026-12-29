

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class EvidenceBar(UniversalBaseModel):
    """
    Whether the card meets the S17 evidence bar; a report below the bar is a rehearsal, not evidence.
    """

    independent_batches: bool
    measured_origin: bool
    met: bool
    min_conditions: typing.Optional[int] = None
    n_conditions: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

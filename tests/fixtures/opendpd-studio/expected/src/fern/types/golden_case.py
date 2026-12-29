

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GoldenCase(UniversalBaseModel):
    """
    One golden vector: inputs, expected outputs and final state, all in the spec's integer formats.
    """

    case_id: str
    description: str
    input_sha256: str
    n_samples: int
    output_sha256: str
    resets_at: typing.Optional[typing.List[int]] = None
    state_sha256: str
    trace_sha256: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

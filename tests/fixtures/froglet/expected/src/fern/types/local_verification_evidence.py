

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class LocalVerificationEvidence(UniversalBaseModel):
    """
    Operational evidence returned after provider-local execution. This is not a Kernel artifact and does not prove public reachability, marketplace listing, or payment settlement.
    """

    input_hash: str = pydantic.Field()
    """
    SHA-256 of the canonical private fixture input; the input itself is not disclosed.
    """

    result_hash: str
    expected_output_matched: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Present only when the fixture supplied an expected output.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

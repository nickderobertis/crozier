

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class LogprobsResultCandidate(UniversalBaseModel):
    """
    A single token and its associated log probability.
    """

    log_probability: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="logProbability"),
        pydantic.Field(
            alias="logProbability",
            description="The log probability of this token. A higher value indicates that the model was more confident in this token. The log probability can be used to assess the relative likelihood of different tokens and to identify when the model is uncertain.",
        ),
    ] = None
    """
    The log probability of this token. A higher value indicates that the model was more confident in this token. The log probability can be used to assess the relative likelihood of different tokens and to identify when the model is uncertain.
    """

    token: typing.Optional[str] = pydantic.Field(default=None)
    """
    The token's string representation.
    """

    token_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="tokenId"),
        pydantic.Field(
            alias="tokenId",
            description="The token's numerical ID. While the `token` field provides the string representation of the token, the `token_id` is the numerical representation that the model uses internally. This can be useful for developers who want to build custom logic based on the model's vocabulary.",
        ),
    ] = None
    """
    The token's numerical ID. While the `token` field provides the string representation of the token, the `token_id` is the numerical representation that the model uses internally. This can be useful for developers who want to build custom logic based on the model's vocabulary.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

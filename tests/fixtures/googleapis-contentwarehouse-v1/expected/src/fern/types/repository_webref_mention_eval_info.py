

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class RepositoryWebrefMentionEvalInfo(UniversalBaseModel):
    atm_weight: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="atmWeight"),
        pydantic.Field(alias="atmWeight", description="Weight of the mention used in the ATM score."),
    ] = None
    """
    Weight of the mention used in the ATM score.
    """

    rating: typing.Optional[float] = pydantic.Field(default=None)
    """
    The aggregate numerical rating of this mention. 0.0 means completely incorrect, and 1.0 completely correct.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

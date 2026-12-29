

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class KnowledgeAnswersRangeConstraintRangeEndpoint(UniversalBaseModel):
    is_exclusive: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isExclusive"),
        pydantic.Field(
            alias="isExclusive", description="If true, then this endpoint's value is not included in the range."
        ),
    ] = None
    """
    If true, then this endpoint's value is not included in the range.
    """

    value: typing.Optional[float] = pydantic.Field(default=None)
    """
    The value of this endpoint
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

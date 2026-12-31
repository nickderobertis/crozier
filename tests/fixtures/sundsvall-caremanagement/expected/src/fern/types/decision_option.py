

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class DecisionOption(UniversalBaseModel):
    """
    An allowed decision outcome (decision alternatives) for an errand type.
    """

    code: typing.Optional[str] = pydantic.Field(default=None)
    """
    The decision outcome code, stored on the Decision row's value
    """

    display_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="displayName"),
        pydantic.Field(alias="displayName", description="Human-readable label for the outcome"),
    ] = None
    """
    Human-readable label for the outcome
    """

    carries_amount: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="carriesAmount"),
        pydantic.Field(
            alias="carriesAmount",
            description="Whether the outcome carries an amount — true for outcomes that grant an amount, false for ones that imply 0 (e.g. a rejection)",
        ),
    ] = None
    """
    Whether the outcome carries an amount — true for outcomes that grant an amount, false for ones that imply 0 (e.g. a rejection)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

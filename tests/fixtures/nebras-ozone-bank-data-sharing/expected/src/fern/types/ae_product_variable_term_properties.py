

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_duration import AeDuration


class AeProductVariableTermProperties(UniversalBaseModel):
    variable_term: typing_extensions.Annotated[
        typing.Optional[AeDuration],
        FieldMetadata(alias="VariableTerm"),
        pydantic.Field(alias="VariableTerm", description="The variable term period"),
    ] = None
    """
    The variable term period
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

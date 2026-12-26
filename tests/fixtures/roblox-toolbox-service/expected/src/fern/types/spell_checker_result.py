

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .correction_state import CorrectionState


class SpellCheckerResult(UniversalBaseModel):
    """
    The result of spell checker.
    """

    correction_state: typing_extensions.Annotated[
        typing.Optional[CorrectionState],
        FieldMetadata(alias="correctionState"),
        pydantic.Field(
            alias="correctionState", description="The state of spell correction: Toolbox.Service.CorrectionState"
        ),
    ] = None
    """
    The state of spell correction: Toolbox.Service.CorrectionState
    """

    corrected_query: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="correctedQuery"),
        pydantic.Field(alias="correctedQuery", description="The spell corrected query if available."),
    ] = None
    """
    The spell corrected query if available.
    """

    user_query: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="userQuery"),
        pydantic.Field(alias="userQuery", description="The user query that originated the correction."),
    ] = None
    """
    The user query that originated the correction.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

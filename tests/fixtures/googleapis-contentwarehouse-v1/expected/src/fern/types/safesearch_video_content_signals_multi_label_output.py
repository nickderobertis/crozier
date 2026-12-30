

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SafesearchVideoContentSignalsMultiLabelOutput(UniversalBaseModel):
    """
    Output of Multi-Label video classifier.
    """

    age_indeterminate: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="ageIndeterminate"), pydantic.Field(alias="ageIndeterminate")
    ] = None
    csam: typing.Optional[float] = None
    porn: typing.Optional[float] = None
    racy: typing.Optional[float] = None
    violence: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

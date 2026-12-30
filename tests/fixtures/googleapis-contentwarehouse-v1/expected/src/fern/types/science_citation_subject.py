

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ScienceCitationSubject(UniversalBaseModel):
    """
    subject classification
    """

    name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="Name"), pydantic.Field(alias="Name", description='e.g., "eng"')
    ] = None
    """
    e.g., "eng"
    """

    probability: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="Probability"),
        pydantic.Field(alias="Probability", description="[0,1]"),
    ] = None
    """
    [0,1]
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

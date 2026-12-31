

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ActualisationResponse(UniversalBaseModel):
    """
    The created Lifecare actualisation id.
    """

    actualisation_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="actualisationId"),
        pydantic.Field(
            alias="actualisationId", description="The id of the actualisation created in Lifecare FamilyCare"
        ),
    ] = None
    """
    The id of the actualisation created in Lifecare FamilyCare
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class LegalCitationCourtDocumentCourtNameComponent(UniversalBaseModel):
    """
    The name broken down into its various components, such as core court, state, and district
    """

    text: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="Text"), pydantic.Field(alias="Text")
    ] = None
    type: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="Type"), pydantic.Field(alias="Type")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

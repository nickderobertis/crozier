

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class RequestPresentationOutput(UniversalBaseModel):
    presentation_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="presentationId"),
        pydantic.Field(alias="presentationId", description="Ref to the id on the presentation (db ref)"),
    ]
    """
    Ref to the id on the presentation (db ref)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

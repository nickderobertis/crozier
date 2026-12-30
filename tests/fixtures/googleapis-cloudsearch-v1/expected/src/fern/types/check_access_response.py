

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class CheckAccessResponse(UniversalBaseModel):
    has_access: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hasAccess"),
        pydantic.Field(alias="hasAccess", description="Returns true if principal has access. Returns false otherwise."),
    ] = None
    """
    Returns true if principal has access. Returns false otherwise.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

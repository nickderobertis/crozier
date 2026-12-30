

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class IndexItemOptions(UniversalBaseModel):
    allow_unknown_gsuite_principals: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allowUnknownGsuitePrincipals"),
        pydantic.Field(
            alias="allowUnknownGsuitePrincipals",
            description="Specifies if the index request should allow Google Workspace principals that do not exist or are deleted.",
        ),
    ] = None
    """
    Specifies if the index request should allow Google Workspace principals that do not exist or are deleted.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class CreateManagedDidResponse(UniversalBaseModel):
    long_form_did: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="longFormDid"),
        pydantic.Field(alias="longFormDid", description="A long-form DID for the created DID"),
    ]
    """
    A long-form DID for the created DID
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

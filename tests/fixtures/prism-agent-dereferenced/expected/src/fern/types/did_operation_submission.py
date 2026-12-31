

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class DidOperationSubmission(UniversalBaseModel):
    id: str = pydantic.Field()
    """
    A scheduled operation ID
    """

    did_ref: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="didRef"),
        pydantic.Field(alias="didRef", description="A DID affected by the scheduled operation"),
    ]
    """
    A DID affected by the scheduled operation
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ProofRequestAux(UniversalBaseModel):
    schema_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="schemaId"),
        pydantic.Field(alias="schemaId", description="The unique identifier of a schema the VC should comply with."),
    ]
    """
    The unique identifier of a schema the VC should comply with.
    """

    trust_issuers: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="trustIssuers"),
        pydantic.Field(
            alias="trustIssuers",
            description="One or more issuers that are trusted by the verifier emitting the proof presentation request.",
        ),
    ] = None
    """
    One or more issuers that are trusted by the verifier emitting the proof presentation request.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

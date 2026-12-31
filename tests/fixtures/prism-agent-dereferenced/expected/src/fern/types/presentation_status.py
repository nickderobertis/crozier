

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .presentation_status_status import PresentationStatusStatus
from .proof_request_aux import ProofRequestAux


class PresentationStatus(UniversalBaseModel):
    presentation_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="presentationId"),
        pydantic.Field(alias="presentationId", description="The unique identifier of the presentation record."),
    ]
    """
    The unique identifier of the presentation record.
    """

    thid: str = pydantic.Field()
    """
    The unique identifier of the thread this presentation record belongs to. The value will identical on both sides of the presentation flow (verifier and prover)
    """

    status: PresentationStatusStatus = pydantic.Field()
    """
    The current state of the proof presentation record.
    """

    proofs: typing.Optional[typing.List[ProofRequestAux]] = pydantic.Field(default=None)
    """
    The type of proofs requested in the context of this proof presentation request (e.g., VC schema, trusted issuers, etc.)
    """

    data: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    The list of proofs presented by the prover to the verifier.
    """

    connection_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="connectionId"),
        pydantic.Field(
            alias="connectionId",
            description="The unique identifier of an established connection between the verifier and the prover.",
        ),
    ] = None
    """
    The unique identifier of an established connection between the verifier and the prover.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

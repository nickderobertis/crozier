

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class DocumentEvidenceVerifier(UniversalBaseModel):
    """
    Denoting the legal entity that performed the identity verification.
    """

    organization: str = pydantic.Field()
    """
    String denoting the organization which performed the verification on behalf of the OP.
    """

    txn: typing.Optional[str] = pydantic.Field(default=None)
    """
    Identifier referring to the identity verification transaction.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

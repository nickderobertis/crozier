

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ManagedDid(UniversalBaseModel):
    did: str = pydantic.Field()
    """
    A managed DID
    """

    long_form_did: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="longFormDid"),
        pydantic.Field(
            alias="longFormDid",
            description="A long-form DID. Mandatory when status is not PUBLISHED and optional when status is PUBLISHED",
        ),
    ] = None
    """
    A long-form DID. Mandatory when status is not PUBLISHED and optional when status is PUBLISHED
    """

    status: str = pydantic.Field()
    """
    A status indicating a publication state of a DID in the wallet (e.g. PUBLICATION_PENDING, PUBLISHED).
    Does not represent DID a full lifecyle (e.g. deactivated, recovered, updated).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

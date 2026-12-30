

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class PairRequestResponse(UniversalBaseModel):
    code: str
    secret: str = pydantic.Field()
    """
    64 hex characters.
    """

    expires_at: typing_extensions.Annotated[
        int, FieldMetadata(alias="expiresAt"), pydantic.Field(alias="expiresAt", description="Epoch milliseconds.")
    ]
    """
    Epoch milliseconds.
    """

    qr: str
    approve_url: typing_extensions.Annotated[str, FieldMetadata(alias="approveUrl"), pydantic.Field(alias="approveUrl")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

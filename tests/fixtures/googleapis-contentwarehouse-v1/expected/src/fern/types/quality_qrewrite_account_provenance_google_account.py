

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class QualityQrewriteAccountProvenanceGoogleAccount(UniversalBaseModel):
    """
    The Google account the annotated personal data belongs to.
    """

    email: typing.Optional[str] = None
    gaia_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="gaiaId"), pydantic.Field(alias="gaiaId")
    ] = None
    is_dasher_account: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isDasherAccount"), pydantic.Field(alias="isDasherAccount")
    ] = None
    is_secondary_account: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isSecondaryAccount"), pydantic.Field(alias="isSecondaryAccount")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

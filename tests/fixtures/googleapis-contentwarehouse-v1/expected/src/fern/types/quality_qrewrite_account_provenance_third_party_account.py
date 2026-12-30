

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class QualityQrewriteAccountProvenanceThirdPartyAccount(UniversalBaseModel):
    """
    The 3P account the annotated personal data belongs to.
    """

    email: typing.Optional[str] = pydantic.Field(default=None)
    """
    Email address of the linked account (eg foo@outlook.com).
    """

    third_party_provider_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="thirdPartyProviderId"),
        pydantic.Field(
            alias="thirdPartyProviderId",
            description="Unique identifier for the third party provider. Defined by Google via AoG.",
        ),
    ] = None
    """
    Unique identifier for the third party provider. Defined by Google via AoG.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

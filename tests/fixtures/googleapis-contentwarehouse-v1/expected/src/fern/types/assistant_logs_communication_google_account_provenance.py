

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantLogsCommunicationGoogleAccountProvenance(UniversalBaseModel):
    """
    From google3/quality/qrewrite/proto/account_provenance.proto;l=14 We need to copy this as the above proto has Enum field which is not compatible between proto2 and proto3. go/proto2-versus-proto3#enums
    """

    email: typing.Optional[str] = None
    gaia_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="gaiaId"), pydantic.Field(alias="gaiaId")
    ] = None
    is_dasher_account: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isDasherAccount"), pydantic.Field(alias="isDasherAccount")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

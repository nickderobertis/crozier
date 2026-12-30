

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SecurityCredentialsHostProto(UniversalBaseModel):
    """
    Represents a single host. Optionally, the MDB owner of the host can be specified.
    """

    host_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="hostName"),
        pydantic.Field(alias="hostName", description="Lower-case, fully qualified hostname."),
    ] = None
    """
    Lower-case, fully qualified hostname.
    """

    host_owner: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="hostOwner"),
        pydantic.Field(
            alias="hostOwner",
            description="If present, then any checks that compare this Principal to LOAS peer info must confirm the peer's machine owner is equal to 'host_owner'. If absent, then any peer machine owner is acceptable.",
        ),
    ] = None
    """
    If present, then any checks that compare this Principal to LOAS peer info must confirm the peer's machine owner is equal to 'host_owner'. If absent, then any peer machine owner is acceptable.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

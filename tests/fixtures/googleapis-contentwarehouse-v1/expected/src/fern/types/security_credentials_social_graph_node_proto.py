

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SecurityCredentialsSocialGraphNodeProto(UniversalBaseModel):
    """
    Represents a user pseudonym. Pseudonyms are linked accounts on Google and third-party services (e.g. YouTube or Twitter) and are described by a Social Graph Node.
    """

    sgn_domain: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="sgnDomain"),
        pydantic.Field(
            alias="sgnDomain",
            description="The fields from ccc/socialgraph/socialgraphnode.proto:SgnNode that uniquely identify a social graph node. The 'ident' field is not included here because its value can be changed.",
        ),
    ] = None
    """
    The fields from ccc/socialgraph/socialgraphnode.proto:SgnNode that uniquely identify a social graph node. The 'ident' field is not included here because its value can be changed.
    """

    sgn_pk: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="sgnPk"), pydantic.Field(alias="sgnPk")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

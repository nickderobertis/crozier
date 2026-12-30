

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AppsPeopleOzExternalMergedpeopleapiReadOnlyProfileInfoDomainInfo(UniversalBaseModel):
    """
    DEPRECATED.
    """

    domain_badge: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="domainBadge"),
        pydantic.Field(
            alias="domainBadge",
            description="DEPRECATED. Organization badge for the domain this person is a member of. The badge is the primary hosted domain.",
        ),
    ] = None
    """
    DEPRECATED. Organization badge for the domain this person is a member of. The badge is the primary hosted domain.
    """

    domain_name: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="domainName"),
        pydantic.Field(
            alias="domainName",
            description="DEPRECATED. Hosted domain this person is a member of. Formerly only available via PersonExtendedData.",
        ),
    ] = None
    """
    DEPRECATED. Hosted domain this person is a member of. Formerly only available via PersonExtendedData.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

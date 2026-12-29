

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ResearchScienceSearchOrganization(UniversalBaseModel):
    """
    Organization, such as the source of a dataset or a funder NOTE: source_organization_mid and source_organization_mid_label should always have the same length: the mid and label correspond to each other. We don't use a map for consistency with Location and if we switch to map, we should switch to it in both. Next ID: 6
    """

    organization_mid: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="organizationMid"),
        pydantic.Field(alias="organizationMid", description="KG mid for the organization or person."),
    ] = None
    """
    KG mid for the organization or person.
    """

    organization_mid_label: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="organizationMidLabel"),
        pydantic.Field(
            alias="organizationMidLabel", description="Label (in the preferred language of the dataset) for the mid."
        ),
    ] = None
    """
    Label (in the preferred language of the dataset) for the mid.
    """

    organization_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="organizationName"),
        pydantic.Field(
            alias="organizationName",
            description="Unreconciled organization name. We store it here only if there are no organization_mid values present.",
        ),
    ] = None
    """
    Unreconciled organization name. We store it here only if there are no organization_mid values present.
    """

    organization_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="organizationUrl"),
        pydantic.Field(alias="organizationUrl", description="Original organization url"),
    ] = None
    """
    Original organization url
    """

    original_organization_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="originalOrganizationName"),
        pydantic.Field(
            alias="originalOrganizationName",
            description="Original name before reconciliation; empty if not reconciled.",
        ),
    ] = None
    """
    Original name before reconciliation; empty if not reconciled.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

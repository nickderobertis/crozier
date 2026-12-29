

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .research_science_search_license_license_class import ResearchScienceSearchLicenseLicenseClass


class ResearchScienceSearchLicense(UniversalBaseModel):
    """
    Distribution license information. Next ID: 6
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    A fingerprint id generated based on the license_class, URL or text. Since the knowledge graph requires a unique string id for the license but any filed of license can be empty, a fingerprint id can serve as a compact identifier representing the non-empty sub-fields.
    """

    license_class: typing_extensions.Annotated[
        typing.Optional[ResearchScienceSearchLicenseLicenseClass],
        FieldMetadata(alias="licenseClass"),
        pydantic.Field(
            alias="licenseClass",
            description="A value from a controlled vocabulary that uniquely identifies a license. Unless this is set to LICENSE_CLASS_UNDEFINED_NO_MATCH or LICENSE_CLASS_UNDEFINED_CONTRADICTING_MATCHES other fields in this message should be empty.",
        ),
    ] = None
    """
    A value from a controlled vocabulary that uniquely identifies a license. Unless this is set to LICENSE_CLASS_UNDEFINED_NO_MATCH or LICENSE_CLASS_UNDEFINED_CONTRADICTING_MATCHES other fields in this message should be empty.
    """

    license_mid: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="licenseMid"),
        pydantic.Field(alias="licenseMid", description="mid for the license."),
    ] = None
    """
    mid for the license.
    """

    text: typing.Optional[str] = pydantic.Field(default=None)
    """
    The text (usually, the name) of the distribution license.
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    The url for the distribution license.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

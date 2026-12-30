

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .quality_dni_extended_news_previews_status import QualityDniExtendedNewsPreviewsStatus
from .quality_dni_extended_news_previews_version import QualityDniExtendedNewsPreviewsVersion


class QualityDniExtendedNewsPreviews(UniversalBaseModel):
    """
    When making changes to this proto, make sure to run: blaze test commerce/datastore/tools/codegen:code_generator_test blaze run commerce/datastore/tools/codegen:code_generator See http://go/cds-schema-council for details. LINT.IfChange
    """

    desnippeted_country_code: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="desnippetedCountryCode"),
        pydantic.Field(
            alias="desnippetedCountryCode",
            description="List of countries that desnippet the publisher. ISO 3166-1-alpha-2 country code (such as FR). See go/iiuse#region-identifiers. Used in V1.",
        ),
    ] = None
    """
    List of countries that desnippet the publisher. ISO 3166-1-alpha-2 country code (such as FR). See go/iiuse#region-identifiers. Used in V1.
    """

    policy_criteria_base64: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="policyCriteriaBase64"),
        pydantic.Field(
            alias="policyCriteriaBase64",
            description="Search Console Signals that modifies how policy are calculated. Didn't add `wmconsole.EnpDesnippetingOverrideRules` direcly to avoid cicular dependency issue: go/enp-v2#bookmark=id.dvb1qcltabv9 ENPv2 proto (EnpDesnippetingOverrideRules): google3/crawler/wmconsole/proto/config_enp_desnippeting_override_rules.proto",
        ),
    ] = None
    """
    Search Console Signals that modifies how policy are calculated. Didn't add `wmconsole.EnpDesnippetingOverrideRules` direcly to avoid cicular dependency issue: go/enp-v2#bookmark=id.dvb1qcltabv9 ENPv2 proto (EnpDesnippetingOverrideRules): google3/crawler/wmconsole/proto/config_enp_desnippeting_override_rules.proto
    """

    status: typing.Optional[QualityDniExtendedNewsPreviewsStatus] = pydantic.Field(default=None)
    """
    ENP status.
    """

    version: typing.Optional[QualityDniExtendedNewsPreviewsVersion] = pydantic.Field(default=None)
    """
    The default version is V0 (for backward compatibility).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

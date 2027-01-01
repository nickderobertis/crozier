

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .scep_profiles_algorithm import ScepProfilesAlgorithm
from .scep_profiles_certificate_attributes import ScepProfilesCertificateAttributes
from .scep_profiles_scep_challenge import ScepProfilesScepChallenge


class ScepProfiles(UniversalBaseModel):
    algorithm: typing.Optional[ScepProfilesAlgorithm] = None
    ca_identity_name: str
    certificate_attributes: typing.Optional[ScepProfilesCertificateAttributes] = None
    digest: str
    fingerprint: typing.Optional[str] = None
    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    uuid of the resource
    """

    name: str = pydantic.Field()
    """
    alphanumeric string [ 0-9a-zA-Z._-]
    """

    scep_ca_cert: typing.Optional[str] = None
    scep_challenge: typing.Optional[ScepProfilesScepChallenge] = None
    scep_client_cert: typing.Optional[str] = None
    scep_url: str
    subject: typing.Optional[str] = None
    use_as_digital_signature: typing.Optional[bool] = None
    use_for_key_encipherment: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

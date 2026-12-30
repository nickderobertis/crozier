

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .assistant_api_lens_perception_capabilities_lens_capabilities_dining import (
    AssistantApiLensPerceptionCapabilitiesLensCapabilitiesDining,
)
from .assistant_api_lens_perception_capabilities_lens_capabilities_education import (
    AssistantApiLensPerceptionCapabilitiesLensCapabilitiesEducation,
)
from .assistant_api_lens_perception_capabilities_lens_capabilities_outdoor import (
    AssistantApiLensPerceptionCapabilitiesLensCapabilitiesOutdoor,
)
from .assistant_api_lens_perception_capabilities_lens_capabilities_shopping import (
    AssistantApiLensPerceptionCapabilitiesLensCapabilitiesShopping,
)
from .assistant_api_lens_perception_capabilities_lens_capabilities_text import (
    AssistantApiLensPerceptionCapabilitiesLensCapabilitiesText,
)
from .assistant_api_lens_perception_capabilities_lens_capabilities_translate import (
    AssistantApiLensPerceptionCapabilitiesLensCapabilitiesTranslate,
)


class AssistantApiLensPerceptionCapabilitiesLensCapabilities(UniversalBaseModel):
    """
    The set of capabilities that Lens can support. This is the Assistant proto representation of Lens capabilities defined at j/c/g/android/apps/gsa/search/shared/service/proto/lens_service_event.proto Next ID: 7
    """

    dining: typing.Optional[AssistantApiLensPerceptionCapabilitiesLensCapabilitiesDining] = pydantic.Field(default=None)
    """
    The presence of this message means that Dining is supported.
    """

    education: typing.Optional[AssistantApiLensPerceptionCapabilitiesLensCapabilitiesEducation] = pydantic.Field(
        default=None
    )
    """
    The presence of this message means that Education is supported.
    """

    outdoor: typing.Optional[AssistantApiLensPerceptionCapabilitiesLensCapabilitiesOutdoor] = pydantic.Field(
        default=None
    )
    """
    The presence of this message means that Outdoor is supported.
    """

    shopping: typing.Optional[AssistantApiLensPerceptionCapabilitiesLensCapabilitiesShopping] = pydantic.Field(
        default=None
    )
    """
    The presence of this message means that Shopping is supported.
    """

    text: typing.Optional[AssistantApiLensPerceptionCapabilitiesLensCapabilitiesText] = pydantic.Field(default=None)
    """
    The presence of this message means that intenting directly into the text filter is supported.
    """

    translate: typing.Optional[AssistantApiLensPerceptionCapabilitiesLensCapabilitiesTranslate] = pydantic.Field(
        default=None
    )
    """
    The presence of this message means that Translation is supported.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

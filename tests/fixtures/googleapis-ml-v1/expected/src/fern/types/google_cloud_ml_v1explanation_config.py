

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_cloud_ml_v1integrated_gradients_attribution import GoogleCloudMlV1IntegratedGradientsAttribution
from .google_cloud_ml_v1sampled_shapley_attribution import GoogleCloudMlV1SampledShapleyAttribution
from .google_cloud_ml_v1xrai_attribution import GoogleCloudMlV1XraiAttribution


class GoogleCloudMlV1ExplanationConfig(UniversalBaseModel):
    """
    Message holding configuration options for explaining model predictions. There are three feature attribution methods supported for TensorFlow models: integrated gradients, sampled Shapley, and XRAI. [Learn more about feature attributions.](/ai-platform/prediction/docs/ai-explanations/overview)
    """

    integrated_gradients_attribution: typing_extensions.Annotated[
        typing.Optional[GoogleCloudMlV1IntegratedGradientsAttribution],
        FieldMetadata(alias="integratedGradientsAttribution"),
        pydantic.Field(
            alias="integratedGradientsAttribution",
            description="Attributes credit by computing the Aumann-Shapley value taking advantage of the model's fully differentiable structure. Refer to this paper for more details: https://arxiv.org/abs/1703.01365",
        ),
    ] = None
    """
    Attributes credit by computing the Aumann-Shapley value taking advantage of the model's fully differentiable structure. Refer to this paper for more details: https://arxiv.org/abs/1703.01365
    """

    sampled_shapley_attribution: typing_extensions.Annotated[
        typing.Optional[GoogleCloudMlV1SampledShapleyAttribution],
        FieldMetadata(alias="sampledShapleyAttribution"),
        pydantic.Field(
            alias="sampledShapleyAttribution",
            description="An attribution method that approximates Shapley values for features that contribute to the label being predicted. A sampling strategy is used to approximate the value rather than considering all subsets of features.",
        ),
    ] = None
    """
    An attribution method that approximates Shapley values for features that contribute to the label being predicted. A sampling strategy is used to approximate the value rather than considering all subsets of features.
    """

    xrai_attribution: typing_extensions.Annotated[
        typing.Optional[GoogleCloudMlV1XraiAttribution],
        FieldMetadata(alias="xraiAttribution"),
        pydantic.Field(
            alias="xraiAttribution",
            description="Attributes credit by computing the XRAI taking advantage of the model's fully differentiable structure. Refer to this paper for more details: https://arxiv.org/abs/1906.02825 Currently only implemented for models with natural image inputs.",
        ),
    ] = None
    """
    Attributes credit by computing the XRAI taking advantage of the model's fully differentiable structure. Refer to this paper for more details: https://arxiv.org/abs/1906.02825 Currently only implemented for models with natural image inputs.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

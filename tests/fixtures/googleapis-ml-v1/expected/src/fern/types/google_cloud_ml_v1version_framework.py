

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoogleCloudMlV1VersionFramework(enum.StrEnum):
    """
    Optional. The machine learning framework AI Platform uses to train this version of the model. Valid values are `TENSORFLOW`, `SCIKIT_LEARN`, `XGBOOST`. If you do not specify a framework, AI Platform will analyze files in the deployment_uri to determine a framework. If you choose `SCIKIT_LEARN` or `XGBOOST`, you must also set the runtime version of the model to 1.4 or greater. Do **not** specify a framework if you're deploying a [custom prediction routine](/ai-platform/prediction/docs/custom-prediction-routines) or if you're using a [custom container](/ai-platform/prediction/docs/use-custom-container).
    """

    FRAMEWORK_UNSPECIFIED = "FRAMEWORK_UNSPECIFIED"
    TENSORFLOW = "TENSORFLOW"
    SCIKIT_LEARN = "SCIKIT_LEARN"
    XGBOOST = "XGBOOST"

    def visit(
        self,
        framework_unspecified: typing.Callable[[], T_Result],
        tensorflow: typing.Callable[[], T_Result],
        scikit_learn: typing.Callable[[], T_Result],
        xgboost: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GoogleCloudMlV1VersionFramework.FRAMEWORK_UNSPECIFIED:
            return framework_unspecified()
        if self is GoogleCloudMlV1VersionFramework.TENSORFLOW:
            return tensorflow()
        if self is GoogleCloudMlV1VersionFramework.SCIKIT_LEARN:
            return scikit_learn()
        if self is GoogleCloudMlV1VersionFramework.XGBOOST:
            return xgboost()

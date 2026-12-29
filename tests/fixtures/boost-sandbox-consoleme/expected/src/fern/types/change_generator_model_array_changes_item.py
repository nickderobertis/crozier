

import typing

from .crud_change_generator_model import CrudChangeGeneratorModel
from .custom_iam_change_generator_model import CustomIamChangeGeneratorModel
from .generic_change_generator_model import GenericChangeGeneratorModel
from .s3change_generator_model import S3ChangeGeneratorModel
from .ses_change_generator_model import SesChangeGeneratorModel
from .sns_change_generator_model import SnsChangeGeneratorModel
from .sqs_change_generator_model import SqsChangeGeneratorModel

ChangeGeneratorModelArrayChangesItem = typing.Union[
    S3ChangeGeneratorModel,
    SqsChangeGeneratorModel,
    SnsChangeGeneratorModel,
    SesChangeGeneratorModel,
    CrudChangeGeneratorModel,
    GenericChangeGeneratorModel,
    CustomIamChangeGeneratorModel,
]

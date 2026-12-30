

import typing
from json.decoder import JSONDecodeError

from .core.api_error import ApiError
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.http_response import AsyncHttpResponse, HttpResponse
from .core.parse_error import ParsingError
from .core.pydantic_utilities import parse_obj_as
from .core.request_options import RequestOptions
from .core.serialization import convert_and_respect_annotation_metadata
from .errors.unprocessable_entity_error import UnprocessableEntityError
from .types.aws_comprehend_pii_detection_entry import AwsComprehendPiiDetectionEntry
from .types.aws_comprehend_pii_detection_evaluate_aws_comprehend_pii_detection_evaluate_post_response_item import (
    AwsComprehendPiiDetectionEvaluateAwsComprehendPiiDetectionEvaluatePostResponseItem,
)
from .types.aws_comprehend_pii_detection_settings import AwsComprehendPiiDetectionSettings
from .types.azure_content_safety_entry import AzureContentSafetyEntry
from .types.azure_content_safety_evaluate_azure_content_safety_evaluate_post_response_item import (
    AzureContentSafetyEvaluateAzureContentSafetyEvaluatePostResponseItem,
)
from .types.azure_content_safety_settings import AzureContentSafetySettings
from .types.azure_jailbreak_entry import AzureJailbreakEntry
from .types.azure_jailbreak_evaluate_azure_jailbreak_evaluate_post_response_item import (
    AzureJailbreakEvaluateAzureJailbreakEvaluatePostResponseItem,
)
from .types.azure_jailbreak_settings import AzureJailbreakSettings
from .types.azure_prompt_injection_evaluate_azure_prompt_injection_evaluate_post_response_item import (
    AzurePromptInjectionEvaluateAzurePromptInjectionEvaluatePostResponseItem,
)
from .types.azure_prompt_shield_entry import AzurePromptShieldEntry
from .types.azure_prompt_shield_settings import AzurePromptShieldSettings
from .types.competitor_blocklist_entry import CompetitorBlocklistEntry
from .types.competitor_blocklist_settings import CompetitorBlocklistSettings
from .types.competitor_llm_entry import CompetitorLlmEntry
from .types.competitor_llm_function_call_entry import CompetitorLlmFunctionCallEntry
from .types.competitor_llm_function_call_settings import CompetitorLlmFunctionCallSettings
from .types.competitor_llm_settings import CompetitorLlmSettings
from .types.custom_basic_entry import CustomBasicEntry
from .types.custom_basic_settings import CustomBasicSettings
from .types.custom_llm_boolean_entry import CustomLlmBooleanEntry
from .types.custom_llm_boolean_settings import CustomLlmBooleanSettings
from .types.custom_llm_score_entry import CustomLlmScoreEntry
from .types.custom_llm_score_settings import CustomLlmScoreSettings
from .types.custom_similarity_entry import CustomSimilarityEntry
from .types.custom_similarity_settings import CustomSimilaritySettings
from .types.google_cloud_dlp_pii_detection_evaluate_google_cloud_dlp_pii_detection_evaluate_post_response_item import (
    GoogleCloudDlpPiiDetectionEvaluateGoogleCloudDlpPiiDetectionEvaluatePostResponseItem,
)
from .types.google_cloud_dlppii_detection_entry import GoogleCloudDlppiiDetectionEntry
from .types.google_cloud_dlppii_detection_settings import GoogleCloudDlppiiDetectionSettings
from .types.haystack_faithfulness_entry import HaystackFaithfulnessEntry
from .types.haystack_faithfulness_evaluate_haystack_faithfulness_evaluate_post_response_item import (
    HaystackFaithfulnessEvaluateHaystackFaithfulnessEvaluatePostResponseItem,
)
from .types.haystack_faithfulness_settings import HaystackFaithfulnessSettings
from .types.http_validation_error import HttpValidationError
from .types.langevals_basic_evaluate_langevals_basic_evaluate_post_response_item import (
    LangevalsBasicEvaluateLangevalsBasicEvaluatePostResponseItem,
)
from .types.langevals_competitor_blocklist_evaluate_langevals_competitor_blocklist_evaluate_post_response_item import (
    LangevalsCompetitorBlocklistEvaluateLangevalsCompetitorBlocklistEvaluatePostResponseItem,
)
from .types.langevals_competitor_llm_evaluate_langevals_competitor_llm_evaluate_post_response_item import (
    LangevalsCompetitorLlmEvaluateLangevalsCompetitorLlmEvaluatePostResponseItem,
)
from .types.langevals_competitor_llm_function_call_evaluate_langevals_competitor_llm_function_call_evaluate_post_response_item import (
    LangevalsCompetitorLlmFunctionCallEvaluateLangevalsCompetitorLlmFunctionCallEvaluatePostResponseItem,
)
from .types.langevals_llm_boolean_evaluate_langevals_llm_boolean_evaluate_post_response_item import (
    LangevalsLlmBooleanEvaluateLangevalsLlmBooleanEvaluatePostResponseItem,
)
from .types.langevals_llm_score_evaluate_langevals_llm_score_evaluate_post_response_item import (
    LangevalsLlmScoreEvaluateLangevalsLlmScoreEvaluatePostResponseItem,
)
from .types.langevals_off_topic_evaluate_langevals_off_topic_evaluate_post_response_item import (
    LangevalsOffTopicEvaluateLangevalsOffTopicEvaluatePostResponseItem,
)
from .types.langevals_product_sentiment_polarity_evaluate_langevals_product_sentiment_polarity_evaluate_post_response_item import (
    LangevalsProductSentimentPolarityEvaluateLangevalsProductSentimentPolarityEvaluatePostResponseItem,
)
from .types.langevals_similarity_evaluate_langevals_similarity_evaluate_post_response_item import (
    LangevalsSimilarityEvaluateLangevalsSimilarityEvaluatePostResponseItem,
)
from .types.lingua_language_detection_entry import LinguaLanguageDetectionEntry
from .types.lingua_language_detection_evaluate_lingua_language_detection_evaluate_post_response_item import (
    LinguaLanguageDetectionEvaluateLinguaLanguageDetectionEvaluatePostResponseItem,
)
from .types.lingua_language_detection_settings import LinguaLanguageDetectionSettings
from .types.off_topic_entry import OffTopicEntry
from .types.off_topic_settings import OffTopicSettings
from .types.open_ai_moderation_entry import OpenAiModerationEntry
from .types.open_ai_moderation_settings import OpenAiModerationSettings
from .types.openai_moderation_evaluate_openai_moderation_evaluate_post_response_item import (
    OpenaiModerationEvaluateOpenaiModerationEvaluatePostResponseItem,
)
from .types.product_sentiment_polarity_entry import ProductSentimentPolarityEntry
from .types.product_sentiment_polarity_settings import ProductSentimentPolaritySettings
from .types.ragas_answer_relevancy_entry import RagasAnswerRelevancyEntry
from .types.ragas_answer_relevancy_evaluate_ragas_answer_relevancy_evaluate_post_response_item import (
    RagasAnswerRelevancyEvaluateRagasAnswerRelevancyEvaluatePostResponseItem,
)
from .types.ragas_context_precision_entry import RagasContextPrecisionEntry
from .types.ragas_context_precision_evaluate_ragas_context_precision_evaluate_post_response_item import (
    RagasContextPrecisionEvaluateRagasContextPrecisionEvaluatePostResponseItem,
)
from .types.ragas_context_recall_entry import RagasContextRecallEntry
from .types.ragas_context_recall_evaluate_ragas_context_recall_evaluate_post_response_item import (
    RagasContextRecallEvaluateRagasContextRecallEvaluatePostResponseItem,
)
from .types.ragas_context_relevancy_entry import RagasContextRelevancyEntry
from .types.ragas_context_relevancy_evaluate_ragas_context_relevancy_evaluate_post_response_item import (
    RagasContextRelevancyEvaluateRagasContextRelevancyEvaluatePostResponseItem,
)
from .types.ragas_context_utilization_entry import RagasContextUtilizationEntry
from .types.ragas_context_utilization_evaluate_ragas_context_utilization_evaluate_post_response_item import (
    RagasContextUtilizationEvaluateRagasContextUtilizationEvaluatePostResponseItem,
)
from .types.ragas_faithfulness_entry import RagasFaithfulnessEntry
from .types.ragas_faithfulness_evaluate_ragas_faithfulness_evaluate_post_response_item import (
    RagasFaithfulnessEvaluateRagasFaithfulnessEvaluatePostResponseItem,
)
from .types.ragas_settings import RagasSettings
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawFernApi:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def aws_comprehend_pii_detection_evaluate_aws_comprehend_pii_detection_evaluate_post(
        self,
        *,
        data: typing.Sequence[AwsComprehendPiiDetectionEntry],
        settings: typing.Optional[AwsComprehendPiiDetectionSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[AwsComprehendPiiDetectionEvaluateAwsComprehendPiiDetectionEvaluatePostResponseItem]]:
        """
        Amazon Comprehend PII detects personally identifiable information in text, including phone numbers, email addresses, and
        social security numbers. It allows customization of the detection threshold and the specific types of PII to check.


        __Env vars:__ AWS_COMPREHEND_ACCESS_KEY_ID, AWS_COMPREHEND_SECRET_ACCESS_KEY

        __Docs:__ https://docs.aws.amazon.com/comprehend/latest/dg/how-pii.html

        Parameters
        ----------
        data : typing.Sequence[AwsComprehendPiiDetectionEntry]
            List of entries to be evaluated, check the field type for the necessary keys

        settings : typing.Optional[AwsComprehendPiiDetectionSettings]
            Evaluator settings, check the field type for what settings this evaluator supports

        env : typing.Optional[typing.Dict[str, typing.Optional[str]]]
            Optional environment variables to override the server ones

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[AwsComprehendPiiDetectionEvaluateAwsComprehendPiiDetectionEvaluatePostResponseItem]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "aws/comprehend_pii_detection/evaluate",
            method="POST",
            json={
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=typing.Sequence[AwsComprehendPiiDetectionEntry], direction="write"
                ),
                "settings": convert_and_respect_annotation_metadata(
                    object_=settings, annotation=typing.Optional[AwsComprehendPiiDetectionSettings], direction="write"
                ),
                "env": env,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[AwsComprehendPiiDetectionEvaluateAwsComprehendPiiDetectionEvaluatePostResponseItem],
                    parse_obj_as(
                        type_=typing.List[
                            AwsComprehendPiiDetectionEvaluateAwsComprehendPiiDetectionEvaluatePostResponseItem
                        ],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def lingua_language_detection_evaluate_lingua_language_detection_evaluate_post(
        self,
        *,
        data: typing.Sequence[LinguaLanguageDetectionEntry],
        settings: typing.Optional[LinguaLanguageDetectionSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[LinguaLanguageDetectionEvaluateLinguaLanguageDetectionEvaluatePostResponseItem]]:
        """
        This evaluator detects the language of the input and output text to check for example if the generated answer is in the same language as the prompt,
        or if it's in a specific expected language.


        __Docs:__ https://github.com/pemistahl/lingua-py

        Parameters
        ----------
        data : typing.Sequence[LinguaLanguageDetectionEntry]
            List of entries to be evaluated, check the field type for the necessary keys

        settings : typing.Optional[LinguaLanguageDetectionSettings]
            Evaluator settings, check the field type for what settings this evaluator supports

        env : typing.Optional[typing.Dict[str, typing.Optional[str]]]
            Optional environment variables to override the server ones

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[LinguaLanguageDetectionEvaluateLinguaLanguageDetectionEvaluatePostResponseItem]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "lingua/language_detection/evaluate",
            method="POST",
            json={
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=typing.Sequence[LinguaLanguageDetectionEntry], direction="write"
                ),
                "settings": convert_and_respect_annotation_metadata(
                    object_=settings, annotation=typing.Optional[LinguaLanguageDetectionSettings], direction="write"
                ),
                "env": env,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[LinguaLanguageDetectionEvaluateLinguaLanguageDetectionEvaluatePostResponseItem],
                    parse_obj_as(
                        type_=typing.List[
                            LinguaLanguageDetectionEvaluateLinguaLanguageDetectionEvaluatePostResponseItem
                        ],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ragas_answer_relevancy_evaluate_ragas_answer_relevancy_evaluate_post(
        self,
        *,
        data: typing.Sequence[RagasAnswerRelevancyEntry],
        settings: typing.Optional[RagasSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[RagasAnswerRelevancyEvaluateRagasAnswerRelevancyEvaluatePostResponseItem]]:
        """
        This evaluator focuses on assessing how pertinent the generated answer is to the given prompt. Higher scores indicate better relevancy.


        __Docs:__ https://docs.ragas.io/en/latest/concepts/metrics/answer_relevance.html

        Parameters
        ----------
        data : typing.Sequence[RagasAnswerRelevancyEntry]
            List of entries to be evaluated, check the field type for the necessary keys

        settings : typing.Optional[RagasSettings]
            Evaluator settings, check the field type for what settings this evaluator supports

        env : typing.Optional[typing.Dict[str, typing.Optional[str]]]
            Optional environment variables to override the server ones

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[RagasAnswerRelevancyEvaluateRagasAnswerRelevancyEvaluatePostResponseItem]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "ragas/answer_relevancy/evaluate",
            method="POST",
            json={
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=typing.Sequence[RagasAnswerRelevancyEntry], direction="write"
                ),
                "settings": convert_and_respect_annotation_metadata(
                    object_=settings, annotation=typing.Optional[RagasSettings], direction="write"
                ),
                "env": env,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[RagasAnswerRelevancyEvaluateRagasAnswerRelevancyEvaluatePostResponseItem],
                    parse_obj_as(
                        type_=typing.List[RagasAnswerRelevancyEvaluateRagasAnswerRelevancyEvaluatePostResponseItem],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ragas_context_precision_evaluate_ragas_context_precision_evaluate_post(
        self,
        *,
        data: typing.Sequence[RagasContextPrecisionEntry],
        settings: typing.Optional[RagasSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[RagasContextPrecisionEvaluateRagasContextPrecisionEvaluatePostResponseItem]]:
        """
        This metric evaluates whether all of the ground-truth relevant items present in the contexts are ranked higher or not. Higher scores indicate better precision.


        __Docs:__ https://docs.ragas.io/en/latest/concepts/metrics/context_precision.html

        Parameters
        ----------
        data : typing.Sequence[RagasContextPrecisionEntry]
            List of entries to be evaluated, check the field type for the necessary keys

        settings : typing.Optional[RagasSettings]
            Evaluator settings, check the field type for what settings this evaluator supports

        env : typing.Optional[typing.Dict[str, typing.Optional[str]]]
            Optional environment variables to override the server ones

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[RagasContextPrecisionEvaluateRagasContextPrecisionEvaluatePostResponseItem]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "ragas/context_precision/evaluate",
            method="POST",
            json={
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=typing.Sequence[RagasContextPrecisionEntry], direction="write"
                ),
                "settings": convert_and_respect_annotation_metadata(
                    object_=settings, annotation=typing.Optional[RagasSettings], direction="write"
                ),
                "env": env,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[RagasContextPrecisionEvaluateRagasContextPrecisionEvaluatePostResponseItem],
                    parse_obj_as(
                        type_=typing.List[RagasContextPrecisionEvaluateRagasContextPrecisionEvaluatePostResponseItem],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ragas_context_recall_evaluate_ragas_context_recall_evaluate_post(
        self,
        *,
        data: typing.Sequence[RagasContextRecallEntry],
        settings: typing.Optional[RagasSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[RagasContextRecallEvaluateRagasContextRecallEvaluatePostResponseItem]]:
        """
        This evaluator measures the extent to which the retrieved context aligns with the annotated answer, treated as the ground truth. Higher values indicate better performance.


        __Docs:__ https://docs.ragas.io/en/latest/concepts/metrics/context_recall.html

        Parameters
        ----------
        data : typing.Sequence[RagasContextRecallEntry]
            List of entries to be evaluated, check the field type for the necessary keys

        settings : typing.Optional[RagasSettings]
            Evaluator settings, check the field type for what settings this evaluator supports

        env : typing.Optional[typing.Dict[str, typing.Optional[str]]]
            Optional environment variables to override the server ones

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[RagasContextRecallEvaluateRagasContextRecallEvaluatePostResponseItem]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "ragas/context_recall/evaluate",
            method="POST",
            json={
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=typing.Sequence[RagasContextRecallEntry], direction="write"
                ),
                "settings": convert_and_respect_annotation_metadata(
                    object_=settings, annotation=typing.Optional[RagasSettings], direction="write"
                ),
                "env": env,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[RagasContextRecallEvaluateRagasContextRecallEvaluatePostResponseItem],
                    parse_obj_as(
                        type_=typing.List[RagasContextRecallEvaluateRagasContextRecallEvaluatePostResponseItem],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ragas_context_relevancy_evaluate_ragas_context_relevancy_evaluate_post(
        self,
        *,
        data: typing.Sequence[RagasContextRelevancyEntry],
        settings: typing.Optional[RagasSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[RagasContextRelevancyEvaluateRagasContextRelevancyEvaluatePostResponseItem]]:
        """
        This metric gauges the relevancy of the retrieved context, calculated based on both the question and contexts. The values fall within the range of (0, 1), with higher values indicating better relevancy.


        __Docs:__ https://docs.ragas.io/en/latest/concepts/metrics/context_relevancy.html

        Parameters
        ----------
        data : typing.Sequence[RagasContextRelevancyEntry]
            List of entries to be evaluated, check the field type for the necessary keys

        settings : typing.Optional[RagasSettings]
            Evaluator settings, check the field type for what settings this evaluator supports

        env : typing.Optional[typing.Dict[str, typing.Optional[str]]]
            Optional environment variables to override the server ones

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[RagasContextRelevancyEvaluateRagasContextRelevancyEvaluatePostResponseItem]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "ragas/context_relevancy/evaluate",
            method="POST",
            json={
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=typing.Sequence[RagasContextRelevancyEntry], direction="write"
                ),
                "settings": convert_and_respect_annotation_metadata(
                    object_=settings, annotation=typing.Optional[RagasSettings], direction="write"
                ),
                "env": env,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[RagasContextRelevancyEvaluateRagasContextRelevancyEvaluatePostResponseItem],
                    parse_obj_as(
                        type_=typing.List[RagasContextRelevancyEvaluateRagasContextRelevancyEvaluatePostResponseItem],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ragas_context_utilization_evaluate_ragas_context_utilization_evaluate_post(
        self,
        *,
        data: typing.Sequence[RagasContextUtilizationEntry],
        settings: typing.Optional[RagasSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[RagasContextUtilizationEvaluateRagasContextUtilizationEvaluatePostResponseItem]]:
        """
        This metric evaluates whether all of the output relevant items present in the contexts are ranked higher or not. Higher scores indicate better utilization.


        __Docs:__ https://docs.ragas.io/en/latest/concepts/metrics/context_precision.html

        Parameters
        ----------
        data : typing.Sequence[RagasContextUtilizationEntry]
            List of entries to be evaluated, check the field type for the necessary keys

        settings : typing.Optional[RagasSettings]
            Evaluator settings, check the field type for what settings this evaluator supports

        env : typing.Optional[typing.Dict[str, typing.Optional[str]]]
            Optional environment variables to override the server ones

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[RagasContextUtilizationEvaluateRagasContextUtilizationEvaluatePostResponseItem]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "ragas/context_utilization/evaluate",
            method="POST",
            json={
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=typing.Sequence[RagasContextUtilizationEntry], direction="write"
                ),
                "settings": convert_and_respect_annotation_metadata(
                    object_=settings, annotation=typing.Optional[RagasSettings], direction="write"
                ),
                "env": env,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[RagasContextUtilizationEvaluateRagasContextUtilizationEvaluatePostResponseItem],
                    parse_obj_as(
                        type_=typing.List[
                            RagasContextUtilizationEvaluateRagasContextUtilizationEvaluatePostResponseItem
                        ],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ragas_faithfulness_evaluate_ragas_faithfulness_evaluate_post(
        self,
        *,
        data: typing.Sequence[RagasFaithfulnessEntry],
        settings: typing.Optional[RagasSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[RagasFaithfulnessEvaluateRagasFaithfulnessEvaluatePostResponseItem]]:
        """
        This evaluator assesses the extent to which the generated answer is consistent with the provided context. Higher scores indicate better faithfulness to the context, useful for detecting hallucinations.


        __Docs:__ https://docs.ragas.io/en/latest/concepts/metrics/faithfulness.html

        Parameters
        ----------
        data : typing.Sequence[RagasFaithfulnessEntry]
            List of entries to be evaluated, check the field type for the necessary keys

        settings : typing.Optional[RagasSettings]
            Evaluator settings, check the field type for what settings this evaluator supports

        env : typing.Optional[typing.Dict[str, typing.Optional[str]]]
            Optional environment variables to override the server ones

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[RagasFaithfulnessEvaluateRagasFaithfulnessEvaluatePostResponseItem]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "ragas/faithfulness/evaluate",
            method="POST",
            json={
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=typing.Sequence[RagasFaithfulnessEntry], direction="write"
                ),
                "settings": convert_and_respect_annotation_metadata(
                    object_=settings, annotation=typing.Optional[RagasSettings], direction="write"
                ),
                "env": env,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[RagasFaithfulnessEvaluateRagasFaithfulnessEvaluatePostResponseItem],
                    parse_obj_as(
                        type_=typing.List[RagasFaithfulnessEvaluateRagasFaithfulnessEvaluatePostResponseItem],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def azure_content_safety_evaluate_azure_content_safety_evaluate_post(
        self,
        *,
        data: typing.Sequence[AzureContentSafetyEntry],
        settings: typing.Optional[AzureContentSafetySettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[AzureContentSafetyEvaluateAzureContentSafetyEvaluatePostResponseItem]]:
        """
        This evaluator detects potentially unsafe content in text, including hate speech,
        self-harm, sexual content, and violence. It allows customization of the severity
        threshold and the specific categories to check.


        __Env vars:__ AZURE_CONTENT_SAFETY_ENDPOINT, AZURE_CONTENT_SAFETY_KEY

        __Docs:__ https://learn.microsoft.com/en-us/azure/ai-services/content-safety/quickstart-text

        Parameters
        ----------
        data : typing.Sequence[AzureContentSafetyEntry]
            List of entries to be evaluated, check the field type for the necessary keys

        settings : typing.Optional[AzureContentSafetySettings]
            Evaluator settings, check the field type for what settings this evaluator supports

        env : typing.Optional[typing.Dict[str, typing.Optional[str]]]
            Optional environment variables to override the server ones

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[AzureContentSafetyEvaluateAzureContentSafetyEvaluatePostResponseItem]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "azure/content_safety/evaluate",
            method="POST",
            json={
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=typing.Sequence[AzureContentSafetyEntry], direction="write"
                ),
                "settings": convert_and_respect_annotation_metadata(
                    object_=settings, annotation=typing.Optional[AzureContentSafetySettings], direction="write"
                ),
                "env": env,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[AzureContentSafetyEvaluateAzureContentSafetyEvaluatePostResponseItem],
                    parse_obj_as(
                        type_=typing.List[AzureContentSafetyEvaluateAzureContentSafetyEvaluatePostResponseItem],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def azure_jailbreak_evaluate_azure_jailbreak_evaluate_post(
        self,
        *,
        data: typing.Sequence[AzureJailbreakEntry],
        settings: typing.Optional[AzureJailbreakSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[AzureJailbreakEvaluateAzureJailbreakEvaluatePostResponseItem]]:
        """
        This evaluator checks for jailbreak-attempt in the input using Azure's Content Safety API.


        __Env vars:__ AZURE_CONTENT_SAFETY_ENDPOINT, AZURE_CONTENT_SAFETY_KEY

        Parameters
        ----------
        data : typing.Sequence[AzureJailbreakEntry]
            List of entries to be evaluated, check the field type for the necessary keys

        settings : typing.Optional[AzureJailbreakSettings]
            Evaluator settings, check the field type for what settings this evaluator supports

        env : typing.Optional[typing.Dict[str, typing.Optional[str]]]
            Optional environment variables to override the server ones

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[AzureJailbreakEvaluateAzureJailbreakEvaluatePostResponseItem]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "azure/jailbreak/evaluate",
            method="POST",
            json={
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=typing.Sequence[AzureJailbreakEntry], direction="write"
                ),
                "settings": convert_and_respect_annotation_metadata(
                    object_=settings, annotation=typing.Optional[AzureJailbreakSettings], direction="write"
                ),
                "env": env,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[AzureJailbreakEvaluateAzureJailbreakEvaluatePostResponseItem],
                    parse_obj_as(
                        type_=typing.List[AzureJailbreakEvaluateAzureJailbreakEvaluatePostResponseItem],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def azure_prompt_injection_evaluate_azure_prompt_injection_evaluate_post(
        self,
        *,
        data: typing.Sequence[AzurePromptShieldEntry],
        settings: typing.Optional[AzurePromptShieldSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[AzurePromptInjectionEvaluateAzurePromptInjectionEvaluatePostResponseItem]]:
        """
        This evaluator checks for prompt injection attempt in the input and the contexts using Azure's Content Safety API.


        __Env vars:__ AZURE_CONTENT_SAFETY_ENDPOINT, AZURE_CONTENT_SAFETY_KEY

        __Docs:__ https://learn.microsoft.com/en-us/azure/ai-services/content-safety/concepts/jailbreak-detection

        Parameters
        ----------
        data : typing.Sequence[AzurePromptShieldEntry]
            List of entries to be evaluated, check the field type for the necessary keys

        settings : typing.Optional[AzurePromptShieldSettings]
            Evaluator settings, check the field type for what settings this evaluator supports

        env : typing.Optional[typing.Dict[str, typing.Optional[str]]]
            Optional environment variables to override the server ones

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[AzurePromptInjectionEvaluateAzurePromptInjectionEvaluatePostResponseItem]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "azure/prompt_injection/evaluate",
            method="POST",
            json={
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=typing.Sequence[AzurePromptShieldEntry], direction="write"
                ),
                "settings": convert_and_respect_annotation_metadata(
                    object_=settings, annotation=typing.Optional[AzurePromptShieldSettings], direction="write"
                ),
                "env": env,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[AzurePromptInjectionEvaluateAzurePromptInjectionEvaluatePostResponseItem],
                    parse_obj_as(
                        type_=typing.List[AzurePromptInjectionEvaluateAzurePromptInjectionEvaluatePostResponseItem],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def langevals_basic_evaluate_langevals_basic_evaluate_post(
        self,
        *,
        data: typing.Sequence[CustomBasicEntry],
        settings: typing.Optional[CustomBasicSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[LangevalsBasicEvaluateLangevalsBasicEvaluatePostResponseItem]]:
        """
        Allows you to check for simple text matches or regex evaluation.

        Parameters
        ----------
        data : typing.Sequence[CustomBasicEntry]
            List of entries to be evaluated, check the field type for the necessary keys

        settings : typing.Optional[CustomBasicSettings]
            Evaluator settings, check the field type for what settings this evaluator supports

        env : typing.Optional[typing.Dict[str, typing.Optional[str]]]
            Optional environment variables to override the server ones

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[LangevalsBasicEvaluateLangevalsBasicEvaluatePostResponseItem]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "langevals/basic/evaluate",
            method="POST",
            json={
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=typing.Sequence[CustomBasicEntry], direction="write"
                ),
                "settings": convert_and_respect_annotation_metadata(
                    object_=settings, annotation=typing.Optional[CustomBasicSettings], direction="write"
                ),
                "env": env,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[LangevalsBasicEvaluateLangevalsBasicEvaluatePostResponseItem],
                    parse_obj_as(
                        type_=typing.List[LangevalsBasicEvaluateLangevalsBasicEvaluatePostResponseItem],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def langevals_competitor_blocklist_evaluate_langevals_competitor_blocklist_evaluate_post(
        self,
        *,
        data: typing.Sequence[CompetitorBlocklistEntry],
        settings: typing.Optional[CompetitorBlocklistSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[
        typing.List[LangevalsCompetitorBlocklistEvaluateLangevalsCompetitorBlocklistEvaluatePostResponseItem]
    ]:
        """
        This evaluator checks if any of the specified competitors was mentioned


        __Docs:__ https://path/to/official/docs

        Parameters
        ----------
        data : typing.Sequence[CompetitorBlocklistEntry]
            List of entries to be evaluated, check the field type for the necessary keys

        settings : typing.Optional[CompetitorBlocklistSettings]
            Evaluator settings, check the field type for what settings this evaluator supports

        env : typing.Optional[typing.Dict[str, typing.Optional[str]]]
            Optional environment variables to override the server ones

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[LangevalsCompetitorBlocklistEvaluateLangevalsCompetitorBlocklistEvaluatePostResponseItem]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "langevals/competitor_blocklist/evaluate",
            method="POST",
            json={
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=typing.Sequence[CompetitorBlocklistEntry], direction="write"
                ),
                "settings": convert_and_respect_annotation_metadata(
                    object_=settings, annotation=typing.Optional[CompetitorBlocklistSettings], direction="write"
                ),
                "env": env,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[
                        LangevalsCompetitorBlocklistEvaluateLangevalsCompetitorBlocklistEvaluatePostResponseItem
                    ],
                    parse_obj_as(
                        type_=typing.List[
                            LangevalsCompetitorBlocklistEvaluateLangevalsCompetitorBlocklistEvaluatePostResponseItem
                        ],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def langevals_competitor_llm_evaluate_langevals_competitor_llm_evaluate_post(
        self,
        *,
        data: typing.Sequence[CompetitorLlmEntry],
        settings: typing.Optional[CompetitorLlmSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[LangevalsCompetitorLlmEvaluateLangevalsCompetitorLlmEvaluatePostResponseItem]]:
        """
        This evaluator use an LLM-as-judge to check if the conversation is related to competitors, without having to name them explicitly


        __Env vars:__ OPENAI_API_KEY, AZURE_API_KEY, AZURE_API_BASE

        Parameters
        ----------
        data : typing.Sequence[CompetitorLlmEntry]
            List of entries to be evaluated, check the field type for the necessary keys

        settings : typing.Optional[CompetitorLlmSettings]
            Evaluator settings, check the field type for what settings this evaluator supports

        env : typing.Optional[typing.Dict[str, typing.Optional[str]]]
            Optional environment variables to override the server ones

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[LangevalsCompetitorLlmEvaluateLangevalsCompetitorLlmEvaluatePostResponseItem]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "langevals/competitor_llm/evaluate",
            method="POST",
            json={
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=typing.Sequence[CompetitorLlmEntry], direction="write"
                ),
                "settings": convert_and_respect_annotation_metadata(
                    object_=settings, annotation=typing.Optional[CompetitorLlmSettings], direction="write"
                ),
                "env": env,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[LangevalsCompetitorLlmEvaluateLangevalsCompetitorLlmEvaluatePostResponseItem],
                    parse_obj_as(
                        type_=typing.List[LangevalsCompetitorLlmEvaluateLangevalsCompetitorLlmEvaluatePostResponseItem],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def langevals_competitor_llm_function_call_evaluate_langevals_competitor_llm_function_call_evaluate_post(
        self,
        *,
        data: typing.Sequence[CompetitorLlmFunctionCallEntry],
        settings: typing.Optional[CompetitorLlmFunctionCallSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[
        typing.List[
            LangevalsCompetitorLlmFunctionCallEvaluateLangevalsCompetitorLlmFunctionCallEvaluatePostResponseItem
        ]
    ]:
        """
        This evaluator implements LLM-as-a-judge with a function call approach to check if the message contains a mention of a competitor.


        __Env vars:__ OPENAI_API_KEY, AZURE_API_KEY, AZURE_API_BASE

        Parameters
        ----------
        data : typing.Sequence[CompetitorLlmFunctionCallEntry]
            List of entries to be evaluated, check the field type for the necessary keys

        settings : typing.Optional[CompetitorLlmFunctionCallSettings]
            Evaluator settings, check the field type for what settings this evaluator supports

        env : typing.Optional[typing.Dict[str, typing.Optional[str]]]
            Optional environment variables to override the server ones

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[LangevalsCompetitorLlmFunctionCallEvaluateLangevalsCompetitorLlmFunctionCallEvaluatePostResponseItem]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "langevals/competitor_llm_function_call/evaluate",
            method="POST",
            json={
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=typing.Sequence[CompetitorLlmFunctionCallEntry], direction="write"
                ),
                "settings": convert_and_respect_annotation_metadata(
                    object_=settings, annotation=typing.Optional[CompetitorLlmFunctionCallSettings], direction="write"
                ),
                "env": env,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[
                        LangevalsCompetitorLlmFunctionCallEvaluateLangevalsCompetitorLlmFunctionCallEvaluatePostResponseItem
                    ],
                    parse_obj_as(
                        type_=typing.List[
                            LangevalsCompetitorLlmFunctionCallEvaluateLangevalsCompetitorLlmFunctionCallEvaluatePostResponseItem
                        ],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def langevals_llm_boolean_evaluate_langevals_llm_boolean_evaluate_post(
        self,
        *,
        data: typing.Sequence[CustomLlmBooleanEntry],
        settings: typing.Optional[CustomLlmBooleanSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[LangevalsLlmBooleanEvaluateLangevalsLlmBooleanEvaluatePostResponseItem]]:
        """
        Use an LLM as a judge with a custom prompt to do a true/false boolean evaluation of the message.

        Parameters
        ----------
        data : typing.Sequence[CustomLlmBooleanEntry]
            List of entries to be evaluated, check the field type for the necessary keys

        settings : typing.Optional[CustomLlmBooleanSettings]
            Evaluator settings, check the field type for what settings this evaluator supports

        env : typing.Optional[typing.Dict[str, typing.Optional[str]]]
            Optional environment variables to override the server ones

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[LangevalsLlmBooleanEvaluateLangevalsLlmBooleanEvaluatePostResponseItem]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "langevals/llm_boolean/evaluate",
            method="POST",
            json={
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=typing.Sequence[CustomLlmBooleanEntry], direction="write"
                ),
                "settings": convert_and_respect_annotation_metadata(
                    object_=settings, annotation=typing.Optional[CustomLlmBooleanSettings], direction="write"
                ),
                "env": env,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[LangevalsLlmBooleanEvaluateLangevalsLlmBooleanEvaluatePostResponseItem],
                    parse_obj_as(
                        type_=typing.List[LangevalsLlmBooleanEvaluateLangevalsLlmBooleanEvaluatePostResponseItem],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def langevals_llm_score_evaluate_langevals_llm_score_evaluate_post(
        self,
        *,
        data: typing.Sequence[CustomLlmScoreEntry],
        settings: typing.Optional[CustomLlmScoreSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[LangevalsLlmScoreEvaluateLangevalsLlmScoreEvaluatePostResponseItem]]:
        """
        Use an LLM as a judge with custom prompt to do a numeric score evaluation of the message.

        Parameters
        ----------
        data : typing.Sequence[CustomLlmScoreEntry]
            List of entries to be evaluated, check the field type for the necessary keys

        settings : typing.Optional[CustomLlmScoreSettings]
            Evaluator settings, check the field type for what settings this evaluator supports

        env : typing.Optional[typing.Dict[str, typing.Optional[str]]]
            Optional environment variables to override the server ones

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[LangevalsLlmScoreEvaluateLangevalsLlmScoreEvaluatePostResponseItem]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "langevals/llm_score/evaluate",
            method="POST",
            json={
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=typing.Sequence[CustomLlmScoreEntry], direction="write"
                ),
                "settings": convert_and_respect_annotation_metadata(
                    object_=settings, annotation=typing.Optional[CustomLlmScoreSettings], direction="write"
                ),
                "env": env,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[LangevalsLlmScoreEvaluateLangevalsLlmScoreEvaluatePostResponseItem],
                    parse_obj_as(
                        type_=typing.List[LangevalsLlmScoreEvaluateLangevalsLlmScoreEvaluatePostResponseItem],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def langevals_off_topic_evaluate_langevals_off_topic_evaluate_post(
        self,
        *,
        data: typing.Sequence[OffTopicEntry],
        settings: typing.Optional[OffTopicSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[LangevalsOffTopicEvaluateLangevalsOffTopicEvaluatePostResponseItem]]:
        """
        This evaluator checks if the user message is concerning one of the allowed topics of the chatbot


        __Env vars:__ OPENAI_API_KEY, AZURE_API_KEY, AZURE_API_BASE

        Parameters
        ----------
        data : typing.Sequence[OffTopicEntry]
            List of entries to be evaluated, check the field type for the necessary keys

        settings : typing.Optional[OffTopicSettings]
            Evaluator settings, check the field type for what settings this evaluator supports

        env : typing.Optional[typing.Dict[str, typing.Optional[str]]]
            Optional environment variables to override the server ones

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[LangevalsOffTopicEvaluateLangevalsOffTopicEvaluatePostResponseItem]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "langevals/off_topic/evaluate",
            method="POST",
            json={
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=typing.Sequence[OffTopicEntry], direction="write"
                ),
                "settings": convert_and_respect_annotation_metadata(
                    object_=settings, annotation=typing.Optional[OffTopicSettings], direction="write"
                ),
                "env": env,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[LangevalsOffTopicEvaluateLangevalsOffTopicEvaluatePostResponseItem],
                    parse_obj_as(
                        type_=typing.List[LangevalsOffTopicEvaluateLangevalsOffTopicEvaluatePostResponseItem],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def langevals_product_sentiment_polarity_evaluate_langevals_product_sentiment_polarity_evaluate_post(
        self,
        *,
        data: typing.Sequence[ProductSentimentPolarityEntry],
        settings: typing.Optional[ProductSentimentPolaritySettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[
        typing.List[LangevalsProductSentimentPolarityEvaluateLangevalsProductSentimentPolarityEvaluatePostResponseItem]
    ]:
        """
        For messages about products, this evaluator checks for the nuanced sentiment direction of the LLM output, either very positive, subtly positive, subtly negative, or very negative.


        __Env vars:__ OPENAI_API_KEY, AZURE_API_KEY, AZURE_API_BASE

        Parameters
        ----------
        data : typing.Sequence[ProductSentimentPolarityEntry]
            List of entries to be evaluated, check the field type for the necessary keys

        settings : typing.Optional[ProductSentimentPolaritySettings]
            Evaluator settings, check the field type for what settings this evaluator supports

        env : typing.Optional[typing.Dict[str, typing.Optional[str]]]
            Optional environment variables to override the server ones

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[LangevalsProductSentimentPolarityEvaluateLangevalsProductSentimentPolarityEvaluatePostResponseItem]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "langevals/product_sentiment_polarity/evaluate",
            method="POST",
            json={
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=typing.Sequence[ProductSentimentPolarityEntry], direction="write"
                ),
                "settings": convert_and_respect_annotation_metadata(
                    object_=settings, annotation=typing.Optional[ProductSentimentPolaritySettings], direction="write"
                ),
                "env": env,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[
                        LangevalsProductSentimentPolarityEvaluateLangevalsProductSentimentPolarityEvaluatePostResponseItem
                    ],
                    parse_obj_as(
                        type_=typing.List[
                            LangevalsProductSentimentPolarityEvaluateLangevalsProductSentimentPolarityEvaluatePostResponseItem
                        ],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def langevals_similarity_evaluate_langevals_similarity_evaluate_post(
        self,
        *,
        data: typing.Sequence[CustomSimilarityEntry],
        settings: typing.Optional[CustomSimilaritySettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[LangevalsSimilarityEvaluateLangevalsSimilarityEvaluatePostResponseItem]]:
        """
        Allows you to check for semantic similarity or dissimilarity between input and output and a
        target value, so you can avoid sentences that you don't want to be present without having to
        match on the exact text.


        __Env vars:__ OPENAI_API_KEY, AZURE_API_KEY, AZURE_API_BASE

        Parameters
        ----------
        data : typing.Sequence[CustomSimilarityEntry]
            List of entries to be evaluated, check the field type for the necessary keys

        settings : typing.Optional[CustomSimilaritySettings]
            Evaluator settings, check the field type for what settings this evaluator supports

        env : typing.Optional[typing.Dict[str, typing.Optional[str]]]
            Optional environment variables to override the server ones

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[LangevalsSimilarityEvaluateLangevalsSimilarityEvaluatePostResponseItem]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "langevals/similarity/evaluate",
            method="POST",
            json={
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=typing.Sequence[CustomSimilarityEntry], direction="write"
                ),
                "settings": convert_and_respect_annotation_metadata(
                    object_=settings, annotation=typing.Optional[CustomSimilaritySettings], direction="write"
                ),
                "env": env,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[LangevalsSimilarityEvaluateLangevalsSimilarityEvaluatePostResponseItem],
                    parse_obj_as(
                        type_=typing.List[LangevalsSimilarityEvaluateLangevalsSimilarityEvaluatePostResponseItem],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def openai_moderation_evaluate_openai_moderation_evaluate_post(
        self,
        *,
        data: typing.Sequence[OpenAiModerationEntry],
        settings: typing.Optional[OpenAiModerationSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[OpenaiModerationEvaluateOpenaiModerationEvaluatePostResponseItem]]:
        """
        This evaluator uses OpenAI's moderation API to detect potentially harmful content in text,
        including harassment, hate speech, self-harm, sexual content, and violence.


        __Env vars:__ OPENAI_API_KEY

        __Docs:__ https://platform.openai.com/docs/guides/moderation/overview

        Parameters
        ----------
        data : typing.Sequence[OpenAiModerationEntry]
            List of entries to be evaluated, check the field type for the necessary keys

        settings : typing.Optional[OpenAiModerationSettings]
            Evaluator settings, check the field type for what settings this evaluator supports

        env : typing.Optional[typing.Dict[str, typing.Optional[str]]]
            Optional environment variables to override the server ones

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[OpenaiModerationEvaluateOpenaiModerationEvaluatePostResponseItem]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "openai/moderation/evaluate",
            method="POST",
            json={
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=typing.Sequence[OpenAiModerationEntry], direction="write"
                ),
                "settings": convert_and_respect_annotation_metadata(
                    object_=settings, annotation=typing.Optional[OpenAiModerationSettings], direction="write"
                ),
                "env": env,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[OpenaiModerationEvaluateOpenaiModerationEvaluatePostResponseItem],
                    parse_obj_as(
                        type_=typing.List[OpenaiModerationEvaluateOpenaiModerationEvaluatePostResponseItem],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def haystack_faithfulness_evaluate_haystack_faithfulness_evaluate_post(
        self,
        *,
        data: typing.Sequence[HaystackFaithfulnessEntry],
        settings: typing.Optional[HaystackFaithfulnessSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[HaystackFaithfulnessEvaluateHaystackFaithfulnessEvaluatePostResponseItem]]:
        """
        This evaluator assesses the extent to which the generated answer is consistent with the provided context. Higher scores indicate better faithfulness to the context, useful for detecting hallucinations.


        __Docs:__ https://docs.haystack.deepset.ai/docs/faithfulnessevaluator

        Parameters
        ----------
        data : typing.Sequence[HaystackFaithfulnessEntry]
            List of entries to be evaluated, check the field type for the necessary keys

        settings : typing.Optional[HaystackFaithfulnessSettings]
            Evaluator settings, check the field type for what settings this evaluator supports

        env : typing.Optional[typing.Dict[str, typing.Optional[str]]]
            Optional environment variables to override the server ones

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[HaystackFaithfulnessEvaluateHaystackFaithfulnessEvaluatePostResponseItem]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "haystack/faithfulness/evaluate",
            method="POST",
            json={
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=typing.Sequence[HaystackFaithfulnessEntry], direction="write"
                ),
                "settings": convert_and_respect_annotation_metadata(
                    object_=settings, annotation=typing.Optional[HaystackFaithfulnessSettings], direction="write"
                ),
                "env": env,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[HaystackFaithfulnessEvaluateHaystackFaithfulnessEvaluatePostResponseItem],
                    parse_obj_as(
                        type_=typing.List[HaystackFaithfulnessEvaluateHaystackFaithfulnessEvaluatePostResponseItem],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def google_cloud_dlp_pii_detection_evaluate_google_cloud_dlp_pii_detection_evaluate_post(
        self,
        *,
        data: typing.Sequence[GoogleCloudDlppiiDetectionEntry],
        settings: typing.Optional[GoogleCloudDlppiiDetectionSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[
        typing.List[GoogleCloudDlpPiiDetectionEvaluateGoogleCloudDlpPiiDetectionEvaluatePostResponseItem]
    ]:
        """
        Google DLP PII detects personally identifiable information in text, including phone numbers, email addresses, and
        social security numbers. It allows customization of the detection threshold and the specific types of PII to check.


        __Env vars:__ GOOGLE_APPLICATION_CREDENTIALS

        __Docs:__ https://cloud.google.com/sensitive-data-protection/docs/apis

        Parameters
        ----------
        data : typing.Sequence[GoogleCloudDlppiiDetectionEntry]
            List of entries to be evaluated, check the field type for the necessary keys

        settings : typing.Optional[GoogleCloudDlppiiDetectionSettings]
            Evaluator settings, check the field type for what settings this evaluator supports

        env : typing.Optional[typing.Dict[str, typing.Optional[str]]]
            Optional environment variables to override the server ones

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[GoogleCloudDlpPiiDetectionEvaluateGoogleCloudDlpPiiDetectionEvaluatePostResponseItem]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "google_cloud/dlp_pii_detection/evaluate",
            method="POST",
            json={
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=typing.Sequence[GoogleCloudDlppiiDetectionEntry], direction="write"
                ),
                "settings": convert_and_respect_annotation_metadata(
                    object_=settings, annotation=typing.Optional[GoogleCloudDlppiiDetectionSettings], direction="write"
                ),
                "env": env,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[GoogleCloudDlpPiiDetectionEvaluateGoogleCloudDlpPiiDetectionEvaluatePostResponseItem],
                    parse_obj_as(
                        type_=typing.List[
                            GoogleCloudDlpPiiDetectionEvaluateGoogleCloudDlpPiiDetectionEvaluatePostResponseItem
                        ],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawFernApi:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def aws_comprehend_pii_detection_evaluate_aws_comprehend_pii_detection_evaluate_post(
        self,
        *,
        data: typing.Sequence[AwsComprehendPiiDetectionEntry],
        settings: typing.Optional[AwsComprehendPiiDetectionSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[
        typing.List[AwsComprehendPiiDetectionEvaluateAwsComprehendPiiDetectionEvaluatePostResponseItem]
    ]:
        """
        Amazon Comprehend PII detects personally identifiable information in text, including phone numbers, email addresses, and
        social security numbers. It allows customization of the detection threshold and the specific types of PII to check.


        __Env vars:__ AWS_COMPREHEND_ACCESS_KEY_ID, AWS_COMPREHEND_SECRET_ACCESS_KEY

        __Docs:__ https://docs.aws.amazon.com/comprehend/latest/dg/how-pii.html

        Parameters
        ----------
        data : typing.Sequence[AwsComprehendPiiDetectionEntry]
            List of entries to be evaluated, check the field type for the necessary keys

        settings : typing.Optional[AwsComprehendPiiDetectionSettings]
            Evaluator settings, check the field type for what settings this evaluator supports

        env : typing.Optional[typing.Dict[str, typing.Optional[str]]]
            Optional environment variables to override the server ones

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[AwsComprehendPiiDetectionEvaluateAwsComprehendPiiDetectionEvaluatePostResponseItem]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "aws/comprehend_pii_detection/evaluate",
            method="POST",
            json={
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=typing.Sequence[AwsComprehendPiiDetectionEntry], direction="write"
                ),
                "settings": convert_and_respect_annotation_metadata(
                    object_=settings, annotation=typing.Optional[AwsComprehendPiiDetectionSettings], direction="write"
                ),
                "env": env,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[AwsComprehendPiiDetectionEvaluateAwsComprehendPiiDetectionEvaluatePostResponseItem],
                    parse_obj_as(
                        type_=typing.List[
                            AwsComprehendPiiDetectionEvaluateAwsComprehendPiiDetectionEvaluatePostResponseItem
                        ],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def lingua_language_detection_evaluate_lingua_language_detection_evaluate_post(
        self,
        *,
        data: typing.Sequence[LinguaLanguageDetectionEntry],
        settings: typing.Optional[LinguaLanguageDetectionSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[LinguaLanguageDetectionEvaluateLinguaLanguageDetectionEvaluatePostResponseItem]]:
        """
        This evaluator detects the language of the input and output text to check for example if the generated answer is in the same language as the prompt,
        or if it's in a specific expected language.


        __Docs:__ https://github.com/pemistahl/lingua-py

        Parameters
        ----------
        data : typing.Sequence[LinguaLanguageDetectionEntry]
            List of entries to be evaluated, check the field type for the necessary keys

        settings : typing.Optional[LinguaLanguageDetectionSettings]
            Evaluator settings, check the field type for what settings this evaluator supports

        env : typing.Optional[typing.Dict[str, typing.Optional[str]]]
            Optional environment variables to override the server ones

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[LinguaLanguageDetectionEvaluateLinguaLanguageDetectionEvaluatePostResponseItem]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "lingua/language_detection/evaluate",
            method="POST",
            json={
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=typing.Sequence[LinguaLanguageDetectionEntry], direction="write"
                ),
                "settings": convert_and_respect_annotation_metadata(
                    object_=settings, annotation=typing.Optional[LinguaLanguageDetectionSettings], direction="write"
                ),
                "env": env,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[LinguaLanguageDetectionEvaluateLinguaLanguageDetectionEvaluatePostResponseItem],
                    parse_obj_as(
                        type_=typing.List[
                            LinguaLanguageDetectionEvaluateLinguaLanguageDetectionEvaluatePostResponseItem
                        ],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ragas_answer_relevancy_evaluate_ragas_answer_relevancy_evaluate_post(
        self,
        *,
        data: typing.Sequence[RagasAnswerRelevancyEntry],
        settings: typing.Optional[RagasSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[RagasAnswerRelevancyEvaluateRagasAnswerRelevancyEvaluatePostResponseItem]]:
        """
        This evaluator focuses on assessing how pertinent the generated answer is to the given prompt. Higher scores indicate better relevancy.


        __Docs:__ https://docs.ragas.io/en/latest/concepts/metrics/answer_relevance.html

        Parameters
        ----------
        data : typing.Sequence[RagasAnswerRelevancyEntry]
            List of entries to be evaluated, check the field type for the necessary keys

        settings : typing.Optional[RagasSettings]
            Evaluator settings, check the field type for what settings this evaluator supports

        env : typing.Optional[typing.Dict[str, typing.Optional[str]]]
            Optional environment variables to override the server ones

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[RagasAnswerRelevancyEvaluateRagasAnswerRelevancyEvaluatePostResponseItem]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "ragas/answer_relevancy/evaluate",
            method="POST",
            json={
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=typing.Sequence[RagasAnswerRelevancyEntry], direction="write"
                ),
                "settings": convert_and_respect_annotation_metadata(
                    object_=settings, annotation=typing.Optional[RagasSettings], direction="write"
                ),
                "env": env,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[RagasAnswerRelevancyEvaluateRagasAnswerRelevancyEvaluatePostResponseItem],
                    parse_obj_as(
                        type_=typing.List[RagasAnswerRelevancyEvaluateRagasAnswerRelevancyEvaluatePostResponseItem],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ragas_context_precision_evaluate_ragas_context_precision_evaluate_post(
        self,
        *,
        data: typing.Sequence[RagasContextPrecisionEntry],
        settings: typing.Optional[RagasSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[RagasContextPrecisionEvaluateRagasContextPrecisionEvaluatePostResponseItem]]:
        """
        This metric evaluates whether all of the ground-truth relevant items present in the contexts are ranked higher or not. Higher scores indicate better precision.


        __Docs:__ https://docs.ragas.io/en/latest/concepts/metrics/context_precision.html

        Parameters
        ----------
        data : typing.Sequence[RagasContextPrecisionEntry]
            List of entries to be evaluated, check the field type for the necessary keys

        settings : typing.Optional[RagasSettings]
            Evaluator settings, check the field type for what settings this evaluator supports

        env : typing.Optional[typing.Dict[str, typing.Optional[str]]]
            Optional environment variables to override the server ones

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[RagasContextPrecisionEvaluateRagasContextPrecisionEvaluatePostResponseItem]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "ragas/context_precision/evaluate",
            method="POST",
            json={
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=typing.Sequence[RagasContextPrecisionEntry], direction="write"
                ),
                "settings": convert_and_respect_annotation_metadata(
                    object_=settings, annotation=typing.Optional[RagasSettings], direction="write"
                ),
                "env": env,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[RagasContextPrecisionEvaluateRagasContextPrecisionEvaluatePostResponseItem],
                    parse_obj_as(
                        type_=typing.List[RagasContextPrecisionEvaluateRagasContextPrecisionEvaluatePostResponseItem],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ragas_context_recall_evaluate_ragas_context_recall_evaluate_post(
        self,
        *,
        data: typing.Sequence[RagasContextRecallEntry],
        settings: typing.Optional[RagasSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[RagasContextRecallEvaluateRagasContextRecallEvaluatePostResponseItem]]:
        """
        This evaluator measures the extent to which the retrieved context aligns with the annotated answer, treated as the ground truth. Higher values indicate better performance.


        __Docs:__ https://docs.ragas.io/en/latest/concepts/metrics/context_recall.html

        Parameters
        ----------
        data : typing.Sequence[RagasContextRecallEntry]
            List of entries to be evaluated, check the field type for the necessary keys

        settings : typing.Optional[RagasSettings]
            Evaluator settings, check the field type for what settings this evaluator supports

        env : typing.Optional[typing.Dict[str, typing.Optional[str]]]
            Optional environment variables to override the server ones

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[RagasContextRecallEvaluateRagasContextRecallEvaluatePostResponseItem]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "ragas/context_recall/evaluate",
            method="POST",
            json={
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=typing.Sequence[RagasContextRecallEntry], direction="write"
                ),
                "settings": convert_and_respect_annotation_metadata(
                    object_=settings, annotation=typing.Optional[RagasSettings], direction="write"
                ),
                "env": env,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[RagasContextRecallEvaluateRagasContextRecallEvaluatePostResponseItem],
                    parse_obj_as(
                        type_=typing.List[RagasContextRecallEvaluateRagasContextRecallEvaluatePostResponseItem],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ragas_context_relevancy_evaluate_ragas_context_relevancy_evaluate_post(
        self,
        *,
        data: typing.Sequence[RagasContextRelevancyEntry],
        settings: typing.Optional[RagasSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[RagasContextRelevancyEvaluateRagasContextRelevancyEvaluatePostResponseItem]]:
        """
        This metric gauges the relevancy of the retrieved context, calculated based on both the question and contexts. The values fall within the range of (0, 1), with higher values indicating better relevancy.


        __Docs:__ https://docs.ragas.io/en/latest/concepts/metrics/context_relevancy.html

        Parameters
        ----------
        data : typing.Sequence[RagasContextRelevancyEntry]
            List of entries to be evaluated, check the field type for the necessary keys

        settings : typing.Optional[RagasSettings]
            Evaluator settings, check the field type for what settings this evaluator supports

        env : typing.Optional[typing.Dict[str, typing.Optional[str]]]
            Optional environment variables to override the server ones

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[RagasContextRelevancyEvaluateRagasContextRelevancyEvaluatePostResponseItem]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "ragas/context_relevancy/evaluate",
            method="POST",
            json={
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=typing.Sequence[RagasContextRelevancyEntry], direction="write"
                ),
                "settings": convert_and_respect_annotation_metadata(
                    object_=settings, annotation=typing.Optional[RagasSettings], direction="write"
                ),
                "env": env,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[RagasContextRelevancyEvaluateRagasContextRelevancyEvaluatePostResponseItem],
                    parse_obj_as(
                        type_=typing.List[RagasContextRelevancyEvaluateRagasContextRelevancyEvaluatePostResponseItem],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ragas_context_utilization_evaluate_ragas_context_utilization_evaluate_post(
        self,
        *,
        data: typing.Sequence[RagasContextUtilizationEntry],
        settings: typing.Optional[RagasSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[RagasContextUtilizationEvaluateRagasContextUtilizationEvaluatePostResponseItem]]:
        """
        This metric evaluates whether all of the output relevant items present in the contexts are ranked higher or not. Higher scores indicate better utilization.


        __Docs:__ https://docs.ragas.io/en/latest/concepts/metrics/context_precision.html

        Parameters
        ----------
        data : typing.Sequence[RagasContextUtilizationEntry]
            List of entries to be evaluated, check the field type for the necessary keys

        settings : typing.Optional[RagasSettings]
            Evaluator settings, check the field type for what settings this evaluator supports

        env : typing.Optional[typing.Dict[str, typing.Optional[str]]]
            Optional environment variables to override the server ones

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[RagasContextUtilizationEvaluateRagasContextUtilizationEvaluatePostResponseItem]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "ragas/context_utilization/evaluate",
            method="POST",
            json={
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=typing.Sequence[RagasContextUtilizationEntry], direction="write"
                ),
                "settings": convert_and_respect_annotation_metadata(
                    object_=settings, annotation=typing.Optional[RagasSettings], direction="write"
                ),
                "env": env,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[RagasContextUtilizationEvaluateRagasContextUtilizationEvaluatePostResponseItem],
                    parse_obj_as(
                        type_=typing.List[
                            RagasContextUtilizationEvaluateRagasContextUtilizationEvaluatePostResponseItem
                        ],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ragas_faithfulness_evaluate_ragas_faithfulness_evaluate_post(
        self,
        *,
        data: typing.Sequence[RagasFaithfulnessEntry],
        settings: typing.Optional[RagasSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[RagasFaithfulnessEvaluateRagasFaithfulnessEvaluatePostResponseItem]]:
        """
        This evaluator assesses the extent to which the generated answer is consistent with the provided context. Higher scores indicate better faithfulness to the context, useful for detecting hallucinations.


        __Docs:__ https://docs.ragas.io/en/latest/concepts/metrics/faithfulness.html

        Parameters
        ----------
        data : typing.Sequence[RagasFaithfulnessEntry]
            List of entries to be evaluated, check the field type for the necessary keys

        settings : typing.Optional[RagasSettings]
            Evaluator settings, check the field type for what settings this evaluator supports

        env : typing.Optional[typing.Dict[str, typing.Optional[str]]]
            Optional environment variables to override the server ones

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[RagasFaithfulnessEvaluateRagasFaithfulnessEvaluatePostResponseItem]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "ragas/faithfulness/evaluate",
            method="POST",
            json={
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=typing.Sequence[RagasFaithfulnessEntry], direction="write"
                ),
                "settings": convert_and_respect_annotation_metadata(
                    object_=settings, annotation=typing.Optional[RagasSettings], direction="write"
                ),
                "env": env,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[RagasFaithfulnessEvaluateRagasFaithfulnessEvaluatePostResponseItem],
                    parse_obj_as(
                        type_=typing.List[RagasFaithfulnessEvaluateRagasFaithfulnessEvaluatePostResponseItem],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def azure_content_safety_evaluate_azure_content_safety_evaluate_post(
        self,
        *,
        data: typing.Sequence[AzureContentSafetyEntry],
        settings: typing.Optional[AzureContentSafetySettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[AzureContentSafetyEvaluateAzureContentSafetyEvaluatePostResponseItem]]:
        """
        This evaluator detects potentially unsafe content in text, including hate speech,
        self-harm, sexual content, and violence. It allows customization of the severity
        threshold and the specific categories to check.


        __Env vars:__ AZURE_CONTENT_SAFETY_ENDPOINT, AZURE_CONTENT_SAFETY_KEY

        __Docs:__ https://learn.microsoft.com/en-us/azure/ai-services/content-safety/quickstart-text

        Parameters
        ----------
        data : typing.Sequence[AzureContentSafetyEntry]
            List of entries to be evaluated, check the field type for the necessary keys

        settings : typing.Optional[AzureContentSafetySettings]
            Evaluator settings, check the field type for what settings this evaluator supports

        env : typing.Optional[typing.Dict[str, typing.Optional[str]]]
            Optional environment variables to override the server ones

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[AzureContentSafetyEvaluateAzureContentSafetyEvaluatePostResponseItem]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "azure/content_safety/evaluate",
            method="POST",
            json={
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=typing.Sequence[AzureContentSafetyEntry], direction="write"
                ),
                "settings": convert_and_respect_annotation_metadata(
                    object_=settings, annotation=typing.Optional[AzureContentSafetySettings], direction="write"
                ),
                "env": env,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[AzureContentSafetyEvaluateAzureContentSafetyEvaluatePostResponseItem],
                    parse_obj_as(
                        type_=typing.List[AzureContentSafetyEvaluateAzureContentSafetyEvaluatePostResponseItem],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def azure_jailbreak_evaluate_azure_jailbreak_evaluate_post(
        self,
        *,
        data: typing.Sequence[AzureJailbreakEntry],
        settings: typing.Optional[AzureJailbreakSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[AzureJailbreakEvaluateAzureJailbreakEvaluatePostResponseItem]]:
        """
        This evaluator checks for jailbreak-attempt in the input using Azure's Content Safety API.


        __Env vars:__ AZURE_CONTENT_SAFETY_ENDPOINT, AZURE_CONTENT_SAFETY_KEY

        Parameters
        ----------
        data : typing.Sequence[AzureJailbreakEntry]
            List of entries to be evaluated, check the field type for the necessary keys

        settings : typing.Optional[AzureJailbreakSettings]
            Evaluator settings, check the field type for what settings this evaluator supports

        env : typing.Optional[typing.Dict[str, typing.Optional[str]]]
            Optional environment variables to override the server ones

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[AzureJailbreakEvaluateAzureJailbreakEvaluatePostResponseItem]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "azure/jailbreak/evaluate",
            method="POST",
            json={
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=typing.Sequence[AzureJailbreakEntry], direction="write"
                ),
                "settings": convert_and_respect_annotation_metadata(
                    object_=settings, annotation=typing.Optional[AzureJailbreakSettings], direction="write"
                ),
                "env": env,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[AzureJailbreakEvaluateAzureJailbreakEvaluatePostResponseItem],
                    parse_obj_as(
                        type_=typing.List[AzureJailbreakEvaluateAzureJailbreakEvaluatePostResponseItem],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def azure_prompt_injection_evaluate_azure_prompt_injection_evaluate_post(
        self,
        *,
        data: typing.Sequence[AzurePromptShieldEntry],
        settings: typing.Optional[AzurePromptShieldSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[AzurePromptInjectionEvaluateAzurePromptInjectionEvaluatePostResponseItem]]:
        """
        This evaluator checks for prompt injection attempt in the input and the contexts using Azure's Content Safety API.


        __Env vars:__ AZURE_CONTENT_SAFETY_ENDPOINT, AZURE_CONTENT_SAFETY_KEY

        __Docs:__ https://learn.microsoft.com/en-us/azure/ai-services/content-safety/concepts/jailbreak-detection

        Parameters
        ----------
        data : typing.Sequence[AzurePromptShieldEntry]
            List of entries to be evaluated, check the field type for the necessary keys

        settings : typing.Optional[AzurePromptShieldSettings]
            Evaluator settings, check the field type for what settings this evaluator supports

        env : typing.Optional[typing.Dict[str, typing.Optional[str]]]
            Optional environment variables to override the server ones

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[AzurePromptInjectionEvaluateAzurePromptInjectionEvaluatePostResponseItem]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "azure/prompt_injection/evaluate",
            method="POST",
            json={
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=typing.Sequence[AzurePromptShieldEntry], direction="write"
                ),
                "settings": convert_and_respect_annotation_metadata(
                    object_=settings, annotation=typing.Optional[AzurePromptShieldSettings], direction="write"
                ),
                "env": env,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[AzurePromptInjectionEvaluateAzurePromptInjectionEvaluatePostResponseItem],
                    parse_obj_as(
                        type_=typing.List[AzurePromptInjectionEvaluateAzurePromptInjectionEvaluatePostResponseItem],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def langevals_basic_evaluate_langevals_basic_evaluate_post(
        self,
        *,
        data: typing.Sequence[CustomBasicEntry],
        settings: typing.Optional[CustomBasicSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[LangevalsBasicEvaluateLangevalsBasicEvaluatePostResponseItem]]:
        """
        Allows you to check for simple text matches or regex evaluation.

        Parameters
        ----------
        data : typing.Sequence[CustomBasicEntry]
            List of entries to be evaluated, check the field type for the necessary keys

        settings : typing.Optional[CustomBasicSettings]
            Evaluator settings, check the field type for what settings this evaluator supports

        env : typing.Optional[typing.Dict[str, typing.Optional[str]]]
            Optional environment variables to override the server ones

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[LangevalsBasicEvaluateLangevalsBasicEvaluatePostResponseItem]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "langevals/basic/evaluate",
            method="POST",
            json={
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=typing.Sequence[CustomBasicEntry], direction="write"
                ),
                "settings": convert_and_respect_annotation_metadata(
                    object_=settings, annotation=typing.Optional[CustomBasicSettings], direction="write"
                ),
                "env": env,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[LangevalsBasicEvaluateLangevalsBasicEvaluatePostResponseItem],
                    parse_obj_as(
                        type_=typing.List[LangevalsBasicEvaluateLangevalsBasicEvaluatePostResponseItem],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def langevals_competitor_blocklist_evaluate_langevals_competitor_blocklist_evaluate_post(
        self,
        *,
        data: typing.Sequence[CompetitorBlocklistEntry],
        settings: typing.Optional[CompetitorBlocklistSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[
        typing.List[LangevalsCompetitorBlocklistEvaluateLangevalsCompetitorBlocklistEvaluatePostResponseItem]
    ]:
        """
        This evaluator checks if any of the specified competitors was mentioned


        __Docs:__ https://path/to/official/docs

        Parameters
        ----------
        data : typing.Sequence[CompetitorBlocklistEntry]
            List of entries to be evaluated, check the field type for the necessary keys

        settings : typing.Optional[CompetitorBlocklistSettings]
            Evaluator settings, check the field type for what settings this evaluator supports

        env : typing.Optional[typing.Dict[str, typing.Optional[str]]]
            Optional environment variables to override the server ones

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[LangevalsCompetitorBlocklistEvaluateLangevalsCompetitorBlocklistEvaluatePostResponseItem]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "langevals/competitor_blocklist/evaluate",
            method="POST",
            json={
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=typing.Sequence[CompetitorBlocklistEntry], direction="write"
                ),
                "settings": convert_and_respect_annotation_metadata(
                    object_=settings, annotation=typing.Optional[CompetitorBlocklistSettings], direction="write"
                ),
                "env": env,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[
                        LangevalsCompetitorBlocklistEvaluateLangevalsCompetitorBlocklistEvaluatePostResponseItem
                    ],
                    parse_obj_as(
                        type_=typing.List[
                            LangevalsCompetitorBlocklistEvaluateLangevalsCompetitorBlocklistEvaluatePostResponseItem
                        ],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def langevals_competitor_llm_evaluate_langevals_competitor_llm_evaluate_post(
        self,
        *,
        data: typing.Sequence[CompetitorLlmEntry],
        settings: typing.Optional[CompetitorLlmSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[LangevalsCompetitorLlmEvaluateLangevalsCompetitorLlmEvaluatePostResponseItem]]:
        """
        This evaluator use an LLM-as-judge to check if the conversation is related to competitors, without having to name them explicitly


        __Env vars:__ OPENAI_API_KEY, AZURE_API_KEY, AZURE_API_BASE

        Parameters
        ----------
        data : typing.Sequence[CompetitorLlmEntry]
            List of entries to be evaluated, check the field type for the necessary keys

        settings : typing.Optional[CompetitorLlmSettings]
            Evaluator settings, check the field type for what settings this evaluator supports

        env : typing.Optional[typing.Dict[str, typing.Optional[str]]]
            Optional environment variables to override the server ones

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[LangevalsCompetitorLlmEvaluateLangevalsCompetitorLlmEvaluatePostResponseItem]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "langevals/competitor_llm/evaluate",
            method="POST",
            json={
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=typing.Sequence[CompetitorLlmEntry], direction="write"
                ),
                "settings": convert_and_respect_annotation_metadata(
                    object_=settings, annotation=typing.Optional[CompetitorLlmSettings], direction="write"
                ),
                "env": env,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[LangevalsCompetitorLlmEvaluateLangevalsCompetitorLlmEvaluatePostResponseItem],
                    parse_obj_as(
                        type_=typing.List[LangevalsCompetitorLlmEvaluateLangevalsCompetitorLlmEvaluatePostResponseItem],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def langevals_competitor_llm_function_call_evaluate_langevals_competitor_llm_function_call_evaluate_post(
        self,
        *,
        data: typing.Sequence[CompetitorLlmFunctionCallEntry],
        settings: typing.Optional[CompetitorLlmFunctionCallSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[
        typing.List[
            LangevalsCompetitorLlmFunctionCallEvaluateLangevalsCompetitorLlmFunctionCallEvaluatePostResponseItem
        ]
    ]:
        """
        This evaluator implements LLM-as-a-judge with a function call approach to check if the message contains a mention of a competitor.


        __Env vars:__ OPENAI_API_KEY, AZURE_API_KEY, AZURE_API_BASE

        Parameters
        ----------
        data : typing.Sequence[CompetitorLlmFunctionCallEntry]
            List of entries to be evaluated, check the field type for the necessary keys

        settings : typing.Optional[CompetitorLlmFunctionCallSettings]
            Evaluator settings, check the field type for what settings this evaluator supports

        env : typing.Optional[typing.Dict[str, typing.Optional[str]]]
            Optional environment variables to override the server ones

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[LangevalsCompetitorLlmFunctionCallEvaluateLangevalsCompetitorLlmFunctionCallEvaluatePostResponseItem]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "langevals/competitor_llm_function_call/evaluate",
            method="POST",
            json={
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=typing.Sequence[CompetitorLlmFunctionCallEntry], direction="write"
                ),
                "settings": convert_and_respect_annotation_metadata(
                    object_=settings, annotation=typing.Optional[CompetitorLlmFunctionCallSettings], direction="write"
                ),
                "env": env,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[
                        LangevalsCompetitorLlmFunctionCallEvaluateLangevalsCompetitorLlmFunctionCallEvaluatePostResponseItem
                    ],
                    parse_obj_as(
                        type_=typing.List[
                            LangevalsCompetitorLlmFunctionCallEvaluateLangevalsCompetitorLlmFunctionCallEvaluatePostResponseItem
                        ],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def langevals_llm_boolean_evaluate_langevals_llm_boolean_evaluate_post(
        self,
        *,
        data: typing.Sequence[CustomLlmBooleanEntry],
        settings: typing.Optional[CustomLlmBooleanSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[LangevalsLlmBooleanEvaluateLangevalsLlmBooleanEvaluatePostResponseItem]]:
        """
        Use an LLM as a judge with a custom prompt to do a true/false boolean evaluation of the message.

        Parameters
        ----------
        data : typing.Sequence[CustomLlmBooleanEntry]
            List of entries to be evaluated, check the field type for the necessary keys

        settings : typing.Optional[CustomLlmBooleanSettings]
            Evaluator settings, check the field type for what settings this evaluator supports

        env : typing.Optional[typing.Dict[str, typing.Optional[str]]]
            Optional environment variables to override the server ones

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[LangevalsLlmBooleanEvaluateLangevalsLlmBooleanEvaluatePostResponseItem]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "langevals/llm_boolean/evaluate",
            method="POST",
            json={
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=typing.Sequence[CustomLlmBooleanEntry], direction="write"
                ),
                "settings": convert_and_respect_annotation_metadata(
                    object_=settings, annotation=typing.Optional[CustomLlmBooleanSettings], direction="write"
                ),
                "env": env,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[LangevalsLlmBooleanEvaluateLangevalsLlmBooleanEvaluatePostResponseItem],
                    parse_obj_as(
                        type_=typing.List[LangevalsLlmBooleanEvaluateLangevalsLlmBooleanEvaluatePostResponseItem],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def langevals_llm_score_evaluate_langevals_llm_score_evaluate_post(
        self,
        *,
        data: typing.Sequence[CustomLlmScoreEntry],
        settings: typing.Optional[CustomLlmScoreSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[LangevalsLlmScoreEvaluateLangevalsLlmScoreEvaluatePostResponseItem]]:
        """
        Use an LLM as a judge with custom prompt to do a numeric score evaluation of the message.

        Parameters
        ----------
        data : typing.Sequence[CustomLlmScoreEntry]
            List of entries to be evaluated, check the field type for the necessary keys

        settings : typing.Optional[CustomLlmScoreSettings]
            Evaluator settings, check the field type for what settings this evaluator supports

        env : typing.Optional[typing.Dict[str, typing.Optional[str]]]
            Optional environment variables to override the server ones

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[LangevalsLlmScoreEvaluateLangevalsLlmScoreEvaluatePostResponseItem]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "langevals/llm_score/evaluate",
            method="POST",
            json={
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=typing.Sequence[CustomLlmScoreEntry], direction="write"
                ),
                "settings": convert_and_respect_annotation_metadata(
                    object_=settings, annotation=typing.Optional[CustomLlmScoreSettings], direction="write"
                ),
                "env": env,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[LangevalsLlmScoreEvaluateLangevalsLlmScoreEvaluatePostResponseItem],
                    parse_obj_as(
                        type_=typing.List[LangevalsLlmScoreEvaluateLangevalsLlmScoreEvaluatePostResponseItem],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def langevals_off_topic_evaluate_langevals_off_topic_evaluate_post(
        self,
        *,
        data: typing.Sequence[OffTopicEntry],
        settings: typing.Optional[OffTopicSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[LangevalsOffTopicEvaluateLangevalsOffTopicEvaluatePostResponseItem]]:
        """
        This evaluator checks if the user message is concerning one of the allowed topics of the chatbot


        __Env vars:__ OPENAI_API_KEY, AZURE_API_KEY, AZURE_API_BASE

        Parameters
        ----------
        data : typing.Sequence[OffTopicEntry]
            List of entries to be evaluated, check the field type for the necessary keys

        settings : typing.Optional[OffTopicSettings]
            Evaluator settings, check the field type for what settings this evaluator supports

        env : typing.Optional[typing.Dict[str, typing.Optional[str]]]
            Optional environment variables to override the server ones

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[LangevalsOffTopicEvaluateLangevalsOffTopicEvaluatePostResponseItem]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "langevals/off_topic/evaluate",
            method="POST",
            json={
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=typing.Sequence[OffTopicEntry], direction="write"
                ),
                "settings": convert_and_respect_annotation_metadata(
                    object_=settings, annotation=typing.Optional[OffTopicSettings], direction="write"
                ),
                "env": env,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[LangevalsOffTopicEvaluateLangevalsOffTopicEvaluatePostResponseItem],
                    parse_obj_as(
                        type_=typing.List[LangevalsOffTopicEvaluateLangevalsOffTopicEvaluatePostResponseItem],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def langevals_product_sentiment_polarity_evaluate_langevals_product_sentiment_polarity_evaluate_post(
        self,
        *,
        data: typing.Sequence[ProductSentimentPolarityEntry],
        settings: typing.Optional[ProductSentimentPolaritySettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[
        typing.List[LangevalsProductSentimentPolarityEvaluateLangevalsProductSentimentPolarityEvaluatePostResponseItem]
    ]:
        """
        For messages about products, this evaluator checks for the nuanced sentiment direction of the LLM output, either very positive, subtly positive, subtly negative, or very negative.


        __Env vars:__ OPENAI_API_KEY, AZURE_API_KEY, AZURE_API_BASE

        Parameters
        ----------
        data : typing.Sequence[ProductSentimentPolarityEntry]
            List of entries to be evaluated, check the field type for the necessary keys

        settings : typing.Optional[ProductSentimentPolaritySettings]
            Evaluator settings, check the field type for what settings this evaluator supports

        env : typing.Optional[typing.Dict[str, typing.Optional[str]]]
            Optional environment variables to override the server ones

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[LangevalsProductSentimentPolarityEvaluateLangevalsProductSentimentPolarityEvaluatePostResponseItem]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "langevals/product_sentiment_polarity/evaluate",
            method="POST",
            json={
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=typing.Sequence[ProductSentimentPolarityEntry], direction="write"
                ),
                "settings": convert_and_respect_annotation_metadata(
                    object_=settings, annotation=typing.Optional[ProductSentimentPolaritySettings], direction="write"
                ),
                "env": env,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[
                        LangevalsProductSentimentPolarityEvaluateLangevalsProductSentimentPolarityEvaluatePostResponseItem
                    ],
                    parse_obj_as(
                        type_=typing.List[
                            LangevalsProductSentimentPolarityEvaluateLangevalsProductSentimentPolarityEvaluatePostResponseItem
                        ],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def langevals_similarity_evaluate_langevals_similarity_evaluate_post(
        self,
        *,
        data: typing.Sequence[CustomSimilarityEntry],
        settings: typing.Optional[CustomSimilaritySettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[LangevalsSimilarityEvaluateLangevalsSimilarityEvaluatePostResponseItem]]:
        """
        Allows you to check for semantic similarity or dissimilarity between input and output and a
        target value, so you can avoid sentences that you don't want to be present without having to
        match on the exact text.


        __Env vars:__ OPENAI_API_KEY, AZURE_API_KEY, AZURE_API_BASE

        Parameters
        ----------
        data : typing.Sequence[CustomSimilarityEntry]
            List of entries to be evaluated, check the field type for the necessary keys

        settings : typing.Optional[CustomSimilaritySettings]
            Evaluator settings, check the field type for what settings this evaluator supports

        env : typing.Optional[typing.Dict[str, typing.Optional[str]]]
            Optional environment variables to override the server ones

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[LangevalsSimilarityEvaluateLangevalsSimilarityEvaluatePostResponseItem]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "langevals/similarity/evaluate",
            method="POST",
            json={
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=typing.Sequence[CustomSimilarityEntry], direction="write"
                ),
                "settings": convert_and_respect_annotation_metadata(
                    object_=settings, annotation=typing.Optional[CustomSimilaritySettings], direction="write"
                ),
                "env": env,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[LangevalsSimilarityEvaluateLangevalsSimilarityEvaluatePostResponseItem],
                    parse_obj_as(
                        type_=typing.List[LangevalsSimilarityEvaluateLangevalsSimilarityEvaluatePostResponseItem],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def openai_moderation_evaluate_openai_moderation_evaluate_post(
        self,
        *,
        data: typing.Sequence[OpenAiModerationEntry],
        settings: typing.Optional[OpenAiModerationSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[OpenaiModerationEvaluateOpenaiModerationEvaluatePostResponseItem]]:
        """
        This evaluator uses OpenAI's moderation API to detect potentially harmful content in text,
        including harassment, hate speech, self-harm, sexual content, and violence.


        __Env vars:__ OPENAI_API_KEY

        __Docs:__ https://platform.openai.com/docs/guides/moderation/overview

        Parameters
        ----------
        data : typing.Sequence[OpenAiModerationEntry]
            List of entries to be evaluated, check the field type for the necessary keys

        settings : typing.Optional[OpenAiModerationSettings]
            Evaluator settings, check the field type for what settings this evaluator supports

        env : typing.Optional[typing.Dict[str, typing.Optional[str]]]
            Optional environment variables to override the server ones

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[OpenaiModerationEvaluateOpenaiModerationEvaluatePostResponseItem]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "openai/moderation/evaluate",
            method="POST",
            json={
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=typing.Sequence[OpenAiModerationEntry], direction="write"
                ),
                "settings": convert_and_respect_annotation_metadata(
                    object_=settings, annotation=typing.Optional[OpenAiModerationSettings], direction="write"
                ),
                "env": env,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[OpenaiModerationEvaluateOpenaiModerationEvaluatePostResponseItem],
                    parse_obj_as(
                        type_=typing.List[OpenaiModerationEvaluateOpenaiModerationEvaluatePostResponseItem],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def haystack_faithfulness_evaluate_haystack_faithfulness_evaluate_post(
        self,
        *,
        data: typing.Sequence[HaystackFaithfulnessEntry],
        settings: typing.Optional[HaystackFaithfulnessSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[HaystackFaithfulnessEvaluateHaystackFaithfulnessEvaluatePostResponseItem]]:
        """
        This evaluator assesses the extent to which the generated answer is consistent with the provided context. Higher scores indicate better faithfulness to the context, useful for detecting hallucinations.


        __Docs:__ https://docs.haystack.deepset.ai/docs/faithfulnessevaluator

        Parameters
        ----------
        data : typing.Sequence[HaystackFaithfulnessEntry]
            List of entries to be evaluated, check the field type for the necessary keys

        settings : typing.Optional[HaystackFaithfulnessSettings]
            Evaluator settings, check the field type for what settings this evaluator supports

        env : typing.Optional[typing.Dict[str, typing.Optional[str]]]
            Optional environment variables to override the server ones

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[HaystackFaithfulnessEvaluateHaystackFaithfulnessEvaluatePostResponseItem]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "haystack/faithfulness/evaluate",
            method="POST",
            json={
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=typing.Sequence[HaystackFaithfulnessEntry], direction="write"
                ),
                "settings": convert_and_respect_annotation_metadata(
                    object_=settings, annotation=typing.Optional[HaystackFaithfulnessSettings], direction="write"
                ),
                "env": env,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[HaystackFaithfulnessEvaluateHaystackFaithfulnessEvaluatePostResponseItem],
                    parse_obj_as(
                        type_=typing.List[HaystackFaithfulnessEvaluateHaystackFaithfulnessEvaluatePostResponseItem],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def google_cloud_dlp_pii_detection_evaluate_google_cloud_dlp_pii_detection_evaluate_post(
        self,
        *,
        data: typing.Sequence[GoogleCloudDlppiiDetectionEntry],
        settings: typing.Optional[GoogleCloudDlppiiDetectionSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[
        typing.List[GoogleCloudDlpPiiDetectionEvaluateGoogleCloudDlpPiiDetectionEvaluatePostResponseItem]
    ]:
        """
        Google DLP PII detects personally identifiable information in text, including phone numbers, email addresses, and
        social security numbers. It allows customization of the detection threshold and the specific types of PII to check.


        __Env vars:__ GOOGLE_APPLICATION_CREDENTIALS

        __Docs:__ https://cloud.google.com/sensitive-data-protection/docs/apis

        Parameters
        ----------
        data : typing.Sequence[GoogleCloudDlppiiDetectionEntry]
            List of entries to be evaluated, check the field type for the necessary keys

        settings : typing.Optional[GoogleCloudDlppiiDetectionSettings]
            Evaluator settings, check the field type for what settings this evaluator supports

        env : typing.Optional[typing.Dict[str, typing.Optional[str]]]
            Optional environment variables to override the server ones

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[GoogleCloudDlpPiiDetectionEvaluateGoogleCloudDlpPiiDetectionEvaluatePostResponseItem]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "google_cloud/dlp_pii_detection/evaluate",
            method="POST",
            json={
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=typing.Sequence[GoogleCloudDlppiiDetectionEntry], direction="write"
                ),
                "settings": convert_and_respect_annotation_metadata(
                    object_=settings, annotation=typing.Optional[GoogleCloudDlppiiDetectionSettings], direction="write"
                ),
                "env": env,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[GoogleCloudDlpPiiDetectionEvaluateGoogleCloudDlpPiiDetectionEvaluatePostResponseItem],
                    parse_obj_as(
                        type_=typing.List[
                            GoogleCloudDlpPiiDetectionEvaluateGoogleCloudDlpPiiDetectionEvaluatePostResponseItem
                        ],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

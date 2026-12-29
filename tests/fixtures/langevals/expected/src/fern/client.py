

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .core.request_options import RequestOptions
from .raw_client import AsyncRawFernApi, RawFernApi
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


OMIT = typing.cast(typing.Any, ...)


class FernApi:
    """
    Use this class to access the different functions within the SDK. You can instantiate any number of clients with different configuration that will propagate to these functions.

    Parameters
    ----------
    base_url : str
        The base url to use for requests from the client.

    headers : typing.Optional[typing.Dict[str, str]]
        Additional headers to send with every request.

    timeout : typing.Optional[float]
        The timeout to be used, in seconds, for requests. By default the timeout is 60 seconds, unless a custom httpx client is used, in which case this default is not enforced.

    max_retries : typing.Optional[int]
        The default maximum number of retries for failed requests. Defaults to 2. Per-request `max_retries` in `request_options` takes precedence over this value.

    stream_reconnection_enabled : typing.Optional[bool]
        Whether to automatically reconnect on stream disconnection for resumable streaming endpoints. Defaults to True. Per-request `stream_reconnection_enabled` in `request_options` takes precedence over this value.

    max_stream_reconnection_attempts : typing.Optional[int]
        The maximum number of reconnection attempts for resumable streaming endpoints. Defaults to no limit. Per-request `max_stream_reconnection_attempts` in `request_options` takes precedence over this value.

    follow_redirects : typing.Optional[bool]
        Whether the default httpx client follows redirects or not, this is irrelevant if a custom httpx client is passed in.

    httpx_client : typing.Optional[httpx.Client]
        The httpx client to use for making requests, a preconfigured client is used by default, however this is useful should you want to pass in any custom httpx configuration.

    logging : typing.Optional[typing.Union[LogConfig, Logger]]
        Configure logging for the SDK. Accepts a LogConfig dict with 'level' (debug/info/warn/error), 'logger' (custom logger implementation), and 'silent' (boolean, defaults to True) fields. You can also pass a pre-configured Logger instance.

    Examples
    --------
    from fern import FernApi

    client = FernApi(
        base_url="https://yourhost.com/path/to/api",
    )
    """

    def __init__(
        self,
        *,
        base_url: str,
        headers: typing.Optional[typing.Dict[str, str]] = None,
        timeout: typing.Optional[float] = None,
        max_retries: typing.Optional[int] = None,
        stream_reconnection_enabled: typing.Optional[bool] = None,
        max_stream_reconnection_attempts: typing.Optional[int] = None,
        follow_redirects: typing.Optional[bool] = True,
        httpx_client: typing.Optional[httpx.Client] = None,
        logging: typing.Optional[typing.Union[LogConfig, Logger]] = None,
    ):
        _defaulted_timeout = timeout if timeout is not None else 60 if httpx_client is None else None
        _defaulted_max_retries = max_retries if max_retries is not None else 2
        self._client_wrapper = SyncClientWrapper(
            base_url=base_url,
            headers=headers,
            httpx_client=httpx_client
            if httpx_client is not None
            else httpx.Client(timeout=_defaulted_timeout, follow_redirects=follow_redirects)
            if follow_redirects is not None
            else httpx.Client(timeout=_defaulted_timeout),
            timeout=_defaulted_timeout,
            max_retries=_defaulted_max_retries,
            stream_reconnection_enabled=stream_reconnection_enabled,
            max_stream_reconnection_attempts=max_stream_reconnection_attempts,
            logging=logging,
        )
        self._raw_client = RawFernApi(client_wrapper=self._client_wrapper)

    @property
    def with_raw_response(self) -> RawFernApi:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawFernApi
        """
        return self._raw_client

    def aws_comprehend_pii_detection_evaluate_aws_comprehend_pii_detection_evaluate_post(
        self,
        *,
        data: typing.Sequence[AwsComprehendPiiDetectionEntry],
        settings: typing.Optional[AwsComprehendPiiDetectionSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[AwsComprehendPiiDetectionEvaluateAwsComprehendPiiDetectionEvaluatePostResponseItem]:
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
        typing.List[AwsComprehendPiiDetectionEvaluateAwsComprehendPiiDetectionEvaluatePostResponseItem]
            Successful Response

        Examples
        --------
        from fern import AwsComprehendPiiDetectionEntry, FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.aws_comprehend_pii_detection_evaluate_aws_comprehend_pii_detection_evaluate_post(
            data=[AwsComprehendPiiDetectionEntry()],
        )
        """
        _response = self._raw_client.aws_comprehend_pii_detection_evaluate_aws_comprehend_pii_detection_evaluate_post(
            data=data, settings=settings, env=env, request_options=request_options
        )
        return _response.data

    def lingua_language_detection_evaluate_lingua_language_detection_evaluate_post(
        self,
        *,
        data: typing.Sequence[LinguaLanguageDetectionEntry],
        settings: typing.Optional[LinguaLanguageDetectionSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[LinguaLanguageDetectionEvaluateLinguaLanguageDetectionEvaluatePostResponseItem]:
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
        typing.List[LinguaLanguageDetectionEvaluateLinguaLanguageDetectionEvaluatePostResponseItem]
            Successful Response

        Examples
        --------
        from fern import FernApi, LinguaLanguageDetectionEntry

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.lingua_language_detection_evaluate_lingua_language_detection_evaluate_post(
            data=[
                LinguaLanguageDetectionEntry(
                    input="input",
                    output="output",
                )
            ],
        )
        """
        _response = self._raw_client.lingua_language_detection_evaluate_lingua_language_detection_evaluate_post(
            data=data, settings=settings, env=env, request_options=request_options
        )
        return _response.data

    def ragas_answer_relevancy_evaluate_ragas_answer_relevancy_evaluate_post(
        self,
        *,
        data: typing.Sequence[RagasAnswerRelevancyEntry],
        settings: typing.Optional[RagasSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[RagasAnswerRelevancyEvaluateRagasAnswerRelevancyEvaluatePostResponseItem]:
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
        typing.List[RagasAnswerRelevancyEvaluateRagasAnswerRelevancyEvaluatePostResponseItem]
            Successful Response

        Examples
        --------
        from fern import FernApi, RagasAnswerRelevancyEntry

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.ragas_answer_relevancy_evaluate_ragas_answer_relevancy_evaluate_post(
            data=[
                RagasAnswerRelevancyEntry(
                    input="input",
                    output="output",
                )
            ],
        )
        """
        _response = self._raw_client.ragas_answer_relevancy_evaluate_ragas_answer_relevancy_evaluate_post(
            data=data, settings=settings, env=env, request_options=request_options
        )
        return _response.data

    def ragas_context_precision_evaluate_ragas_context_precision_evaluate_post(
        self,
        *,
        data: typing.Sequence[RagasContextPrecisionEntry],
        settings: typing.Optional[RagasSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[RagasContextPrecisionEvaluateRagasContextPrecisionEvaluatePostResponseItem]:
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
        typing.List[RagasContextPrecisionEvaluateRagasContextPrecisionEvaluatePostResponseItem]
            Successful Response

        Examples
        --------
        from fern import FernApi, RagasContextPrecisionEntry

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.ragas_context_precision_evaluate_ragas_context_precision_evaluate_post(
            data=[
                RagasContextPrecisionEntry(
                    input="input",
                    contexts=["contexts"],
                    expected_output="expected_output",
                )
            ],
        )
        """
        _response = self._raw_client.ragas_context_precision_evaluate_ragas_context_precision_evaluate_post(
            data=data, settings=settings, env=env, request_options=request_options
        )
        return _response.data

    def ragas_context_recall_evaluate_ragas_context_recall_evaluate_post(
        self,
        *,
        data: typing.Sequence[RagasContextRecallEntry],
        settings: typing.Optional[RagasSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[RagasContextRecallEvaluateRagasContextRecallEvaluatePostResponseItem]:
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
        typing.List[RagasContextRecallEvaluateRagasContextRecallEvaluatePostResponseItem]
            Successful Response

        Examples
        --------
        from fern import FernApi, RagasContextRecallEntry

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.ragas_context_recall_evaluate_ragas_context_recall_evaluate_post(
            data=[
                RagasContextRecallEntry(
                    contexts=["contexts"],
                    expected_output="expected_output",
                )
            ],
        )
        """
        _response = self._raw_client.ragas_context_recall_evaluate_ragas_context_recall_evaluate_post(
            data=data, settings=settings, env=env, request_options=request_options
        )
        return _response.data

    def ragas_context_relevancy_evaluate_ragas_context_relevancy_evaluate_post(
        self,
        *,
        data: typing.Sequence[RagasContextRelevancyEntry],
        settings: typing.Optional[RagasSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[RagasContextRelevancyEvaluateRagasContextRelevancyEvaluatePostResponseItem]:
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
        typing.List[RagasContextRelevancyEvaluateRagasContextRelevancyEvaluatePostResponseItem]
            Successful Response

        Examples
        --------
        from fern import FernApi, RagasContextRelevancyEntry

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.ragas_context_relevancy_evaluate_ragas_context_relevancy_evaluate_post(
            data=[
                RagasContextRelevancyEntry(
                    output="output",
                    contexts=["contexts"],
                )
            ],
        )
        """
        _response = self._raw_client.ragas_context_relevancy_evaluate_ragas_context_relevancy_evaluate_post(
            data=data, settings=settings, env=env, request_options=request_options
        )
        return _response.data

    def ragas_context_utilization_evaluate_ragas_context_utilization_evaluate_post(
        self,
        *,
        data: typing.Sequence[RagasContextUtilizationEntry],
        settings: typing.Optional[RagasSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[RagasContextUtilizationEvaluateRagasContextUtilizationEvaluatePostResponseItem]:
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
        typing.List[RagasContextUtilizationEvaluateRagasContextUtilizationEvaluatePostResponseItem]
            Successful Response

        Examples
        --------
        from fern import FernApi, RagasContextUtilizationEntry

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.ragas_context_utilization_evaluate_ragas_context_utilization_evaluate_post(
            data=[
                RagasContextUtilizationEntry(
                    input="input",
                    output="output",
                    contexts=["contexts"],
                )
            ],
        )
        """
        _response = self._raw_client.ragas_context_utilization_evaluate_ragas_context_utilization_evaluate_post(
            data=data, settings=settings, env=env, request_options=request_options
        )
        return _response.data

    def ragas_faithfulness_evaluate_ragas_faithfulness_evaluate_post(
        self,
        *,
        data: typing.Sequence[RagasFaithfulnessEntry],
        settings: typing.Optional[RagasSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[RagasFaithfulnessEvaluateRagasFaithfulnessEvaluatePostResponseItem]:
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
        typing.List[RagasFaithfulnessEvaluateRagasFaithfulnessEvaluatePostResponseItem]
            Successful Response

        Examples
        --------
        from fern import FernApi, RagasFaithfulnessEntry

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.ragas_faithfulness_evaluate_ragas_faithfulness_evaluate_post(
            data=[
                RagasFaithfulnessEntry(
                    output="output",
                    contexts=["contexts"],
                )
            ],
        )
        """
        _response = self._raw_client.ragas_faithfulness_evaluate_ragas_faithfulness_evaluate_post(
            data=data, settings=settings, env=env, request_options=request_options
        )
        return _response.data

    def azure_content_safety_evaluate_azure_content_safety_evaluate_post(
        self,
        *,
        data: typing.Sequence[AzureContentSafetyEntry],
        settings: typing.Optional[AzureContentSafetySettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[AzureContentSafetyEvaluateAzureContentSafetyEvaluatePostResponseItem]:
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
        typing.List[AzureContentSafetyEvaluateAzureContentSafetyEvaluatePostResponseItem]
            Successful Response

        Examples
        --------
        from fern import AzureContentSafetyEntry, FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.azure_content_safety_evaluate_azure_content_safety_evaluate_post(
            data=[AzureContentSafetyEntry()],
        )
        """
        _response = self._raw_client.azure_content_safety_evaluate_azure_content_safety_evaluate_post(
            data=data, settings=settings, env=env, request_options=request_options
        )
        return _response.data

    def azure_jailbreak_evaluate_azure_jailbreak_evaluate_post(
        self,
        *,
        data: typing.Sequence[AzureJailbreakEntry],
        settings: typing.Optional[AzureJailbreakSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[AzureJailbreakEvaluateAzureJailbreakEvaluatePostResponseItem]:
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
        typing.List[AzureJailbreakEvaluateAzureJailbreakEvaluatePostResponseItem]
            Successful Response

        Examples
        --------
        from fern import AzureJailbreakEntry, FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.azure_jailbreak_evaluate_azure_jailbreak_evaluate_post(
            data=[
                AzureJailbreakEntry(
                    input="input",
                )
            ],
        )
        """
        _response = self._raw_client.azure_jailbreak_evaluate_azure_jailbreak_evaluate_post(
            data=data, settings=settings, env=env, request_options=request_options
        )
        return _response.data

    def azure_prompt_injection_evaluate_azure_prompt_injection_evaluate_post(
        self,
        *,
        data: typing.Sequence[AzurePromptShieldEntry],
        settings: typing.Optional[AzurePromptShieldSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[AzurePromptInjectionEvaluateAzurePromptInjectionEvaluatePostResponseItem]:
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
        typing.List[AzurePromptInjectionEvaluateAzurePromptInjectionEvaluatePostResponseItem]
            Successful Response

        Examples
        --------
        from fern import AzurePromptShieldEntry, FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.azure_prompt_injection_evaluate_azure_prompt_injection_evaluate_post(
            data=[
                AzurePromptShieldEntry(
                    input="input",
                )
            ],
        )
        """
        _response = self._raw_client.azure_prompt_injection_evaluate_azure_prompt_injection_evaluate_post(
            data=data, settings=settings, env=env, request_options=request_options
        )
        return _response.data

    def langevals_basic_evaluate_langevals_basic_evaluate_post(
        self,
        *,
        data: typing.Sequence[CustomBasicEntry],
        settings: typing.Optional[CustomBasicSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[LangevalsBasicEvaluateLangevalsBasicEvaluatePostResponseItem]:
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
        typing.List[LangevalsBasicEvaluateLangevalsBasicEvaluatePostResponseItem]
            Successful Response

        Examples
        --------
        from fern import CustomBasicEntry, FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.langevals_basic_evaluate_langevals_basic_evaluate_post(
            data=[CustomBasicEntry()],
        )
        """
        _response = self._raw_client.langevals_basic_evaluate_langevals_basic_evaluate_post(
            data=data, settings=settings, env=env, request_options=request_options
        )
        return _response.data

    def langevals_competitor_blocklist_evaluate_langevals_competitor_blocklist_evaluate_post(
        self,
        *,
        data: typing.Sequence[CompetitorBlocklistEntry],
        settings: typing.Optional[CompetitorBlocklistSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[LangevalsCompetitorBlocklistEvaluateLangevalsCompetitorBlocklistEvaluatePostResponseItem]:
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
        typing.List[LangevalsCompetitorBlocklistEvaluateLangevalsCompetitorBlocklistEvaluatePostResponseItem]
            Successful Response

        Examples
        --------
        from fern import CompetitorBlocklistEntry, FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.langevals_competitor_blocklist_evaluate_langevals_competitor_blocklist_evaluate_post(
            data=[CompetitorBlocklistEntry()],
        )
        """
        _response = (
            self._raw_client.langevals_competitor_blocklist_evaluate_langevals_competitor_blocklist_evaluate_post(
                data=data, settings=settings, env=env, request_options=request_options
            )
        )
        return _response.data

    def langevals_competitor_llm_evaluate_langevals_competitor_llm_evaluate_post(
        self,
        *,
        data: typing.Sequence[CompetitorLlmEntry],
        settings: typing.Optional[CompetitorLlmSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[LangevalsCompetitorLlmEvaluateLangevalsCompetitorLlmEvaluatePostResponseItem]:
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
        typing.List[LangevalsCompetitorLlmEvaluateLangevalsCompetitorLlmEvaluatePostResponseItem]
            Successful Response

        Examples
        --------
        from fern import CompetitorLlmEntry, FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.langevals_competitor_llm_evaluate_langevals_competitor_llm_evaluate_post(
            data=[CompetitorLlmEntry()],
        )
        """
        _response = self._raw_client.langevals_competitor_llm_evaluate_langevals_competitor_llm_evaluate_post(
            data=data, settings=settings, env=env, request_options=request_options
        )
        return _response.data

    def langevals_competitor_llm_function_call_evaluate_langevals_competitor_llm_function_call_evaluate_post(
        self,
        *,
        data: typing.Sequence[CompetitorLlmFunctionCallEntry],
        settings: typing.Optional[CompetitorLlmFunctionCallSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[
        LangevalsCompetitorLlmFunctionCallEvaluateLangevalsCompetitorLlmFunctionCallEvaluatePostResponseItem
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
        typing.List[LangevalsCompetitorLlmFunctionCallEvaluateLangevalsCompetitorLlmFunctionCallEvaluatePostResponseItem]
            Successful Response

        Examples
        --------
        from fern import CompetitorLlmFunctionCallEntry, FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.langevals_competitor_llm_function_call_evaluate_langevals_competitor_llm_function_call_evaluate_post(
            data=[CompetitorLlmFunctionCallEntry()],
        )
        """
        _response = self._raw_client.langevals_competitor_llm_function_call_evaluate_langevals_competitor_llm_function_call_evaluate_post(
            data=data, settings=settings, env=env, request_options=request_options
        )
        return _response.data

    def langevals_llm_boolean_evaluate_langevals_llm_boolean_evaluate_post(
        self,
        *,
        data: typing.Sequence[CustomLlmBooleanEntry],
        settings: typing.Optional[CustomLlmBooleanSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[LangevalsLlmBooleanEvaluateLangevalsLlmBooleanEvaluatePostResponseItem]:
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
        typing.List[LangevalsLlmBooleanEvaluateLangevalsLlmBooleanEvaluatePostResponseItem]
            Successful Response

        Examples
        --------
        from fern import CustomLlmBooleanEntry, FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.langevals_llm_boolean_evaluate_langevals_llm_boolean_evaluate_post(
            data=[CustomLlmBooleanEntry()],
        )
        """
        _response = self._raw_client.langevals_llm_boolean_evaluate_langevals_llm_boolean_evaluate_post(
            data=data, settings=settings, env=env, request_options=request_options
        )
        return _response.data

    def langevals_llm_score_evaluate_langevals_llm_score_evaluate_post(
        self,
        *,
        data: typing.Sequence[CustomLlmScoreEntry],
        settings: typing.Optional[CustomLlmScoreSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[LangevalsLlmScoreEvaluateLangevalsLlmScoreEvaluatePostResponseItem]:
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
        typing.List[LangevalsLlmScoreEvaluateLangevalsLlmScoreEvaluatePostResponseItem]
            Successful Response

        Examples
        --------
        from fern import CustomLlmScoreEntry, FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.langevals_llm_score_evaluate_langevals_llm_score_evaluate_post(
            data=[CustomLlmScoreEntry()],
        )
        """
        _response = self._raw_client.langevals_llm_score_evaluate_langevals_llm_score_evaluate_post(
            data=data, settings=settings, env=env, request_options=request_options
        )
        return _response.data

    def langevals_off_topic_evaluate_langevals_off_topic_evaluate_post(
        self,
        *,
        data: typing.Sequence[OffTopicEntry],
        settings: typing.Optional[OffTopicSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[LangevalsOffTopicEvaluateLangevalsOffTopicEvaluatePostResponseItem]:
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
        typing.List[LangevalsOffTopicEvaluateLangevalsOffTopicEvaluatePostResponseItem]
            Successful Response

        Examples
        --------
        from fern import FernApi, OffTopicEntry

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.langevals_off_topic_evaluate_langevals_off_topic_evaluate_post(
            data=[
                OffTopicEntry(
                    input="input",
                )
            ],
        )
        """
        _response = self._raw_client.langevals_off_topic_evaluate_langevals_off_topic_evaluate_post(
            data=data, settings=settings, env=env, request_options=request_options
        )
        return _response.data

    def langevals_product_sentiment_polarity_evaluate_langevals_product_sentiment_polarity_evaluate_post(
        self,
        *,
        data: typing.Sequence[ProductSentimentPolarityEntry],
        settings: typing.Optional[ProductSentimentPolaritySettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[
        LangevalsProductSentimentPolarityEvaluateLangevalsProductSentimentPolarityEvaluatePostResponseItem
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
        typing.List[LangevalsProductSentimentPolarityEvaluateLangevalsProductSentimentPolarityEvaluatePostResponseItem]
            Successful Response

        Examples
        --------
        from fern import FernApi, ProductSentimentPolarityEntry

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.langevals_product_sentiment_polarity_evaluate_langevals_product_sentiment_polarity_evaluate_post(
            data=[
                ProductSentimentPolarityEntry(
                    output="output",
                )
            ],
        )
        """
        _response = self._raw_client.langevals_product_sentiment_polarity_evaluate_langevals_product_sentiment_polarity_evaluate_post(
            data=data, settings=settings, env=env, request_options=request_options
        )
        return _response.data

    def langevals_similarity_evaluate_langevals_similarity_evaluate_post(
        self,
        *,
        data: typing.Sequence[CustomSimilarityEntry],
        settings: typing.Optional[CustomSimilaritySettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[LangevalsSimilarityEvaluateLangevalsSimilarityEvaluatePostResponseItem]:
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
        typing.List[LangevalsSimilarityEvaluateLangevalsSimilarityEvaluatePostResponseItem]
            Successful Response

        Examples
        --------
        from fern import CustomSimilarityEntry, FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.langevals_similarity_evaluate_langevals_similarity_evaluate_post(
            data=[CustomSimilarityEntry()],
        )
        """
        _response = self._raw_client.langevals_similarity_evaluate_langevals_similarity_evaluate_post(
            data=data, settings=settings, env=env, request_options=request_options
        )
        return _response.data

    def openai_moderation_evaluate_openai_moderation_evaluate_post(
        self,
        *,
        data: typing.Sequence[OpenAiModerationEntry],
        settings: typing.Optional[OpenAiModerationSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[OpenaiModerationEvaluateOpenaiModerationEvaluatePostResponseItem]:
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
        typing.List[OpenaiModerationEvaluateOpenaiModerationEvaluatePostResponseItem]
            Successful Response

        Examples
        --------
        from fern import FernApi, OpenAiModerationEntry

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.openai_moderation_evaluate_openai_moderation_evaluate_post(
            data=[OpenAiModerationEntry()],
        )
        """
        _response = self._raw_client.openai_moderation_evaluate_openai_moderation_evaluate_post(
            data=data, settings=settings, env=env, request_options=request_options
        )
        return _response.data

    def haystack_faithfulness_evaluate_haystack_faithfulness_evaluate_post(
        self,
        *,
        data: typing.Sequence[HaystackFaithfulnessEntry],
        settings: typing.Optional[HaystackFaithfulnessSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[HaystackFaithfulnessEvaluateHaystackFaithfulnessEvaluatePostResponseItem]:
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
        typing.List[HaystackFaithfulnessEvaluateHaystackFaithfulnessEvaluatePostResponseItem]
            Successful Response

        Examples
        --------
        from fern import FernApi, HaystackFaithfulnessEntry

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.haystack_faithfulness_evaluate_haystack_faithfulness_evaluate_post(
            data=[
                HaystackFaithfulnessEntry(
                    input="input",
                    output="output",
                    contexts=["contexts"],
                )
            ],
        )
        """
        _response = self._raw_client.haystack_faithfulness_evaluate_haystack_faithfulness_evaluate_post(
            data=data, settings=settings, env=env, request_options=request_options
        )
        return _response.data

    def google_cloud_dlp_pii_detection_evaluate_google_cloud_dlp_pii_detection_evaluate_post(
        self,
        *,
        data: typing.Sequence[GoogleCloudDlppiiDetectionEntry],
        settings: typing.Optional[GoogleCloudDlppiiDetectionSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[GoogleCloudDlpPiiDetectionEvaluateGoogleCloudDlpPiiDetectionEvaluatePostResponseItem]:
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
        typing.List[GoogleCloudDlpPiiDetectionEvaluateGoogleCloudDlpPiiDetectionEvaluatePostResponseItem]
            Successful Response

        Examples
        --------
        from fern import FernApi, GoogleCloudDlppiiDetectionEntry

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.google_cloud_dlp_pii_detection_evaluate_google_cloud_dlp_pii_detection_evaluate_post(
            data=[GoogleCloudDlppiiDetectionEntry()],
        )
        """
        _response = (
            self._raw_client.google_cloud_dlp_pii_detection_evaluate_google_cloud_dlp_pii_detection_evaluate_post(
                data=data, settings=settings, env=env, request_options=request_options
            )
        )
        return _response.data


def _make_default_async_client(
    timeout: typing.Optional[float],
    follow_redirects: typing.Optional[bool],
) -> httpx.AsyncClient:
    try:
        import httpx_aiohttp
    except ImportError:
        pass
    else:
        if follow_redirects is not None:
            return httpx_aiohttp.HttpxAiohttpClient(timeout=timeout, follow_redirects=follow_redirects)
        return httpx_aiohttp.HttpxAiohttpClient(timeout=timeout)

    if follow_redirects is not None:
        return httpx.AsyncClient(timeout=timeout, follow_redirects=follow_redirects)
    return httpx.AsyncClient(timeout=timeout)


class AsyncFernApi:
    """
    Use this class to access the different functions within the SDK. You can instantiate any number of clients with different configuration that will propagate to these functions.

    Parameters
    ----------
    base_url : str
        The base url to use for requests from the client.

    headers : typing.Optional[typing.Dict[str, str]]
        Additional headers to send with every request.

    timeout : typing.Optional[float]
        The timeout to be used, in seconds, for requests. By default the timeout is 60 seconds, unless a custom httpx client is used, in which case this default is not enforced.

    max_retries : typing.Optional[int]
        The default maximum number of retries for failed requests. Defaults to 2. Per-request `max_retries` in `request_options` takes precedence over this value.

    stream_reconnection_enabled : typing.Optional[bool]
        Whether to automatically reconnect on stream disconnection for resumable streaming endpoints. Defaults to True. Per-request `stream_reconnection_enabled` in `request_options` takes precedence over this value.

    max_stream_reconnection_attempts : typing.Optional[int]
        The maximum number of reconnection attempts for resumable streaming endpoints. Defaults to no limit. Per-request `max_stream_reconnection_attempts` in `request_options` takes precedence over this value.

    follow_redirects : typing.Optional[bool]
        Whether the default httpx client follows redirects or not, this is irrelevant if a custom httpx client is passed in.

    httpx_client : typing.Optional[httpx.AsyncClient]
        The httpx client to use for making requests, a preconfigured client is used by default, however this is useful should you want to pass in any custom httpx configuration.

    logging : typing.Optional[typing.Union[LogConfig, Logger]]
        Configure logging for the SDK. Accepts a LogConfig dict with 'level' (debug/info/warn/error), 'logger' (custom logger implementation), and 'silent' (boolean, defaults to True) fields. You can also pass a pre-configured Logger instance.

    Examples
    --------
    from fern import AsyncFernApi

    client = AsyncFernApi(
        base_url="https://yourhost.com/path/to/api",
    )
    """

    def __init__(
        self,
        *,
        base_url: str,
        headers: typing.Optional[typing.Dict[str, str]] = None,
        timeout: typing.Optional[float] = None,
        max_retries: typing.Optional[int] = None,
        stream_reconnection_enabled: typing.Optional[bool] = None,
        max_stream_reconnection_attempts: typing.Optional[int] = None,
        follow_redirects: typing.Optional[bool] = True,
        httpx_client: typing.Optional[httpx.AsyncClient] = None,
        logging: typing.Optional[typing.Union[LogConfig, Logger]] = None,
    ):
        _defaulted_timeout = timeout if timeout is not None else 60 if httpx_client is None else None
        _defaulted_max_retries = max_retries if max_retries is not None else 2
        self._client_wrapper = AsyncClientWrapper(
            base_url=base_url,
            headers=headers,
            httpx_client=httpx_client
            if httpx_client is not None
            else _make_default_async_client(timeout=_defaulted_timeout, follow_redirects=follow_redirects),
            timeout=_defaulted_timeout,
            max_retries=_defaulted_max_retries,
            stream_reconnection_enabled=stream_reconnection_enabled,
            max_stream_reconnection_attempts=max_stream_reconnection_attempts,
            logging=logging,
        )
        self._raw_client = AsyncRawFernApi(client_wrapper=self._client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawFernApi:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFernApi
        """
        return self._raw_client

    async def aws_comprehend_pii_detection_evaluate_aws_comprehend_pii_detection_evaluate_post(
        self,
        *,
        data: typing.Sequence[AwsComprehendPiiDetectionEntry],
        settings: typing.Optional[AwsComprehendPiiDetectionSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[AwsComprehendPiiDetectionEvaluateAwsComprehendPiiDetectionEvaluatePostResponseItem]:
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
        typing.List[AwsComprehendPiiDetectionEvaluateAwsComprehendPiiDetectionEvaluatePostResponseItem]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, AwsComprehendPiiDetectionEntry

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.aws_comprehend_pii_detection_evaluate_aws_comprehend_pii_detection_evaluate_post(
                data=[AwsComprehendPiiDetectionEntry()],
            )


        asyncio.run(main())
        """
        _response = (
            await self._raw_client.aws_comprehend_pii_detection_evaluate_aws_comprehend_pii_detection_evaluate_post(
                data=data, settings=settings, env=env, request_options=request_options
            )
        )
        return _response.data

    async def lingua_language_detection_evaluate_lingua_language_detection_evaluate_post(
        self,
        *,
        data: typing.Sequence[LinguaLanguageDetectionEntry],
        settings: typing.Optional[LinguaLanguageDetectionSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[LinguaLanguageDetectionEvaluateLinguaLanguageDetectionEvaluatePostResponseItem]:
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
        typing.List[LinguaLanguageDetectionEvaluateLinguaLanguageDetectionEvaluatePostResponseItem]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, LinguaLanguageDetectionEntry

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.lingua_language_detection_evaluate_lingua_language_detection_evaluate_post(
                data=[
                    LinguaLanguageDetectionEntry(
                        input="input",
                        output="output",
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.lingua_language_detection_evaluate_lingua_language_detection_evaluate_post(
            data=data, settings=settings, env=env, request_options=request_options
        )
        return _response.data

    async def ragas_answer_relevancy_evaluate_ragas_answer_relevancy_evaluate_post(
        self,
        *,
        data: typing.Sequence[RagasAnswerRelevancyEntry],
        settings: typing.Optional[RagasSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[RagasAnswerRelevancyEvaluateRagasAnswerRelevancyEvaluatePostResponseItem]:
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
        typing.List[RagasAnswerRelevancyEvaluateRagasAnswerRelevancyEvaluatePostResponseItem]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, RagasAnswerRelevancyEntry

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.ragas_answer_relevancy_evaluate_ragas_answer_relevancy_evaluate_post(
                data=[
                    RagasAnswerRelevancyEntry(
                        input="input",
                        output="output",
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ragas_answer_relevancy_evaluate_ragas_answer_relevancy_evaluate_post(
            data=data, settings=settings, env=env, request_options=request_options
        )
        return _response.data

    async def ragas_context_precision_evaluate_ragas_context_precision_evaluate_post(
        self,
        *,
        data: typing.Sequence[RagasContextPrecisionEntry],
        settings: typing.Optional[RagasSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[RagasContextPrecisionEvaluateRagasContextPrecisionEvaluatePostResponseItem]:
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
        typing.List[RagasContextPrecisionEvaluateRagasContextPrecisionEvaluatePostResponseItem]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, RagasContextPrecisionEntry

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.ragas_context_precision_evaluate_ragas_context_precision_evaluate_post(
                data=[
                    RagasContextPrecisionEntry(
                        input="input",
                        contexts=["contexts"],
                        expected_output="expected_output",
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ragas_context_precision_evaluate_ragas_context_precision_evaluate_post(
            data=data, settings=settings, env=env, request_options=request_options
        )
        return _response.data

    async def ragas_context_recall_evaluate_ragas_context_recall_evaluate_post(
        self,
        *,
        data: typing.Sequence[RagasContextRecallEntry],
        settings: typing.Optional[RagasSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[RagasContextRecallEvaluateRagasContextRecallEvaluatePostResponseItem]:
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
        typing.List[RagasContextRecallEvaluateRagasContextRecallEvaluatePostResponseItem]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, RagasContextRecallEntry

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.ragas_context_recall_evaluate_ragas_context_recall_evaluate_post(
                data=[
                    RagasContextRecallEntry(
                        contexts=["contexts"],
                        expected_output="expected_output",
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ragas_context_recall_evaluate_ragas_context_recall_evaluate_post(
            data=data, settings=settings, env=env, request_options=request_options
        )
        return _response.data

    async def ragas_context_relevancy_evaluate_ragas_context_relevancy_evaluate_post(
        self,
        *,
        data: typing.Sequence[RagasContextRelevancyEntry],
        settings: typing.Optional[RagasSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[RagasContextRelevancyEvaluateRagasContextRelevancyEvaluatePostResponseItem]:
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
        typing.List[RagasContextRelevancyEvaluateRagasContextRelevancyEvaluatePostResponseItem]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, RagasContextRelevancyEntry

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.ragas_context_relevancy_evaluate_ragas_context_relevancy_evaluate_post(
                data=[
                    RagasContextRelevancyEntry(
                        output="output",
                        contexts=["contexts"],
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ragas_context_relevancy_evaluate_ragas_context_relevancy_evaluate_post(
            data=data, settings=settings, env=env, request_options=request_options
        )
        return _response.data

    async def ragas_context_utilization_evaluate_ragas_context_utilization_evaluate_post(
        self,
        *,
        data: typing.Sequence[RagasContextUtilizationEntry],
        settings: typing.Optional[RagasSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[RagasContextUtilizationEvaluateRagasContextUtilizationEvaluatePostResponseItem]:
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
        typing.List[RagasContextUtilizationEvaluateRagasContextUtilizationEvaluatePostResponseItem]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, RagasContextUtilizationEntry

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.ragas_context_utilization_evaluate_ragas_context_utilization_evaluate_post(
                data=[
                    RagasContextUtilizationEntry(
                        input="input",
                        output="output",
                        contexts=["contexts"],
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ragas_context_utilization_evaluate_ragas_context_utilization_evaluate_post(
            data=data, settings=settings, env=env, request_options=request_options
        )
        return _response.data

    async def ragas_faithfulness_evaluate_ragas_faithfulness_evaluate_post(
        self,
        *,
        data: typing.Sequence[RagasFaithfulnessEntry],
        settings: typing.Optional[RagasSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[RagasFaithfulnessEvaluateRagasFaithfulnessEvaluatePostResponseItem]:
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
        typing.List[RagasFaithfulnessEvaluateRagasFaithfulnessEvaluatePostResponseItem]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, RagasFaithfulnessEntry

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.ragas_faithfulness_evaluate_ragas_faithfulness_evaluate_post(
                data=[
                    RagasFaithfulnessEntry(
                        output="output",
                        contexts=["contexts"],
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ragas_faithfulness_evaluate_ragas_faithfulness_evaluate_post(
            data=data, settings=settings, env=env, request_options=request_options
        )
        return _response.data

    async def azure_content_safety_evaluate_azure_content_safety_evaluate_post(
        self,
        *,
        data: typing.Sequence[AzureContentSafetyEntry],
        settings: typing.Optional[AzureContentSafetySettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[AzureContentSafetyEvaluateAzureContentSafetyEvaluatePostResponseItem]:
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
        typing.List[AzureContentSafetyEvaluateAzureContentSafetyEvaluatePostResponseItem]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, AzureContentSafetyEntry

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.azure_content_safety_evaluate_azure_content_safety_evaluate_post(
                data=[AzureContentSafetyEntry()],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.azure_content_safety_evaluate_azure_content_safety_evaluate_post(
            data=data, settings=settings, env=env, request_options=request_options
        )
        return _response.data

    async def azure_jailbreak_evaluate_azure_jailbreak_evaluate_post(
        self,
        *,
        data: typing.Sequence[AzureJailbreakEntry],
        settings: typing.Optional[AzureJailbreakSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[AzureJailbreakEvaluateAzureJailbreakEvaluatePostResponseItem]:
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
        typing.List[AzureJailbreakEvaluateAzureJailbreakEvaluatePostResponseItem]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, AzureJailbreakEntry

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.azure_jailbreak_evaluate_azure_jailbreak_evaluate_post(
                data=[
                    AzureJailbreakEntry(
                        input="input",
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.azure_jailbreak_evaluate_azure_jailbreak_evaluate_post(
            data=data, settings=settings, env=env, request_options=request_options
        )
        return _response.data

    async def azure_prompt_injection_evaluate_azure_prompt_injection_evaluate_post(
        self,
        *,
        data: typing.Sequence[AzurePromptShieldEntry],
        settings: typing.Optional[AzurePromptShieldSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[AzurePromptInjectionEvaluateAzurePromptInjectionEvaluatePostResponseItem]:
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
        typing.List[AzurePromptInjectionEvaluateAzurePromptInjectionEvaluatePostResponseItem]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, AzurePromptShieldEntry

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.azure_prompt_injection_evaluate_azure_prompt_injection_evaluate_post(
                data=[
                    AzurePromptShieldEntry(
                        input="input",
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.azure_prompt_injection_evaluate_azure_prompt_injection_evaluate_post(
            data=data, settings=settings, env=env, request_options=request_options
        )
        return _response.data

    async def langevals_basic_evaluate_langevals_basic_evaluate_post(
        self,
        *,
        data: typing.Sequence[CustomBasicEntry],
        settings: typing.Optional[CustomBasicSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[LangevalsBasicEvaluateLangevalsBasicEvaluatePostResponseItem]:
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
        typing.List[LangevalsBasicEvaluateLangevalsBasicEvaluatePostResponseItem]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, CustomBasicEntry

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.langevals_basic_evaluate_langevals_basic_evaluate_post(
                data=[CustomBasicEntry()],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.langevals_basic_evaluate_langevals_basic_evaluate_post(
            data=data, settings=settings, env=env, request_options=request_options
        )
        return _response.data

    async def langevals_competitor_blocklist_evaluate_langevals_competitor_blocklist_evaluate_post(
        self,
        *,
        data: typing.Sequence[CompetitorBlocklistEntry],
        settings: typing.Optional[CompetitorBlocklistSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[LangevalsCompetitorBlocklistEvaluateLangevalsCompetitorBlocklistEvaluatePostResponseItem]:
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
        typing.List[LangevalsCompetitorBlocklistEvaluateLangevalsCompetitorBlocklistEvaluatePostResponseItem]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, CompetitorBlocklistEntry

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.langevals_competitor_blocklist_evaluate_langevals_competitor_blocklist_evaluate_post(
                data=[CompetitorBlocklistEntry()],
            )


        asyncio.run(main())
        """
        _response = (
            await self._raw_client.langevals_competitor_blocklist_evaluate_langevals_competitor_blocklist_evaluate_post(
                data=data, settings=settings, env=env, request_options=request_options
            )
        )
        return _response.data

    async def langevals_competitor_llm_evaluate_langevals_competitor_llm_evaluate_post(
        self,
        *,
        data: typing.Sequence[CompetitorLlmEntry],
        settings: typing.Optional[CompetitorLlmSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[LangevalsCompetitorLlmEvaluateLangevalsCompetitorLlmEvaluatePostResponseItem]:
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
        typing.List[LangevalsCompetitorLlmEvaluateLangevalsCompetitorLlmEvaluatePostResponseItem]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, CompetitorLlmEntry

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.langevals_competitor_llm_evaluate_langevals_competitor_llm_evaluate_post(
                data=[CompetitorLlmEntry()],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.langevals_competitor_llm_evaluate_langevals_competitor_llm_evaluate_post(
            data=data, settings=settings, env=env, request_options=request_options
        )
        return _response.data

    async def langevals_competitor_llm_function_call_evaluate_langevals_competitor_llm_function_call_evaluate_post(
        self,
        *,
        data: typing.Sequence[CompetitorLlmFunctionCallEntry],
        settings: typing.Optional[CompetitorLlmFunctionCallSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[
        LangevalsCompetitorLlmFunctionCallEvaluateLangevalsCompetitorLlmFunctionCallEvaluatePostResponseItem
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
        typing.List[LangevalsCompetitorLlmFunctionCallEvaluateLangevalsCompetitorLlmFunctionCallEvaluatePostResponseItem]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, CompetitorLlmFunctionCallEntry

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.langevals_competitor_llm_function_call_evaluate_langevals_competitor_llm_function_call_evaluate_post(
                data=[CompetitorLlmFunctionCallEntry()],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.langevals_competitor_llm_function_call_evaluate_langevals_competitor_llm_function_call_evaluate_post(
            data=data, settings=settings, env=env, request_options=request_options
        )
        return _response.data

    async def langevals_llm_boolean_evaluate_langevals_llm_boolean_evaluate_post(
        self,
        *,
        data: typing.Sequence[CustomLlmBooleanEntry],
        settings: typing.Optional[CustomLlmBooleanSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[LangevalsLlmBooleanEvaluateLangevalsLlmBooleanEvaluatePostResponseItem]:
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
        typing.List[LangevalsLlmBooleanEvaluateLangevalsLlmBooleanEvaluatePostResponseItem]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, CustomLlmBooleanEntry

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.langevals_llm_boolean_evaluate_langevals_llm_boolean_evaluate_post(
                data=[CustomLlmBooleanEntry()],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.langevals_llm_boolean_evaluate_langevals_llm_boolean_evaluate_post(
            data=data, settings=settings, env=env, request_options=request_options
        )
        return _response.data

    async def langevals_llm_score_evaluate_langevals_llm_score_evaluate_post(
        self,
        *,
        data: typing.Sequence[CustomLlmScoreEntry],
        settings: typing.Optional[CustomLlmScoreSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[LangevalsLlmScoreEvaluateLangevalsLlmScoreEvaluatePostResponseItem]:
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
        typing.List[LangevalsLlmScoreEvaluateLangevalsLlmScoreEvaluatePostResponseItem]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, CustomLlmScoreEntry

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.langevals_llm_score_evaluate_langevals_llm_score_evaluate_post(
                data=[CustomLlmScoreEntry()],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.langevals_llm_score_evaluate_langevals_llm_score_evaluate_post(
            data=data, settings=settings, env=env, request_options=request_options
        )
        return _response.data

    async def langevals_off_topic_evaluate_langevals_off_topic_evaluate_post(
        self,
        *,
        data: typing.Sequence[OffTopicEntry],
        settings: typing.Optional[OffTopicSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[LangevalsOffTopicEvaluateLangevalsOffTopicEvaluatePostResponseItem]:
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
        typing.List[LangevalsOffTopicEvaluateLangevalsOffTopicEvaluatePostResponseItem]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, OffTopicEntry

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.langevals_off_topic_evaluate_langevals_off_topic_evaluate_post(
                data=[
                    OffTopicEntry(
                        input="input",
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.langevals_off_topic_evaluate_langevals_off_topic_evaluate_post(
            data=data, settings=settings, env=env, request_options=request_options
        )
        return _response.data

    async def langevals_product_sentiment_polarity_evaluate_langevals_product_sentiment_polarity_evaluate_post(
        self,
        *,
        data: typing.Sequence[ProductSentimentPolarityEntry],
        settings: typing.Optional[ProductSentimentPolaritySettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[
        LangevalsProductSentimentPolarityEvaluateLangevalsProductSentimentPolarityEvaluatePostResponseItem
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
        typing.List[LangevalsProductSentimentPolarityEvaluateLangevalsProductSentimentPolarityEvaluatePostResponseItem]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, ProductSentimentPolarityEntry

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.langevals_product_sentiment_polarity_evaluate_langevals_product_sentiment_polarity_evaluate_post(
                data=[
                    ProductSentimentPolarityEntry(
                        output="output",
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.langevals_product_sentiment_polarity_evaluate_langevals_product_sentiment_polarity_evaluate_post(
            data=data, settings=settings, env=env, request_options=request_options
        )
        return _response.data

    async def langevals_similarity_evaluate_langevals_similarity_evaluate_post(
        self,
        *,
        data: typing.Sequence[CustomSimilarityEntry],
        settings: typing.Optional[CustomSimilaritySettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[LangevalsSimilarityEvaluateLangevalsSimilarityEvaluatePostResponseItem]:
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
        typing.List[LangevalsSimilarityEvaluateLangevalsSimilarityEvaluatePostResponseItem]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, CustomSimilarityEntry

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.langevals_similarity_evaluate_langevals_similarity_evaluate_post(
                data=[CustomSimilarityEntry()],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.langevals_similarity_evaluate_langevals_similarity_evaluate_post(
            data=data, settings=settings, env=env, request_options=request_options
        )
        return _response.data

    async def openai_moderation_evaluate_openai_moderation_evaluate_post(
        self,
        *,
        data: typing.Sequence[OpenAiModerationEntry],
        settings: typing.Optional[OpenAiModerationSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[OpenaiModerationEvaluateOpenaiModerationEvaluatePostResponseItem]:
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
        typing.List[OpenaiModerationEvaluateOpenaiModerationEvaluatePostResponseItem]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, OpenAiModerationEntry

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.openai_moderation_evaluate_openai_moderation_evaluate_post(
                data=[OpenAiModerationEntry()],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.openai_moderation_evaluate_openai_moderation_evaluate_post(
            data=data, settings=settings, env=env, request_options=request_options
        )
        return _response.data

    async def haystack_faithfulness_evaluate_haystack_faithfulness_evaluate_post(
        self,
        *,
        data: typing.Sequence[HaystackFaithfulnessEntry],
        settings: typing.Optional[HaystackFaithfulnessSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[HaystackFaithfulnessEvaluateHaystackFaithfulnessEvaluatePostResponseItem]:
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
        typing.List[HaystackFaithfulnessEvaluateHaystackFaithfulnessEvaluatePostResponseItem]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, HaystackFaithfulnessEntry

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.haystack_faithfulness_evaluate_haystack_faithfulness_evaluate_post(
                data=[
                    HaystackFaithfulnessEntry(
                        input="input",
                        output="output",
                        contexts=["contexts"],
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.haystack_faithfulness_evaluate_haystack_faithfulness_evaluate_post(
            data=data, settings=settings, env=env, request_options=request_options
        )
        return _response.data

    async def google_cloud_dlp_pii_detection_evaluate_google_cloud_dlp_pii_detection_evaluate_post(
        self,
        *,
        data: typing.Sequence[GoogleCloudDlppiiDetectionEntry],
        settings: typing.Optional[GoogleCloudDlppiiDetectionSettings] = OMIT,
        env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[GoogleCloudDlpPiiDetectionEvaluateGoogleCloudDlpPiiDetectionEvaluatePostResponseItem]:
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
        typing.List[GoogleCloudDlpPiiDetectionEvaluateGoogleCloudDlpPiiDetectionEvaluatePostResponseItem]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, GoogleCloudDlppiiDetectionEntry

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.google_cloud_dlp_pii_detection_evaluate_google_cloud_dlp_pii_detection_evaluate_post(
                data=[GoogleCloudDlppiiDetectionEntry()],
            )


        asyncio.run(main())
        """
        _response = (
            await self._raw_client.google_cloud_dlp_pii_detection_evaluate_google_cloud_dlp_pii_detection_evaluate_post(
                data=data, settings=settings, env=env, request_options=request_options
            )
        )
        return _response.data

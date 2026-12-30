# Reference
<details><summary><code>client.<a href="src/fern/client.py#L209-L259">aws_comprehend_pii_detection_evaluate_aws_comprehend_pii_detection_evaluate_post</a>(...) -> typing.List[AwsComprehendPiiDetectionEvaluateAwsComprehendPiiDetectionEvaluatePostResponseItem]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Amazon Comprehend PII detects personally identifiable information in text, including phone numbers, email addresses, and
social security numbers. It allows customization of the detection threshold and the specific types of PII to check.


__Env vars:__ AWS_COMPREHEND_ACCESS_KEY_ID, AWS_COMPREHEND_SECRET_ACCESS_KEY

__Docs:__ https://docs.aws.amazon.com/comprehend/latest/dg/how-pii.html
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, AwsComprehendPiiDetectionEntry

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.aws_comprehend_pii_detection_evaluate_aws_comprehend_pii_detection_evaluate_post(
    data=[
        AwsComprehendPiiDetectionEntry()
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**data:** `typing.List[AwsComprehendPiiDetectionEntry]` — List of entries to be evaluated, check the field type for the necessary keys
    
</dd>
</dl>

<dl>
<dd>

**settings:** `typing.Optional[AwsComprehendPiiDetectionSettings]` — Evaluator settings, check the field type for what settings this evaluator supports
    
</dd>
</dl>

<dl>
<dd>

**env:** `typing.Optional[typing.Dict[str, typing.Optional[str]]]` — Optional environment variables to override the server ones
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L261-L314">lingua_language_detection_evaluate_lingua_language_detection_evaluate_post</a>(...) -> typing.List[LinguaLanguageDetectionEvaluateLinguaLanguageDetectionEvaluatePostResponseItem]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This evaluator detects the language of the input and output text to check for example if the generated answer is in the same language as the prompt,
or if it's in a specific expected language.


__Docs:__ https://github.com/pemistahl/lingua-py
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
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

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**data:** `typing.List[LinguaLanguageDetectionEntry]` — List of entries to be evaluated, check the field type for the necessary keys
    
</dd>
</dl>

<dl>
<dd>

**settings:** `typing.Optional[LinguaLanguageDetectionSettings]` — Evaluator settings, check the field type for what settings this evaluator supports
    
</dd>
</dl>

<dl>
<dd>

**env:** `typing.Optional[typing.Dict[str, typing.Optional[str]]]` — Optional environment variables to override the server ones
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L316-L368">ragas_answer_relevancy_evaluate_ragas_answer_relevancy_evaluate_post</a>(...) -> typing.List[RagasAnswerRelevancyEvaluateRagasAnswerRelevancyEvaluatePostResponseItem]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This evaluator focuses on assessing how pertinent the generated answer is to the given prompt. Higher scores indicate better relevancy.


__Docs:__ https://docs.ragas.io/en/latest/concepts/metrics/answer_relevance.html
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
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

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**data:** `typing.List[RagasAnswerRelevancyEntry]` — List of entries to be evaluated, check the field type for the necessary keys
    
</dd>
</dl>

<dl>
<dd>

**settings:** `typing.Optional[RagasSettings]` — Evaluator settings, check the field type for what settings this evaluator supports
    
</dd>
</dl>

<dl>
<dd>

**env:** `typing.Optional[typing.Dict[str, typing.Optional[str]]]` — Optional environment variables to override the server ones
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L370-L423">ragas_context_precision_evaluate_ragas_context_precision_evaluate_post</a>(...) -> typing.List[RagasContextPrecisionEvaluateRagasContextPrecisionEvaluatePostResponseItem]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This metric evaluates whether all of the ground-truth relevant items present in the contexts are ranked higher or not. Higher scores indicate better precision.


__Docs:__ https://docs.ragas.io/en/latest/concepts/metrics/context_precision.html
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, RagasContextPrecisionEntry

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.ragas_context_precision_evaluate_ragas_context_precision_evaluate_post(
    data=[
        RagasContextPrecisionEntry(
            input="input",
            contexts=[
                "contexts"
            ],
            expected_output="expected_output",
        )
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**data:** `typing.List[RagasContextPrecisionEntry]` — List of entries to be evaluated, check the field type for the necessary keys
    
</dd>
</dl>

<dl>
<dd>

**settings:** `typing.Optional[RagasSettings]` — Evaluator settings, check the field type for what settings this evaluator supports
    
</dd>
</dl>

<dl>
<dd>

**env:** `typing.Optional[typing.Dict[str, typing.Optional[str]]]` — Optional environment variables to override the server ones
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L425-L477">ragas_context_recall_evaluate_ragas_context_recall_evaluate_post</a>(...) -> typing.List[RagasContextRecallEvaluateRagasContextRecallEvaluatePostResponseItem]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This evaluator measures the extent to which the retrieved context aligns with the annotated answer, treated as the ground truth. Higher values indicate better performance.


__Docs:__ https://docs.ragas.io/en/latest/concepts/metrics/context_recall.html
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, RagasContextRecallEntry

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.ragas_context_recall_evaluate_ragas_context_recall_evaluate_post(
    data=[
        RagasContextRecallEntry(
            contexts=[
                "contexts"
            ],
            expected_output="expected_output",
        )
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**data:** `typing.List[RagasContextRecallEntry]` — List of entries to be evaluated, check the field type for the necessary keys
    
</dd>
</dl>

<dl>
<dd>

**settings:** `typing.Optional[RagasSettings]` — Evaluator settings, check the field type for what settings this evaluator supports
    
</dd>
</dl>

<dl>
<dd>

**env:** `typing.Optional[typing.Dict[str, typing.Optional[str]]]` — Optional environment variables to override the server ones
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L479-L531">ragas_context_relevancy_evaluate_ragas_context_relevancy_evaluate_post</a>(...) -> typing.List[RagasContextRelevancyEvaluateRagasContextRelevancyEvaluatePostResponseItem]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This metric gauges the relevancy of the retrieved context, calculated based on both the question and contexts. The values fall within the range of (0, 1), with higher values indicating better relevancy.


__Docs:__ https://docs.ragas.io/en/latest/concepts/metrics/context_relevancy.html
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, RagasContextRelevancyEntry

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.ragas_context_relevancy_evaluate_ragas_context_relevancy_evaluate_post(
    data=[
        RagasContextRelevancyEntry(
            output="output",
            contexts=[
                "contexts"
            ],
        )
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**data:** `typing.List[RagasContextRelevancyEntry]` — List of entries to be evaluated, check the field type for the necessary keys
    
</dd>
</dl>

<dl>
<dd>

**settings:** `typing.Optional[RagasSettings]` — Evaluator settings, check the field type for what settings this evaluator supports
    
</dd>
</dl>

<dl>
<dd>

**env:** `typing.Optional[typing.Dict[str, typing.Optional[str]]]` — Optional environment variables to override the server ones
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L533-L586">ragas_context_utilization_evaluate_ragas_context_utilization_evaluate_post</a>(...) -> typing.List[RagasContextUtilizationEvaluateRagasContextUtilizationEvaluatePostResponseItem]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This metric evaluates whether all of the output relevant items present in the contexts are ranked higher or not. Higher scores indicate better utilization.


__Docs:__ https://docs.ragas.io/en/latest/concepts/metrics/context_precision.html
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, RagasContextUtilizationEntry

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.ragas_context_utilization_evaluate_ragas_context_utilization_evaluate_post(
    data=[
        RagasContextUtilizationEntry(
            input="input",
            output="output",
            contexts=[
                "contexts"
            ],
        )
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**data:** `typing.List[RagasContextUtilizationEntry]` — List of entries to be evaluated, check the field type for the necessary keys
    
</dd>
</dl>

<dl>
<dd>

**settings:** `typing.Optional[RagasSettings]` — Evaluator settings, check the field type for what settings this evaluator supports
    
</dd>
</dl>

<dl>
<dd>

**env:** `typing.Optional[typing.Dict[str, typing.Optional[str]]]` — Optional environment variables to override the server ones
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L588-L640">ragas_faithfulness_evaluate_ragas_faithfulness_evaluate_post</a>(...) -> typing.List[RagasFaithfulnessEvaluateRagasFaithfulnessEvaluatePostResponseItem]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This evaluator assesses the extent to which the generated answer is consistent with the provided context. Higher scores indicate better faithfulness to the context, useful for detecting hallucinations.


__Docs:__ https://docs.ragas.io/en/latest/concepts/metrics/faithfulness.html
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, RagasFaithfulnessEntry

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.ragas_faithfulness_evaluate_ragas_faithfulness_evaluate_post(
    data=[
        RagasFaithfulnessEntry(
            output="output",
            contexts=[
                "contexts"
            ],
        )
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**data:** `typing.List[RagasFaithfulnessEntry]` — List of entries to be evaluated, check the field type for the necessary keys
    
</dd>
</dl>

<dl>
<dd>

**settings:** `typing.Optional[RagasSettings]` — Evaluator settings, check the field type for what settings this evaluator supports
    
</dd>
</dl>

<dl>
<dd>

**env:** `typing.Optional[typing.Dict[str, typing.Optional[str]]]` — Optional environment variables to override the server ones
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L642-L693">azure_content_safety_evaluate_azure_content_safety_evaluate_post</a>(...) -> typing.List[AzureContentSafetyEvaluateAzureContentSafetyEvaluatePostResponseItem]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This evaluator detects potentially unsafe content in text, including hate speech,
self-harm, sexual content, and violence. It allows customization of the severity
threshold and the specific categories to check.


__Env vars:__ AZURE_CONTENT_SAFETY_ENDPOINT, AZURE_CONTENT_SAFETY_KEY

__Docs:__ https://learn.microsoft.com/en-us/azure/ai-services/content-safety/quickstart-text
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, AzureContentSafetyEntry

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.azure_content_safety_evaluate_azure_content_safety_evaluate_post(
    data=[
        AzureContentSafetyEntry()
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**data:** `typing.List[AzureContentSafetyEntry]` — List of entries to be evaluated, check the field type for the necessary keys
    
</dd>
</dl>

<dl>
<dd>

**settings:** `typing.Optional[AzureContentSafetySettings]` — Evaluator settings, check the field type for what settings this evaluator supports
    
</dd>
</dl>

<dl>
<dd>

**env:** `typing.Optional[typing.Dict[str, typing.Optional[str]]]` — Optional environment variables to override the server ones
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L695-L746">azure_jailbreak_evaluate_azure_jailbreak_evaluate_post</a>(...) -> typing.List[AzureJailbreakEvaluateAzureJailbreakEvaluatePostResponseItem]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This evaluator checks for jailbreak-attempt in the input using Azure's Content Safety API.


__Env vars:__ AZURE_CONTENT_SAFETY_ENDPOINT, AZURE_CONTENT_SAFETY_KEY
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, AzureJailbreakEntry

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

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**data:** `typing.List[AzureJailbreakEntry]` — List of entries to be evaluated, check the field type for the necessary keys
    
</dd>
</dl>

<dl>
<dd>

**settings:** `typing.Optional[AzureJailbreakSettings]` — Evaluator settings, check the field type for what settings this evaluator supports
    
</dd>
</dl>

<dl>
<dd>

**env:** `typing.Optional[typing.Dict[str, typing.Optional[str]]]` — Optional environment variables to override the server ones
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L748-L801">azure_prompt_injection_evaluate_azure_prompt_injection_evaluate_post</a>(...) -> typing.List[AzurePromptInjectionEvaluateAzurePromptInjectionEvaluatePostResponseItem]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This evaluator checks for prompt injection attempt in the input and the contexts using Azure's Content Safety API.


__Env vars:__ AZURE_CONTENT_SAFETY_ENDPOINT, AZURE_CONTENT_SAFETY_KEY

__Docs:__ https://learn.microsoft.com/en-us/azure/ai-services/content-safety/concepts/jailbreak-detection
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, AzurePromptShieldEntry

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

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**data:** `typing.List[AzurePromptShieldEntry]` — List of entries to be evaluated, check the field type for the necessary keys
    
</dd>
</dl>

<dl>
<dd>

**settings:** `typing.Optional[AzurePromptShieldSettings]` — Evaluator settings, check the field type for what settings this evaluator supports
    
</dd>
</dl>

<dl>
<dd>

**env:** `typing.Optional[typing.Dict[str, typing.Optional[str]]]` — Optional environment variables to override the server ones
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L803-L847">langevals_basic_evaluate_langevals_basic_evaluate_post</a>(...) -> typing.List[LangevalsBasicEvaluateLangevalsBasicEvaluatePostResponseItem]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Allows you to check for simple text matches or regex evaluation.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, CustomBasicEntry

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.langevals_basic_evaluate_langevals_basic_evaluate_post(
    data=[
        CustomBasicEntry()
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**data:** `typing.List[CustomBasicEntry]` — List of entries to be evaluated, check the field type for the necessary keys
    
</dd>
</dl>

<dl>
<dd>

**settings:** `typing.Optional[CustomBasicSettings]` — Evaluator settings, check the field type for what settings this evaluator supports
    
</dd>
</dl>

<dl>
<dd>

**env:** `typing.Optional[typing.Dict[str, typing.Optional[str]]]` — Optional environment variables to override the server ones
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L849-L898">langevals_competitor_blocklist_evaluate_langevals_competitor_blocklist_evaluate_post</a>(...) -> typing.List[LangevalsCompetitorBlocklistEvaluateLangevalsCompetitorBlocklistEvaluatePostResponseItem]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This evaluator checks if any of the specified competitors was mentioned


__Docs:__ https://path/to/official/docs
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, CompetitorBlocklistEntry

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.langevals_competitor_blocklist_evaluate_langevals_competitor_blocklist_evaluate_post(
    data=[
        CompetitorBlocklistEntry()
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**data:** `typing.List[CompetitorBlocklistEntry]` — List of entries to be evaluated, check the field type for the necessary keys
    
</dd>
</dl>

<dl>
<dd>

**settings:** `typing.Optional[CompetitorBlocklistSettings]` — Evaluator settings, check the field type for what settings this evaluator supports
    
</dd>
</dl>

<dl>
<dd>

**env:** `typing.Optional[typing.Dict[str, typing.Optional[str]]]` — Optional environment variables to override the server ones
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L900-L947">langevals_competitor_llm_evaluate_langevals_competitor_llm_evaluate_post</a>(...) -> typing.List[LangevalsCompetitorLlmEvaluateLangevalsCompetitorLlmEvaluatePostResponseItem]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This evaluator use an LLM-as-judge to check if the conversation is related to competitors, without having to name them explicitly


__Env vars:__ OPENAI_API_KEY, AZURE_API_KEY, AZURE_API_BASE
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, CompetitorLlmEntry

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.langevals_competitor_llm_evaluate_langevals_competitor_llm_evaluate_post(
    data=[
        CompetitorLlmEntry()
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**data:** `typing.List[CompetitorLlmEntry]` — List of entries to be evaluated, check the field type for the necessary keys
    
</dd>
</dl>

<dl>
<dd>

**settings:** `typing.Optional[CompetitorLlmSettings]` — Evaluator settings, check the field type for what settings this evaluator supports
    
</dd>
</dl>

<dl>
<dd>

**env:** `typing.Optional[typing.Dict[str, typing.Optional[str]]]` — Optional environment variables to override the server ones
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L949-L998">langevals_competitor_llm_function_call_evaluate_langevals_competitor_llm_function_call_evaluate_post</a>(...) -> typing.List[LangevalsCompetitorLlmFunctionCallEvaluateLangevalsCompetitorLlmFunctionCallEvaluatePostResponseItem]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This evaluator implements LLM-as-a-judge with a function call approach to check if the message contains a mention of a competitor.


__Env vars:__ OPENAI_API_KEY, AZURE_API_KEY, AZURE_API_BASE
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, CompetitorLlmFunctionCallEntry

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.langevals_competitor_llm_function_call_evaluate_langevals_competitor_llm_function_call_evaluate_post(
    data=[
        CompetitorLlmFunctionCallEntry()
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**data:** `typing.List[CompetitorLlmFunctionCallEntry]` — List of entries to be evaluated, check the field type for the necessary keys
    
</dd>
</dl>

<dl>
<dd>

**settings:** `typing.Optional[CompetitorLlmFunctionCallSettings]` — Evaluator settings, check the field type for what settings this evaluator supports
    
</dd>
</dl>

<dl>
<dd>

**env:** `typing.Optional[typing.Dict[str, typing.Optional[str]]]` — Optional environment variables to override the server ones
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L1000-L1044">langevals_llm_boolean_evaluate_langevals_llm_boolean_evaluate_post</a>(...) -> typing.List[LangevalsLlmBooleanEvaluateLangevalsLlmBooleanEvaluatePostResponseItem]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Use an LLM as a judge with a custom prompt to do a true/false boolean evaluation of the message.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, CustomLlmBooleanEntry

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.langevals_llm_boolean_evaluate_langevals_llm_boolean_evaluate_post(
    data=[
        CustomLlmBooleanEntry()
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**data:** `typing.List[CustomLlmBooleanEntry]` — List of entries to be evaluated, check the field type for the necessary keys
    
</dd>
</dl>

<dl>
<dd>

**settings:** `typing.Optional[CustomLlmBooleanSettings]` — Evaluator settings, check the field type for what settings this evaluator supports
    
</dd>
</dl>

<dl>
<dd>

**env:** `typing.Optional[typing.Dict[str, typing.Optional[str]]]` — Optional environment variables to override the server ones
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L1046-L1090">langevals_llm_score_evaluate_langevals_llm_score_evaluate_post</a>(...) -> typing.List[LangevalsLlmScoreEvaluateLangevalsLlmScoreEvaluatePostResponseItem]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Use an LLM as a judge with custom prompt to do a numeric score evaluation of the message.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, CustomLlmScoreEntry

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.langevals_llm_score_evaluate_langevals_llm_score_evaluate_post(
    data=[
        CustomLlmScoreEntry()
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**data:** `typing.List[CustomLlmScoreEntry]` — List of entries to be evaluated, check the field type for the necessary keys
    
</dd>
</dl>

<dl>
<dd>

**settings:** `typing.Optional[CustomLlmScoreSettings]` — Evaluator settings, check the field type for what settings this evaluator supports
    
</dd>
</dl>

<dl>
<dd>

**env:** `typing.Optional[typing.Dict[str, typing.Optional[str]]]` — Optional environment variables to override the server ones
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L1092-L1143">langevals_off_topic_evaluate_langevals_off_topic_evaluate_post</a>(...) -> typing.List[LangevalsOffTopicEvaluateLangevalsOffTopicEvaluatePostResponseItem]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This evaluator checks if the user message is concerning one of the allowed topics of the chatbot


__Env vars:__ OPENAI_API_KEY, AZURE_API_KEY, AZURE_API_BASE
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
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

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**data:** `typing.List[OffTopicEntry]` — List of entries to be evaluated, check the field type for the necessary keys
    
</dd>
</dl>

<dl>
<dd>

**settings:** `typing.Optional[OffTopicSettings]` — Evaluator settings, check the field type for what settings this evaluator supports
    
</dd>
</dl>

<dl>
<dd>

**env:** `typing.Optional[typing.Dict[str, typing.Optional[str]]]` — Optional environment variables to override the server ones
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L1145-L1198">langevals_product_sentiment_polarity_evaluate_langevals_product_sentiment_polarity_evaluate_post</a>(...) -> typing.List[LangevalsProductSentimentPolarityEvaluateLangevalsProductSentimentPolarityEvaluatePostResponseItem]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

For messages about products, this evaluator checks for the nuanced sentiment direction of the LLM output, either very positive, subtly positive, subtly negative, or very negative.


__Env vars:__ OPENAI_API_KEY, AZURE_API_KEY, AZURE_API_BASE
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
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

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**data:** `typing.List[ProductSentimentPolarityEntry]` — List of entries to be evaluated, check the field type for the necessary keys
    
</dd>
</dl>

<dl>
<dd>

**settings:** `typing.Optional[ProductSentimentPolaritySettings]` — Evaluator settings, check the field type for what settings this evaluator supports
    
</dd>
</dl>

<dl>
<dd>

**env:** `typing.Optional[typing.Dict[str, typing.Optional[str]]]` — Optional environment variables to override the server ones
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L1200-L1249">langevals_similarity_evaluate_langevals_similarity_evaluate_post</a>(...) -> typing.List[LangevalsSimilarityEvaluateLangevalsSimilarityEvaluatePostResponseItem]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Allows you to check for semantic similarity or dissimilarity between input and output and a
target value, so you can avoid sentences that you don't want to be present without having to
match on the exact text.


__Env vars:__ OPENAI_API_KEY, AZURE_API_KEY, AZURE_API_BASE
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, CustomSimilarityEntry

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.langevals_similarity_evaluate_langevals_similarity_evaluate_post(
    data=[
        CustomSimilarityEntry()
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**data:** `typing.List[CustomSimilarityEntry]` — List of entries to be evaluated, check the field type for the necessary keys
    
</dd>
</dl>

<dl>
<dd>

**settings:** `typing.Optional[CustomSimilaritySettings]` — Evaluator settings, check the field type for what settings this evaluator supports
    
</dd>
</dl>

<dl>
<dd>

**env:** `typing.Optional[typing.Dict[str, typing.Optional[str]]]` — Optional environment variables to override the server ones
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L1251-L1301">openai_moderation_evaluate_openai_moderation_evaluate_post</a>(...) -> typing.List[OpenaiModerationEvaluateOpenaiModerationEvaluatePostResponseItem]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This evaluator uses OpenAI's moderation API to detect potentially harmful content in text,
including harassment, hate speech, self-harm, sexual content, and violence.


__Env vars:__ OPENAI_API_KEY

__Docs:__ https://platform.openai.com/docs/guides/moderation/overview
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, OpenAiModerationEntry

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.openai_moderation_evaluate_openai_moderation_evaluate_post(
    data=[
        OpenAiModerationEntry()
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**data:** `typing.List[OpenAiModerationEntry]` — List of entries to be evaluated, check the field type for the necessary keys
    
</dd>
</dl>

<dl>
<dd>

**settings:** `typing.Optional[OpenAiModerationSettings]` — Evaluator settings, check the field type for what settings this evaluator supports
    
</dd>
</dl>

<dl>
<dd>

**env:** `typing.Optional[typing.Dict[str, typing.Optional[str]]]` — Optional environment variables to override the server ones
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L1303-L1356">haystack_faithfulness_evaluate_haystack_faithfulness_evaluate_post</a>(...) -> typing.List[HaystackFaithfulnessEvaluateHaystackFaithfulnessEvaluatePostResponseItem]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This evaluator assesses the extent to which the generated answer is consistent with the provided context. Higher scores indicate better faithfulness to the context, useful for detecting hallucinations.


__Docs:__ https://docs.haystack.deepset.ai/docs/faithfulnessevaluator
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, HaystackFaithfulnessEntry

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.haystack_faithfulness_evaluate_haystack_faithfulness_evaluate_post(
    data=[
        HaystackFaithfulnessEntry(
            input="input",
            output="output",
            contexts=[
                "contexts"
            ],
        )
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**data:** `typing.List[HaystackFaithfulnessEntry]` — List of entries to be evaluated, check the field type for the necessary keys
    
</dd>
</dl>

<dl>
<dd>

**settings:** `typing.Optional[HaystackFaithfulnessSettings]` — Evaluator settings, check the field type for what settings this evaluator supports
    
</dd>
</dl>

<dl>
<dd>

**env:** `typing.Optional[typing.Dict[str, typing.Optional[str]]]` — Optional environment variables to override the server ones
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L1358-L1410">google_cloud_dlp_pii_detection_evaluate_google_cloud_dlp_pii_detection_evaluate_post</a>(...) -> typing.List[GoogleCloudDlpPiiDetectionEvaluateGoogleCloudDlpPiiDetectionEvaluatePostResponseItem]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Google DLP PII detects personally identifiable information in text, including phone numbers, email addresses, and
social security numbers. It allows customization of the detection threshold and the specific types of PII to check.


__Env vars:__ GOOGLE_APPLICATION_CREDENTIALS

__Docs:__ https://cloud.google.com/sensitive-data-protection/docs/apis
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, GoogleCloudDlppiiDetectionEntry

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.google_cloud_dlp_pii_detection_evaluate_google_cloud_dlp_pii_detection_evaluate_post(
    data=[
        GoogleCloudDlppiiDetectionEntry()
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**data:** `typing.List[GoogleCloudDlppiiDetectionEntry]` — List of entries to be evaluated, check the field type for the necessary keys
    
</dd>
</dl>

<dl>
<dd>

**settings:** `typing.Optional[GoogleCloudDlppiiDetectionSettings]` — Evaluator settings, check the field type for what settings this evaluator supports
    
</dd>
</dl>

<dl>
<dd>

**env:** `typing.Optional[typing.Dict[str, typing.Optional[str]]]` — Optional environment variables to override the server ones
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>


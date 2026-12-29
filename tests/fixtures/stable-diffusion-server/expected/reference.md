# Reference
<details><summary><code>client.<a href="src/fern/client.py#L114-L142">post_blob_blob_post</a>(...) -> str</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.post_blob_blob_post(
    blob_data="example_blob_data",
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

**blob_data:** `core.File` 
    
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

<details><summary><code>client.<a href="src/fern/client.py#L144-L230">get_endpoint_img2img_get</a>(...) -> typing.Any</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.get_endpoint_img2img_get(
    prompt="prompt",
    initial_image="initial_image",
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

**prompt:** `str` — The prompt to guide image generation.
    
</dd>
</dl>

<dl>
<dd>

**initial_image:** `str` — The image to use as input for image generation. The image must have a width and height divisible by 8. 
    
</dd>
</dl>

<dl>
<dd>

**params_type:** `typing.Optional[GetEndpointImg2ImgGetRequestParamsType]` 
    
</dd>
</dl>

<dl>
<dd>

**model:** `typing.Optional[str]` — The model to use for image generation. One of: the *repo id* of a pretrained pipeline hosted on huggingface (e.g. 'CompVis/stable-diffusion-v1-4'), *a path* to a *directory* containing pipeline weights, (e.g., './my_model_directory/'). 
    
</dd>
</dl>

<dl>
<dd>

**negative_prompt:** `typing.Optional[str]` — The prompt to dissuade image generation. Ignored when not using guidance (i.e., if `guidance` is `1`).
    
</dd>
</dl>

<dl>
<dd>

**steps:** `typing.Optional[int]` — The number of denoising steps. More denoising steps usually lead to a higher quality image at the expense of slower inference.
    
</dd>
</dl>

<dl>
<dd>

**guidance:** `typing.Optional[float]` — Higher guidance encourages generation closely linked to `prompt`, usually at the expense of lower image quality. Try using more steps to improve image quality when using high guidance. Guidance is disabled by setting `guidance` to `1`. `guidance` is defined as `w` of equation 2. of [ImagenPaper](https://arxiv.org/pdf/2205.11487.pdf). See also: [Classifier-Free Diffusion Guidance](https://arxiv.org/abs/2207.12598).
    
</dd>
</dl>

<dl>
<dd>

**scheduler:** `typing.Optional[GetEndpointImg2ImgGetRequestScheduler]` — The scheduler to use for image generation. Currently only 'plms', 'ddim', and 'k-lms', are supported.
    
</dd>
</dl>

<dl>
<dd>

**safety_filter:** `typing.Optional[bool]` — Ensure that you abide by the conditions of the Stable Diffusion license and do not expose unfiltered results in services or applications open to the public. For more information, please see https://github.com/huggingface/diffusers/pull/254
    
</dd>
</dl>

<dl>
<dd>

**seed:** `typing.Optional[int]` — The randomness seed to use for image generation. If not set, a random seed is used.
    
</dd>
</dl>

<dl>
<dd>

**strength:** `typing.Optional[float]` — Conceptually, indicates how much to transform the image. The image will be used as a starting point, adding more noise to it the larger the `strength`. The number of denoising steps depends on the amount of noise initially added. When `strength` is 1, it becomes pure noise, and the denoising process will run for the full number of iterations specified in `steps`. A value of 1, therefore, works like Txt2Img, essentially ignoring the reference image.
    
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

<details><summary><code>client.<a href="src/fern/client.py#L232-L319">get_endpoint_inpaint_get</a>(...) -> typing.Any</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.get_endpoint_inpaint_get(
    prompt="prompt",
    initial_image="initial_image",
    mask="mask",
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

**prompt:** `str` — The prompt to guide image generation.
    
</dd>
</dl>

<dl>
<dd>

**initial_image:** `str` — The image to use as input for image generation. It must have a width and height divisible by 8. 
    
</dd>
</dl>

<dl>
<dd>

**mask:** `str` — The mask to use for image generation. It must have the same width and height as the initial image. It will be converted to a black-and-white image, wherein white indicates the area to be inpainted.
    
</dd>
</dl>

<dl>
<dd>

**params_type:** `typing.Optional[GetEndpointInpaintGetRequestParamsType]` 
    
</dd>
</dl>

<dl>
<dd>

**model:** `typing.Optional[str]` — The model to use for image generation, e.g. 'runwayml/stable-diffusion-inpainting'.
    
</dd>
</dl>

<dl>
<dd>

**negative_prompt:** `typing.Optional[str]` — The prompt to dissuade image generation. Ignored when not using guidance (i.e., if `guidance` is `1`).
    
</dd>
</dl>

<dl>
<dd>

**steps:** `typing.Optional[int]` — The number of denoising steps. More denoising steps usually lead to a higher quality image at the expense of slower inference.
    
</dd>
</dl>

<dl>
<dd>

**guidance:** `typing.Optional[float]` — Higher guidance encourages generation closely linked to `prompt`, usually at the expense of lower image quality. Try using more steps to improve image quality when using high guidance. Guidance is disabled by setting `guidance` to `1`. `guidance` is defined as `w` of equation 2. of [ImagenPaper](https://arxiv.org/pdf/2205.11487.pdf). See also: [Classifier-Free Diffusion Guidance](https://arxiv.org/abs/2207.12598).
    
</dd>
</dl>

<dl>
<dd>

**scheduler:** `typing.Optional[GetEndpointInpaintGetRequestScheduler]` — The scheduler to use for image generation. Currently only 'plms', 'ddim', and 'k-lms', are supported.
    
</dd>
</dl>

<dl>
<dd>

**safety_filter:** `typing.Optional[bool]` — Ensure that you abide by the conditions of the Stable Diffusion license and do not expose unfiltered results in services or applications open to the public. For more information, please see https://github.com/huggingface/diffusers/pull/254
    
</dd>
</dl>

<dl>
<dd>

**seed:** `typing.Optional[int]` — The randomness seed to use for image generation. If not set, a random seed is used.
    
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

<details><summary><code>client.<a href="src/fern/client.py#L321-L352">create_task_task_post</a>(...) -> str</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, CreateTaskTaskPostRequest_Txt2Img

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.create_task_task_post(
    request=CreateTaskTaskPostRequest_Txt2Img(
        prompt="prompt",
    ),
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

**request:** `CreateTaskTaskPostRequest` 
    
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

<details><summary><code>client.<a href="src/fern/client.py#L354-L383">poll_task_status_task_task_id_get</a>(...) -> PollTaskStatusTaskTaskIdGetResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.poll_task_status_task_task_id_get(
    task_id="task_id",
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

**task_id:** `str` 
    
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

<details><summary><code>client.<a href="src/fern/client.py#L385-L414">delete_task_task_task_id_delete</a>(...) -> typing.Optional[typing.Any]</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.delete_task_task_task_id_delete(
    task_id="task_id",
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

**task_id:** `str` 
    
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

<details><summary><code>client.<a href="src/fern/client.py#L416-L472">login_access_token_token_post</a>(...) -> AuthToken</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.login_access_token_token_post(
    password="password",
    username="username",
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

**request:** `BodyLoginAccessTokenTokenPost` 
    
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

<details><summary><code>client.<a href="src/fern/client.py#L474-L499">public_access_token_token_all_post</a>() -> AuthToken</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.public_access_token_token_all_post()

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

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L501-L586">get_endpoint_txt2img_get</a>(...) -> typing.Any</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.get_endpoint_txt2img_get(
    prompt="prompt",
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

**prompt:** `str` — The prompt to guide image generation.
    
</dd>
</dl>

<dl>
<dd>

**params_type:** `typing.Optional[GetEndpointTxt2ImgGetRequestParamsType]` 
    
</dd>
</dl>

<dl>
<dd>

**model:** `typing.Optional[str]` — The model to use for image generation. One of: the *repo id* of a pretrained pipeline hosted on huggingface (e.g. 'CompVis/stable-diffusion-v1-4'), *a path* to a *directory* containing pipeline weights, (e.g., './my_model_directory/'). 
    
</dd>
</dl>

<dl>
<dd>

**negative_prompt:** `typing.Optional[str]` — The prompt to dissuade image generation. Ignored when not using guidance (i.e., if `guidance` is `1`).
    
</dd>
</dl>

<dl>
<dd>

**steps:** `typing.Optional[int]` — The number of denoising steps. More denoising steps usually lead to a higher quality image at the expense of slower inference.
    
</dd>
</dl>

<dl>
<dd>

**guidance:** `typing.Optional[float]` — Higher guidance encourages generation closely linked to `prompt`, usually at the expense of lower image quality. Try using more steps to improve image quality when using high guidance. Guidance is disabled by setting `guidance` to `1`. `guidance` is defined as `w` of equation 2. of [ImagenPaper](https://arxiv.org/pdf/2205.11487.pdf). See also: [Classifier-Free Diffusion Guidance](https://arxiv.org/abs/2207.12598).
    
</dd>
</dl>

<dl>
<dd>

**scheduler:** `typing.Optional[GetEndpointTxt2ImgGetRequestScheduler]` — The scheduler to use for image generation. Currently only 'plms', 'ddim', and 'k-lms', are supported.
    
</dd>
</dl>

<dl>
<dd>

**safety_filter:** `typing.Optional[bool]` — Ensure that you abide by the conditions of the Stable Diffusion license and do not expose unfiltered results in services or applications open to the public. For more information, please see https://github.com/huggingface/diffusers/pull/254
    
</dd>
</dl>

<dl>
<dd>

**seed:** `typing.Optional[int]` — The randomness seed to use for image generation. If not set, a random seed is used.
    
</dd>
</dl>

<dl>
<dd>

**width:** `typing.Optional[int]` — The pixel width of the generated image.
    
</dd>
</dl>

<dl>
<dd>

**height:** `typing.Optional[int]` — The pixel height of the generated image.
    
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

<details><summary><code>client.<a href="src/fern/client.py#L588-L622">signup_user_username_post</a>(...) -> UserBase</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.signup_user_username_post(
    username="username",
    password="password",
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

**username:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**password:** `str` 
    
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


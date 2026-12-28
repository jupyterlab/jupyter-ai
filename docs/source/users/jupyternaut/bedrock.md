# Jupyternaut with Amazon Bedrock

{ref}`(Return to the Jupyternaut page) <jupyternaut-bedrock>`

Bedrock supports many language model providers such as Amazon, Anthropic, Arcee AI, AutoGluon, BRIA AI, Camb.ai, Cohere, DeepSeek, Google, HuggingFace, IBM, Inception, Liquid AI, Meta, Mistral AI, Moonshot, NVIDIA, OpenAI, Qwen, Stability, Writer, etc., this is a sample of the many providers that are available.

To see all the available models, go to Amazon Bedrock in the AWS console and select `Model catalog` in the left panel:

<img src="../../_static/bedrock-model-access.png"
    width="95%"
    alt='Screenshot of the Amazon Bedrock console with the model catalog in the left panel.'
    class="screenshot" />

Serverless foundation models are automatically enabled across all AWS commercial regions when first invoked in your account, so you can start using them instantly. Note that for Anthropic models, some first-time users may need to submit use case details before they can access the model. For serverless models served from AWS Marketplace, a user with AWS Marketplace permissions must invoke the model once to enable it account-wide. After this one-time enablement, all users can access the model without needing these permissions.

Account administrators retain full control over model access through [IAM policies](https://docs.aws.amazon.com/bedrock/latest/userguide/security_iam_id-based-policy-examples.html) and [Service Control Policies](https://aws.amazon.com/blogs/security/unlock-new-possibilities-aws-organizations-service-control-policy-now-supports-full-iam-language/) to restrict model access as needed.

To get started, simply select a model from the Model catalog and open it in the playground or invoke the model using the [InvokeModel](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_runtime_InvokeModel.html) or [Converse API](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_runtime_Converse.html) operations. Note that for Anthropic models, some first-time users may need to submit use case details before they can access the model. Review our documentation for the complete list of available models.

All Bedrock serverless foundation model EULAs can be accessed [here](https://aws.amazon.com/legal/bedrock/third-party-models/). EULAs can also be accessed from the model details page in the Model catalog.

<img src="../../_static/bedrock-model-select.png"
    width="95%"
    alt='Screenshot of the Bedrock console where models may be selected.'
    class="screenshot" />

You may now select a Bedrock model in the model picker of the chat, or define a custom model with the ID `bedrock/<model-id>` in the Jupyternaut settings.

<!-- Bedrock also allows custom models to be trained from scratch or fine-tuned from a base model. Jupyter AI enables a custom model to be called in the chat panel using its `arn` (Amazon Resource Name). A fine-tuned model will have your 12-digit customer number in the ARN:

<img src="../_static/bedrock-chat-custom-model-arn.png"
    width="75%"
    alt='Screenshot of the Jupyter AI chat panel where the custom model is selected using model arn.'
    class="screenshot" />

As with custom models, you can also call a base model by its `model id` or its `arn`. An example of using a base model with its `model id` through the custom model interface is shown below:

<img src="../_static/bedrock-chat-basemodel-modelid.png"
    width="75%"
    alt='Screenshot of the Jupyter AI chat panel where the base model is selected using model id.'
    class="screenshot" />

An example of using a base model using its `arn` through the custom model interface is shown below:

<img src="../_static/bedrock-chat-basemodel-arn.png"
    width="75%"
    alt='Screenshot of the Jupyter AI chat panel where the base model is selected using its ARN.'
    class="screenshot" />

## Fine-tuning in Bedrock

To train a custom model in Amazon Bedrock, select `Custom models` in the Bedrock console as shown below, and then you may customize a base model by fine-tuning it or continuing to pre-train it:

<img src="../_static/bedrock-custom-models.png"
    width="75%"
    alt='Screenshot of the Bedrock custom models access in the left panel of the Bedrock console.'
    class="screenshot" />

For details on fine-tuning a base model from Bedrock, see this [reference](https://aws.amazon.com/blogs/aws/customize-models-in-amazon-bedrock-with-your-own-data-using-fine-tuning-and-continued-pre-training/); with related [documentation](https://docs.aws.amazon.com/bedrock/latest/userguide/custom-models.html).

Once the model is fine-tuned, it will have its own `arn`, as shown below:

<img src="../_static/bedrock-finetuned-model.png"
    width="75%"
    alt='Screenshot of the Bedrock fine-tuned model ARN in the Bedrock console.'
    class="screenshot" />

As seen above, you may click on `Purchase provisioned throughput` to buy inference units with which to call the custom model's API. Enter the model's `arn` in Jupyter AI's Language model user interface to use the provisioned model.

## Cross-Region Inference

Amazon Bedrock now permits cross-region inference, where a model hosted in a different region than that of the user may be specified, see the [inference profiles documentation](https://docs.aws.amazon.com/bedrock/latest/userguide/inference-profiles-support.html). Such models have IDs prefixed by a region identifier such as `us.meta.llama3-2-1b-instruct-v1:0`, for example. To use this feature, simply enter the Inference profile ID for the cross-region model instead of the ARN.

<img src="../_static/bedrock-cross-region-inference.png"
    width="75%"
    alt='Screenshot of Bedrock cross-region inference usage.'
    class="screenshot" />

## Summary

1. Bedrock Base models: All available models will already be available in the drop down model list. The above interface also allows use of base model IDs or ARNs, though this is unnecessary as they are in the dropdown list.
2. Bedrock Custom models: If you have fine-tuned a Bedrock base model you may use the ARN for this custom model. Make sure to enter the correct provider information, such as `amazon`, `anthropic`, `cohere`, `meta`, `mistral` (always in lower case).
3. Provisioned Models: These are models that run on dedicated endpoints. Users can purchase Provisioned Throughput Model Units to get faster throughput. These may be base or custom models. Enter the ARN for these models in the Model ID field.
4. Cross-region Inference: Use the Inference profile ID for the cross-region model instead of the ARN. -->

{ref}`(Return to the Jupyternaut page) <jupyternaut-bedrock>`


import json

from time import perf_counter
from datetime import datetime, timezone

from dotenv import dotenv_values
from openai import OpenAI

from .llm_client import BaseLLMProvider
from .manual_provider import import_manual_response


class DeepSeekProvider(BaseLLMProvider):

    provider_id = "deepseek_api"

    def __init__(
        self,
        secrets_path,
        model_id,
        messages_builder,
        authorization_guard,
        response_recorder,
        timeout=120,
        max_output_tokens=2000
    ):

        if not model_id:
            raise ValueError("Model ID is required")

        credentials = dotenv_values(
            secrets_path,
            encoding="utf-8-sig",
            interpolate=False
        )

        api_key = credentials.get(
            "DEEPSEEK_API_KEY"
        )

        if not api_key or not api_key.strip():
            raise ValueError(
                "DeepSeek API key is missing"
            )

        self.model_id = model_id

        self.messages_builder = messages_builder

        self.authorization_guard = (
            authorization_guard
        )

        self.response_recorder = (
            response_recorder
        )

        self.max_output_tokens = (
            max_output_tokens
        )

        self.client = OpenAI(
            api_key=api_key,
            base_url="https://api.deepseek.com",
            timeout=timeout,
            max_retries=0
        )

        self.last_usage = None

        self.last_response = None

    def assess(self, request):

        messages = self.messages_builder(
            request
        )

        self.authorization_guard(
            request,
            messages,
            self.max_output_tokens
        )

        start = perf_counter()

        completion = (
            self.client.chat.completions.create(

                model=self.model_id,

                messages=messages,

                response_format={
                    "type": "json_object"
                },

                max_tokens=self.max_output_tokens,

                stream=False,

                extra_body={
                    "thinking": {
                        "type": "disabled"
                    }
                }
            )
        )

        elapsed = perf_counter() - start

        self.last_response = (
            completion.model_dump(mode="json")
        )

        self.last_usage = {

            "request_id": request.request_id,

            "provider_id": self.provider_id,

            "requested_model": self.model_id,

            "actual_model": completion.model,

            "elapsed_seconds": elapsed,

            "created_at": datetime.now(
                timezone.utc
            ).isoformat(),

            "usage": (
                completion.usage.model_dump(
                    mode="json"
                )
                if completion.usage
                else None
            ),

            "finish_reason": (
                completion.choices[0].finish_reason
                if completion.choices
                else None
            )
        }

        # Save response and usage before validation

        self.response_recorder(
            self.last_response,
            self.last_usage
        )

        if not completion.choices:

            raise ValueError(
                "No completion choices"
            )

        choice = completion.choices[0]

        if choice.finish_reason != "stop":

            raise ValueError(
                "Completion did not finish normally"
            )

        content = choice.message.content

        if not content:

            raise ValueError(
                "Empty model response"
            )

        response = import_manual_response(

            request=request,

            raw_json=content,

            provider_id=self.provider_id,

            model_id=completion.model,

            is_mock=False
        )

        return response

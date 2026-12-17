
def calculate_usage_cost(
    usage,
    prices,
    usd_rub_rate
):

    prompt_tokens = int(
        usage["prompt_tokens"]
    )

    completion_tokens = int(
        usage["completion_tokens"]
    )

    cache_hit = usage.get(
        "prompt_cache_hit_tokens"
    )

    if cache_hit is None:

        cache_hit = (
            usage.get("prompt_tokens_details")
            or {}
        ).get("cached_tokens")

    cache_information_available = (
        cache_hit is not None
    )

    cache_hit = int(cache_hit or 0)

    if not 0 <= cache_hit <= prompt_tokens:

        raise ValueError(
            "Invalid cache token count"
        )

    if completion_tokens < 0:

        raise ValueError(
            "Invalid completion token count"
        )

    cache_miss = prompt_tokens - cache_hit

    reported_miss = usage.get(
        "prompt_cache_miss_tokens"
    )

    if reported_miss is not None:

        if int(reported_miss) != cache_miss:

            raise ValueError(
                "Inconsistent cache usage"
            )

    cost_usd = (

        cache_hit
        * prices["input_cache_hit"]

        +

        cache_miss
        * prices["input_cache_miss"]

        +

        completion_tokens
        * prices["output"]

    ) / 1_000_000

    return {

        "prompt_tokens": prompt_tokens,

        "completion_tokens": completion_tokens,

        "total_tokens":
            prompt_tokens + completion_tokens,

        "cache_hit_tokens": cache_hit,

        "cache_miss_tokens": cache_miss,

        "cache_information_available":
            cache_information_available,

        "estimated_cost_usd": cost_usd,

        "estimated_cost_rub":
            cost_usd * usd_rub_rate
    }

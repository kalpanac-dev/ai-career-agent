input_tokens = 600
output_tokens = 200

input_price_per_million = 0.50
output_price_per_million = 3.00

input_cost = (
    input_tokens / 1_000_000
) * input_price_per_million

output_cost = (
    output_tokens / 1_000_000
) * output_price_per_million

total_cost = input_cost + output_cost

requests_per_day = 1000

daily_cost = total_cost * requests_per_day
monthly_cost = daily_cost * 30

print(f"Input tokens: {input_tokens}")
print(f"Output tokens: {output_tokens}")

print(f"Input cost: ${input_cost:.6f}")
print(f"Output cost: ${output_cost:.6f}")
print(f"Total cost: ${total_cost:.6f}")

print(f"Daily cost: ${daily_cost:.2f}")
print(f"Monthly cost: ${monthly_cost:.2f}")
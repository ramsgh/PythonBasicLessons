"""
================================================================================
Day 53 (D53): Python Basics for AI (Part 1) — 30 Basic Exercises
Covering: Data Types, Strings, Lists, Dicts, Tuples, Sets, Control Flow, 
List Comprehensions, and Functions (*args, **kwargs).
================================================================================
"""

# ==============================================================================
# SECTION 1: Basic Data Types & Variables (Exercises 1 - 5)
# ==============================================================================

# Ex 1: Integer & Float Operations
model_accuracy = 0.945  # float
epochs = 50             # int
total_training_steps = int(epochs * 100)
print(f"Ex 1: Accuracy = {model_accuracy:.2%}, Total Steps = {total_training_steps}")

# Ex 2: String Formatting & Type Check
dataset_name = "COCO Image Dataset"
sample_count = 120000
print(f"Ex 2: Dataset '{dataset_name}' contains {sample_count} samples. Type: {type(sample_count)}")

# Ex 3: Boolean Flags & Logic
is_gpu_available = True
is_quantized = False
can_run_llm = is_gpu_available and not is_quantized
print(f"Ex 3: Can run LLM locally? {can_run_llm}")

# Ex 4: Type Conversion (Casting)
raw_input_batch = "64"
batch_size = int(raw_input_batch)
learning_rate_str = "0.001"
learning_rate = float(learning_rate_str)
print(f"Ex 4: Batch Size = {batch_size} ({type(batch_size)}), LR = {learning_rate}")

# Ex 5: None Type & Dynamic Reassignment
embedding_cache = None
print(f"Ex 5: Initial Cache = {embedding_cache}")
embedding_cache = [0.12, 0.45, 0.98]
print(f"Ex 5: Updated Cache = {embedding_cache}")


# ==============================================================================
# SECTION 2: Strings & Text Manipulation (Exercises 6 - 9)
# ==============================================================================

# Ex 6: String Slicing
prompt = "System Prompt: You are a helpful AI assistant."
prefix = prompt[:13]
core_instruction = prompt[15:]
print(f"Ex 6: Prefix = '{prefix}', Core = '{core_instruction}'")

# Ex 7: String Clean-up (strip, lower, replace)
user_query = "   What is Retrieval-Augmented Generation?  " 
cleaned_query = user_query.strip().lower().replace("retrieval-augmented generation", "RAG")
print(f"Ex 7: Cleaned Query = '{cleaned_query}'")

# Ex 8: String Splitting & Joining
raw_tags = "python,ai,langchain,vector-db,fastapi"
tags_list = raw_tags.split(",")
formatted_tags = " | ".join([t.upper() for t in tags_list])
print(f"Ex 8: Formatted Tags = {formatted_tags}")

# Ex 9: String Searching & Checking
document = "Transformer models utilize self-attention mechanisms to process tokens."
contains_attention = "self-attention" in document
starts_with_trans = document.startswith("Transformer")
print(f"Ex 9: Contains Attention? {contains_attention}, Starts with Transformer? {starts_with_trans}")


# ==============================================================================
# SECTION 3: Lists & Array Operations (Exercises 10 - 13)
# ==============================================================================

# Ex 10: List Creation & Append/Pop
model_stack = ["GPT-3.5", "Claude-3-Haiku"]
model_stack.append("Llama-3-8B")
last_added = model_stack.pop()
print(f"Ex 10: Current Stack = {model_stack}, Popped = {last_added}")

# Ex 11: List Indexing & Slicing
metrics = [0.78, 0.82, 0.89, 0.91, 0.94, 0.96]
recent_metrics = metrics[-3:]
first_metric = metrics[0]
print(f"Ex 11: First = {first_metric}, Recent 3 = {recent_metrics}")

# Ex 12: List Searching & Counting
tokens = ["user", "prompt", "system", "user", "context", "user"]
user_token_count = tokens.count("user")
prompt_index = tokens.index("prompt")
print(f"Ex 12: 'user' count = {user_token_count}, 'prompt' index = {prompt_index}")

# Ex 13: List Sorting & Reversing
latency_ms = [450, 120, 890, 230, 310]
latency_ms.sort()  # Ascending
print(f"Ex 13: Sorted Latency = {latency_ms}, Min = {latency_ms[0]}, Max = {latency_ms[-1]}")


# ==============================================================================
# SECTION 4: Dictionaries & Key-Value Stores (Exercises 14 - 17)
# ==============================================================================

# Ex 14: Dictionary Creation & Value Retrieval
model_config = {
    "model_name": "gpt-4o",
    "temperature": 0.7,
    "max_tokens": 1024,
    "stream": True
}
print(f"Ex 14: Model = {model_config['model_name']}, Temp = {model_config.get('temperature')}")

# Ex 15: Updating & Adding Dictionary Keys
model_config["top_p"] = 0.95
model_config["temperature"] = 0.2  # Update existing
print(f"Ex 15: Updated Config = {model_config}")

# Ex 16: Dictionary Keys, Values, and Items Iteration
token_costs = {"input_per_1k": 0.0015, "output_per_1k": 0.0020}
for key, value in token_costs.items():
    print(f"Ex 16: {key} -> ${value}")

# Ex 17: Safely Deleting & Popping Keys
model_config.pop("stream", None)
print(f"Ex 17: Config after pop = {list(model_config.keys())}")


# ==============================================================================
# SECTION 5: Tuples & Sets (Exercises 18 - 20)
# ==============================================================================

# Ex 18: Tuple Immutability & Unpacking
embedding_dim = (1, 1536)  # (batch_size, dimensions)
batch, dims = embedding_dim
print(f"Ex 18: Unpacked -> Batch = {batch}, Vector Dimensions = {dims}")

# Ex 19: Set Uniqueness (Removing Duplicates)
raw_keywords = ["python", "ai", "ml", "python", "nlp", "ai", "vector"]
unique_keywords = set(raw_keywords)
print(f"Ex 19: Unique Keywords = {unique_keywords}")

# Ex 20: Set Operations (Union, Intersection, Difference)
required_skills = {"python", "sql", "pytorch", "langchain"}
candidate_skills = {"python", "javascript", "sql", "docker"}
common_skills = required_skills.intersection(candidate_skills)
missing_skills = required_skills.difference(candidate_skills)
print(f"Ex 20: Common = {common_skills}, Missing = {missing_skills}")


# ==============================================================================
# SECTION 6: Control Flow (Exercises 21 - 24)
# ==============================================================================

# Ex 21: Conditional IF-ELIF-ELSE
score = 0.88
if score >= 0.90:
    tier = "Excellent"
elif score >= 0.75:
    tier = "Good"
else:
    tier = "Needs Fine-tuning"
print(f"Ex 21: Model Evaluation Tier = {tier}")

# Ex 22: For Loop with Enumerate
documents = ["Doc A: Introduction to RAG", "Doc B: Vector DB Indexing", "Doc C: Prompt Patterns"]
for idx, doc in enumerate(documents, start=1):
    print(f"Ex 22: Chunk #{idx} -> {doc}")

# Ex 23: While Loop with Exit Condition
retry_count = 0
max_retries = 3
api_success = False

while retry_count < max_retries and not api_success:
    retry_count += 1
    if retry_count == 2:
        api_success = True
    print(f"Ex 23: Attempt {retry_count} - Success: {api_success}")

# Ex 24: Nested Loops (Grid Search Simulation)
learning_rates = [0.01, 0.001]
batch_sizes = [16, 32]
for lr in learning_rates:
    for bs in batch_sizes:
        print(f"Ex 24: Training Trial -> LR: {lr}, Batch Size: {bs}")


# ==============================================================================
# SECTION 7: List & Dictionary Comprehensions (Exercises 25 - 26)
# ==============================================================================

# Ex 25: List Comprehension with Filtering
scores = [0.45, 0.89, 0.92, 0.61, 0.98, 0.73]
high_scores = [s for s in scores if s >= 0.80]
print(f"Ex 25: High Performance Scores = {high_scores}")

# Ex 26: Dictionary Comprehension
words = ["python", "langchain", "openai", "fastapi"]
word_lengths = {word: len(word) for word in words}
print(f"Ex 26: Word Length Dict = {word_lengths}")


# ==============================================================================
# SECTION 8: Functions, Default Parameters, *args & **kwargs (Exercises 27 - 30)
# ==============================================================================

# Ex 27: Basic Function with Return Value
def calculate_token_cost(token_count: int, cost_per_1k: float = 0.0015) -> float:
    """Calculates total cost based on token count."""
    return (token_count / 1000) * cost_per_1k

print(f"Ex 27: Cost for 15,000 tokens = ${calculate_token_cost(15000):.4f}")

# Ex 28: Function Returning Multiple Values
def evaluate_predictions(y_true: list, y_pred: list):
    """Calculates accuracy and total count."""
    correct = sum(1 for t, p in zip(y_true, y_pred) if t == p)
    total = len(y_true)
    accuracy = correct / total if total > 0 else 0.0
    return accuracy, correct, total

acc, corr, tot = evaluate_predictions([1, 0, 1, 1], [1, 0, 0, 1])
print(f"Ex 28: Accuracy = {acc:.2%} ({corr}/{tot} correct)")

# Ex 29: Variable Positional Arguments (*args)
def combine_prompts(*prompts):
    """Concatenates arbitrary prompt text blocks."""
    return "---".join(prompts)

combined = combine_prompts("System: You are helpful.", "User: Explain RAG.", "Context: RAG combines search and LLMs.")
print(f"Ex 29: Combined Prompt Length = {len(combined)} chars")

# Ex 30: Variable Keyword Arguments (**kwargs)
def build_llm_payload(prompt: str, **model_params):
    """Dynamically builds API request payload dictionary."""
    payload = {"prompt": prompt, "parameters": model_params}
    return payload

payload = build_llm_payload(
    "Summarize this report", 
    model="gpt-4o", 
    temperature=0.2, 
    max_tokens=500
)
print(f"Ex 30: Built Payload = {payload}")

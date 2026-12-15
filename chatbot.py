
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

# Load the pretrained BlenderBot model
model_name = "facebook/blenderbot-400M-distill"

model = AutoModelForSeq2SeqLM.from_pretrained(model_name)
tokenizer = AutoTokenizer.from_pretrained(model_name)

# Store conversation history
conversation_history = []

print("\n🤖 BlenderBot Chatbot is ready!")
print("Type 'exit' to end the conversation.\n")

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Bot: Goodbye! Have a great day!")
        break

    # Combine previous conversation with the latest input
    history_string = "\n".join(conversation_history)

    prompt = history_string + f"\nUser: {user_input}\nBot:"

    # Convert text into tokens
    inputs = tokenizer(
        prompt,
        return_tensors="pt",
        truncation=True,
        max_length=512
    )

    # Generate chatbot response
    outputs = model.generate(
        **inputs,
        max_new_tokens=60,
        no_repeat_ngram_size=3,
        repetition_penalty=1.3,
        do_sample=True,
        temperature=0.6,
        top_p=0.85
    )

    # Convert generated tokens back into text
    response = tokenizer.decode(
        outputs[0],
        skip_special_tokens=True
    ).strip()

    print(f"Bot: {response}\n")

    # Save conversation history
    conversation_history.append(f"User: {user_input}")
    conversation_history.append(f"Bot: {response}")

    # Keep only the latest six history entries
    conversation_history = conversation_history[-6:]


from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

tokenizer = AutoTokenizer.from_pretrained("google/flan-t5-small")
model = AutoModelForSeq2SeqLM.from_pretrained("google/flan-t5-small")

def generate_response(input_text):
    memory.append(input_text)
    prompt = "\n".join(memory)
    input_ids = tokenizer(prompt, return_tensors="pt").input_ids
    outputs = model.generate(input_ids, max_new_tokens=80)
    reply = tokenizer.decode(outputs[0], skip_special_tokens=True)

    ##memory.append(f"Bot: {reply}")
    return reply

memory = ["Bot: is called Bot.", "User: name is Klara.", "Bot answer questions from User.", "The sun is in the sky.", "The house is in the woods.", "The lake is left of the house."] 

input_text = input("Enter a message: ")
memory.append(f"User: {input_text}")
while input_text != "quit":
    ##input_ids = tokenizer(input_text, return_tensors="pt").input_ids
    ##outputs = model.generate(input_ids)
    ##print("Chatty: ", tokenizer.decode(outputs[0], skip_special_tokens=True))
    print("Bot:", generate_response(input_text))
    input_text = input("Enter a message: ")
    memory.append(f"User: {input_text}")



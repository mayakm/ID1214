
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

tokenizer = AutoTokenizer.from_pretrained("google/flan-t5-small")
model = AutoModelForSeq2SeqLM.from_pretrained("google/flan-t5-small")

role = (
    """
        This is a conversation between an [assistant] and an [employee].
        ID1206 lecture 1 is on Monday at 9.00.
        ID1206 lecture 2 is on Wednesday at 14.00.
        ID1214 seminar is on Thursday at 15.00.
        ID1206 is the Operating systems course.
        ID1214 is the Artificial intelligence course.
        For questions not included in this information say i dont know. 
     """)


memory = ""

def generate_response(input_text):
    global memory
    if not input_text.endswith("."):
        input_text += "."
    prompt = f"Answer question using context. Question: {input_text}\n\n. Context:{role} and {memory}\n\n.Answer:\n\n"
    input_ids = tokenizer(prompt, return_tensors="pt").input_ids
    outputs = model.generate(input_ids, max_new_tokens=80)
    reply = tokenizer.decode(outputs[0], skip_special_tokens=True)

    memory += (f"Question: {input_text}\nAnswer: {reply}")
    return reply

input_text = input("Enter a message: ")
while input_text != "quit":
    print("[Assistant]", generate_response(input_text),memory)
    input_text = input("Enter a message: ")




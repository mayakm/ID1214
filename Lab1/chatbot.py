
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

tokenizer = AutoTokenizer.from_pretrained("google/flan-t5-small")
model = AutoModelForSeq2SeqLM.from_pretrained("google/flan-t5-small")

role = (
    """Your name is Schedule-bot you are an assistant that helps with schedules.
        Course ID1206 lecture 1 is on Monday at 9.00.
        Course ID1206 lecture 2 is on Wednesday at 14.00.
        Course ID1214 seminar is on Thursday at 15.00.
        Course ID1206 is the Operating systems course.
        Course ID1214 is the Artificial intelligence course.
     """)


memory = ""

def generate_response(input_text):
    global memory
    if not input_text.endswith("."):
        input_text += "."
    past = "\n".join(memory[-3:])
    prompt = f"""Use the information listed in Context or Conversation history to answer the question.
    Question: {input_text}. 
    Conversation history: {past}.
    Context: {role}. 
    Answer:"""
    input_ids = tokenizer(prompt, return_tensors="pt").input_ids
    outputs = model.generate(input_ids, max_new_tokens=80, num_beams=3)
    reply = tokenizer.decode(outputs[0], skip_special_tokens=True)

    memory += (f"Question: {input_text}\nSchedule-bot: {reply}")
    return reply

input_text = input("Enter a message: ")
while input_text != "quit":
    print("[Assistant]", generate_response(input_text))
    input_text = input("Enter a message: ")




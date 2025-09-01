from transformers import pipeline
 
 
summarizer_pipeline = pipeline("summarization", model="facebook/bart-large-cnn")
 
def generate_summary(transcript):
    summary = summarizer_pipeline(transcript, max_length=130, min_length=30, do_sample=False)
    return summary[0]['summary_text']
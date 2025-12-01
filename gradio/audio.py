import gradio as gr
import whisper

# Load Whisper model (small, medium, or large)
model = whisper.load_model("small")

def transcribe(audio_file):
    if audio_file is None:
        return "No audio received."
    
    result = model.transcribe(audio_file)
    return result["text"]

demo = gr.Interface(
    fn=transcribe,
    inputs=gr.Audio(type="filepath", label="Speak or Upload Audio"),
    outputs=gr.Textbox(label="Transcription"),
    title="Speech Recognition",
    description="Uses Whisper to convert speech to text."
)

if __name__ == "__main__":
    demo.launch()

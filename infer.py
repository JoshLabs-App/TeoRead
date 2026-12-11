# 潮读 TeoRead TTS 推理示例
# 先装 CosyVoice：git clone --recursive https://github.com/FunAudioLLM/CosyVoice && pip install -r CosyVoice/requirements.txt
# 用法：python infer.py "耶和华是我的牧者，我必不致缺乏。" out.wav [prompts/female.wav]
import sys, os
sys.path.insert(0, 'CosyVoice'); sys.path.insert(0, 'CosyVoice/third_party/Matcha-TTS')
import torchaudio
from huggingface_hub import snapshot_download
from cosyvoice.cli.cosyvoice import AutoModel

model_dir = snapshot_download('Joshlabsapp/TeoRead-TTS')
text = sys.argv[1]
out = sys.argv[2] if len(sys.argv) > 2 else 'out.wav'
prompt = sys.argv[3] if len(sys.argv) > 3 else os.path.join(model_dir, 'prompts/female.wav')

m = AutoModel(model_dir=model_dir)
for r in m.inference_instruct2(text, 'You are a helpful assistant. 请用潮汕话表达。<|endofprompt|>', prompt, stream=False):
    torchaudio.save(out, r['tts_speech'], m.sample_rate)
print('saved', out)

# 潮读 TeoRead TTS · 潮州话语音合成

输入汉字，念成潮州话。本版先做**读书音（文读）**，日常口语（白读）版随后推出。

模型下载：[Hugging Face · Joshlabsapp/TeoRead-TTS](https://huggingface.co/Joshlabsapp/TeoRead-TTS) · [魔搭 · JoshLabs/TeoRead-TTS](https://modelscope.cn/models/JoshLabs/TeoRead-TTS)

TeoRead TTS turns Chinese text into Teochew (Chaozhou) speech. This first release focuses on **literary pronunciation** (文读), the formal register for reading written text aloud; a colloquial (白读) version will follow.

## 第一站：文读

潮州话里，同一个字常有两种读法：口语里说的**白读**，和照着书面文字念的**文读**（读书音）。
TeoRead 先从文读做起：

- **照字念、一字一音**：书面文字怎么写就怎么念，读音有规可循，适合朗读经文、讲稿、通知、新闻稿等正式文字。
- **统一标准**：不混口音、不混口语读法，听起来端正清楚。
- **可换音色**：给一段 3–10 秒参考录音，就能用这个声音念。

文读是潮州话里最规范、最书面的一层，也是目前语音合成里最缺的一块，所以我们先把它做扎实。之后会推出日常口语（白读）版本，让同一个模型既能端正朗读，也能自然说话。

## 版本

| 版本 | 内容 | 状态 |
|---|---|---|
| v0.1 | 汉字输入（2026-12） | 本版 |
| v0.2 | 潮州拼音输入，配套公开文读字表 | 开发中 |
| Lite | 小模型，手机可离线运行 | 开发中 |
| 日常版 | 日常口语（白读）读法，可与文读切换 | 规划中 |

## 试听

| 文字 | 试听 |
|---|---|
| 神爱世人，甚至将他的独生子赐给他们，叫一切信他的，不至灭亡，反得永生。 | [samples/t1_jhn3_16.mp3](samples/t1_jhn3_16.mp3) |
| 爱是恒久忍耐，又有恩慈；爱是不嫉妒；爱是不自夸，不张狂， | [samples/t3_1co13_4.mp3](samples/t3_1co13_4.mp3) |
| 耶和华是我的牧者，我必不致缺乏。 | [samples/t5_psa23_1.mp3](samples/t5_psa23_1.mp3) |
| 明天早上八点，大家在教会门口集合。 | [samples/t7_notice.mp3](samples/t7_notice.mp3) |
| 今天天气很好，我们一起去吃饭吧。 | [samples/t6_daily.mp3](samples/t6_daily.mp3) |

## 使用

TeoRead 使用 [CosyVoice](https://github.com/FunAudioLLM/CosyVoice) 的推理代码。

```bash
git clone --recursive https://github.com/FunAudioLLM/CosyVoice
pip install -r CosyVoice/requirements.txt huggingface_hub
python infer.py "耶和华是我的牧者，我必不致缺乏。" out.wav
```

- 换音色：第三个参数给一段 3–10 秒参考录音，例如 `prompts/male.wav`。
- 支持 CUDA、Apple Silicon（MPS）和 CPU。

## 联系 Contact

合作、问题反馈、读音纠错：**hello@joshlabs.app**

## 致谢

- 基座模型：阿里通义 [Fun-CosyVoice3-0.5B](https://huggingface.co/FunAudioLLM/Fun-CosyVoice3-0.5B-2512)（Apache-2.0）

## 局限

- 本版按文读念，日常口语、俗语也会读成文读；口语读法等日常版。
- 多音字按上下文判断，个别仍会读错；v0.2 改用拼音输入后改善。

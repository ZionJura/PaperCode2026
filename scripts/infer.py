from transformers import AutoModelForCausalLM, AutoTokenizer, TextStreamer, AutoProcessor
import torch
import matplotlib.pyplot as plt
import numpy as np
import os,sys
from tqdm import tqdm
model_path = "../models/" # Your model path here
model = AutoModelForCausalLM.from_pretrained(model_path, trust_remote_code=True, device_map='cuda:0', torch_dtype='auto')
tokenizer = AutoTokenizer.from_pretrained(model_path, trust_remote_code=True, add_generation_prompt=True,
        enable_thinking=False)
processor = AutoProcessor.from_pretrained(model_path, trust_remote_code=True, tokenizer=tokenizer)
prompt = "this is your prompt and timeseries data:<ts><ts/>"
prompt = f"<|im_start|>system\nYou are a helpful assistant.<|im_end|><|im_start|>user\n{prompt}<|im_end|><|im_start|>assistant\n"
timeseries = [[]] # Your time series data here as a list of number
inputs = processor(text=[prompt], timeseries=timeseries, padding=True, return_tensors="pt")
outputs = model.generate(
                        **inputs,
                        max_new_tokens=5000,
                        temperature=0.1,
                        use_cache=False,
                        max_time=60.0
                        #streamer=streamer
                    )
input_len = inputs['attention_mask'][0].sum().item()
output = outputs[0][input_len:]
text_out = tokenizer.decode(output, skip_special_tokens=True)
print(text_out)
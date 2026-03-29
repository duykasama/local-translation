import torch
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

class Translator:
    def __init__(self, device=None):
        self.device = device or ("cuda" if torch.cuda.is_available() else "cpu")

        self.tokenizer = AutoTokenizer.from_pretrained(
            "VietAI/envit5-translation",
            use_fast=False
        )

        self.model = AutoModelForSeq2SeqLM.from_pretrained(
            "VietAI/envit5-translation"
        ).to(self.device)

        self.model.eval()

    def translate(self, texts):
        INPUT_PREFIX = "en: "
        OUTPUT_PREFIX = "vi: "

        inputs = [INPUT_PREFIX + t for t in texts]

        encodings = self.tokenizer(
            inputs,
            return_tensors="pt",
            padding=True,
            truncation=True
        ).to(self.device)

        with torch.no_grad():
            outputs = self.model.generate(
                **encodings,
                max_new_tokens=100
            )

        decoded = self.tokenizer.batch_decode(
            outputs,
            skip_special_tokens=True
        )

        return [t.replace(OUTPUT_PREFIX, "").strip() for t in decoded]

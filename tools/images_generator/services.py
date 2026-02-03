from diffusers import ZImagePipeline
import torch
import uuid
from term_image.image import from_file

class ImageGeneratorServices:
    def __init__(self):
        self.model_name = "Tongyi-MAI/Z-Image"
        self.pipe = ZImagePipeline.from_pretrained(self.model_name, torch_dtype=torch.bfloat16,  low_cpu_mem_usage=False)
        self.pipe = self.pipe.to("cuda")

        # Generate with different aspect ratios
        self.aspect_ratios = {
            "1:1": (1328, 1328),
            "16:9": (1664, 928),
            "9:16": (928, 1664),
            "4:3": (1472, 1104),
            "3:4": (1104, 1472),
            "3:2": (1584, 1056),
            "2:3": (1056, 1584),
        }

    def display_image_smart(filepath:str):
        """Affiche l'image en couleur dans le terminal"""
        try:
            image = from_file(filepath)
            image.draw()
        except Exception as e:
            print(f"❌ Erreur d'affichage : {e}")
    
    def generate(self, prompt:str):

        width, height = self.aspect_ratios["16:9"]

        image = self.pipe(
            prompt=prompt,
            width=512,
            height=512,
            num_inference_steps=20,
            guidance_scale=4,
            generator=torch.Generator("cuda").manual_seed(42),
          
        ).images[0]
        filepath = f"./output/generated_{uuid.uuid4()}.png"
        image.save(filepath)
        print(f"💾 Image generated and saved to {filepath}")
        return filepath

    def generate_batch(self, prompts:str):
        pass

    def cancel(self):
        pass
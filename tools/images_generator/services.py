from diffusers import ZImagePipeline
import torch
import uuid
from term_image.image import from_file
from safetensors.torch import load_file

class ImageGeneratorServices:
    def __init__(self):
        self.model_name = "Tongyi-MAI/Z-Image"
      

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
    def init_pipe(self):
        if hasattr(self, 'pipe') and self.pipe is not None:
            return
        
        print("🚀 Initializing Pipeline...")
        self.pipe = ZImagePipeline.from_pretrained(
            self.model_name, 
            torch_dtype=torch.bfloat16,  
            low_cpu_mem_usage=True
        )
        
        # Memory optimizations
        try:
            self.pipe.enable_model_cpu_offload()
            print("✅ Model CPU offload enabled")
        except AttributeError:
            self.pipe.to("cuda")
            print("⚠️ Sequential offload not available, moving to CUDA")

        try:
            self.pipe.enable_vae_tiling()
            print("✅ VAE tiling enabled")
        except AttributeError:
            pass

    def generate(self, query:str):
        # Clear cache before starting
        if torch.cuda.is_available():
            torch.cuda.empty_cache()

        n_steps = 28
        high_noise_frac = 0.8

        self.init_pipe()

        width, height = self.aspect_ratios["16:9"]
        prompt = f"""
        \n
        You are a Pixar style 3D animation character designer,
        \n
        ***Human Query***:
        {query}
        \n
        ***Instruction***:
        - Pixar style 3D animated image.
        - Colorful lighting.
        - Cinematic render.
        - Cute character.
        - Cinematic lighting.
        - Vibrant colors.
        \n
        ***Output***:
        - PNG image.
        """
        gen = torch.Generator("cuda")

  # Generate seed .manual_seed(42)
        print("Seed: ", gen.seed())
        image = self.pipe(
            prompt=prompt,
            width=width,
            height=height,
            num_inference_steps=n_steps,
            guidance_scale=4,
            generator=gen,
          
        ).images[0] 

        filepath = f"./output/generated_{uuid.uuid4()}.png"
        image.save(filepath)
        print(f"💾 Image generated and saved to {filepath}")
        return filepath

    def generate_batch(self, prompts:str):
        pass

    def cancel(self):
        pass
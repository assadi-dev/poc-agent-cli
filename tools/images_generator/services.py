from diffusers import ZImagePipeline
import torch
import uuid
from term_image.image import from_file
from safetensors.torch import load_file

class ImageGeneratorServices:
    def __init__(self):
        self.model_name = "Tongyi-MAI/Z-Image"
      

        # Generate with different aspect ratios
        # Standardized resolutions around 1MP (1024x1024) for 8GB VRAM stability
        self.aspect_ratios = {
            "1:1": (1024, 1024),
            "16:9": (1344, 768),
            "9:16": (768, 1344),
            "4:3": (1152, 896),
            "3:4": (896, 1152),
            "3:2": (1216, 832),
            "2:3": (832, 1216),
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
            # This is the most effective way to run large models on limited VRAM
            # It loads sub-modules to GPU only when needed.
            self.pipe.enable_model_cpu_offload()
            print("✅ Model CPU offload enabled (Aggressive memory saving)")
        except Exception as e:
            print(f"⚠️ Could not enable CPU offload: {e}")
            self.pipe.to("cuda")
            print("⚠️ Moving entire model to CUDA (High VRAM usage Risk)")

        try:
            self.pipe.enable_vae_tiling()
            print("✅ VAE tiling enabled")
        except AttributeError:
            pass

    def generate(self, query:str):
        # Prevent memory accumulation from previous runs
        import gc
        gc.collect()
        if torch.cuda.is_available():
            torch.cuda.empty_cache()

        n_steps = 28
        
        self.init_pipe()

        # Conservative resolution to avoid OOM on 8GB cards
        # 1664 x 928 is very heavy; let's try a safer 1024x1024 or similar total pixels
        width, height = self.aspect_ratios["4:3"]
        print(f"🎨 Generating at {width}x{height}...")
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
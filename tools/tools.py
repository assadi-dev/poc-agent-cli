from tools.images_generator.services import ImageGeneratorServices
from langchain.tools import tool

class Tools:
    def __init__(self):
        pass
    
    @tool("Generate an image based on a prompt",description="Generate an image based on a prompt,use this tool when the user ask to generate an image, return the path of the image")
    def generate_image_tool(prompt:str):
        """Generate an image based on a prompt"""
        image_generator_services = ImageGeneratorServices()
        result = image_generator_services.generate(prompt)
        return result
     
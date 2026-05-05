import os
from jinja2 import Environment, FileSystemLoader

PROMPTS_DIR = os.path.join(os.path.dirname(__file__), "..", "prompts")

jinja_env = Environment(loader=FileSystemLoader(PROMPTS_DIR), autoescape=False)

def load_prompt(template_name: str, **kwargs) -> str:
    """
    Loads a jinja2 template from the prompts directory and renders it with the given kwargs.
    """
    template = jinja_env.get_template(template_name)
    return template.render(**kwargs)

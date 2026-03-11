from django import template
from nbconvert import HTMLExporter
import nbformat
import os

register = template.Library()

@register.filter
def nbconvert(value):
    try:
        # Chemin absolu du fichier
        file_path = value.path
        if not os.path.exists(file_path):
            return f"Fichier {file_path} non trouvé."
        
        with open(file_path, 'r', encoding='utf-8') as f:
            notebook_content = nbformat.read(f, as_version=4)
        
        exporter = HTMLExporter()
        body, _ = exporter.from_notebook_node(notebook_content)
        return body
    except Exception as e:
        return f"Erreur de conversion: {str(e)}"
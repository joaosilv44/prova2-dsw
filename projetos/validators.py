from django.core.exceptions import ValidationError
from django.validators import M

def validar_minimo_palavras(value):
    palavras = 0
    for c in value:
        if c == " ":
            palavras += 1

    if palavras < 20:
        raise ValidationError("O resumo deve ter no mínimo 20 palavras, o resumo informado tem %(palavras)s")
        
def validar_tamanho_arquivo(value):
    limite = 10 * (1024 * 1024)
    if value.size() > limite:
        raise ValidationError("O banner deve ser uma imagem de até 10 MB")
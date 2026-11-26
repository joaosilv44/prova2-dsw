from django import forms, ModelForm

from .models import Integrante, Projeto

class ProjetoForm(ModelForm):
    class Meta:
        model = Projeto
        fields = ["titulo", "resumo", "area", "orientador", "coorientador", "banner"]

    def clean_titulo(self):
        titulo = self.cleanned_data.get("titulo")
        if titulo == titulo.upper():
            raise ValidationError(
                "O título não pode ser escrito todo em letras maiúsculas."
            )

        
IntegranteFormSet = modelformset_factory(Integrante, fields=["nome", "matricula"],min_num=1, extra=2)

    
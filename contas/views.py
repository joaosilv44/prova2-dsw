from django.contrib.auth import User, UserCreationForm

class BaseUserCreationForm():
    model = User
    form_class = UserCreationForm
    success_url = [projetos:index]

    def valid(self):
        return super().UserCreationForm.is_valid()
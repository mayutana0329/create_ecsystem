from django import forms

class ArticleCreateForm(forms.Form):
    name = forms.CharField(label="投稿者名", required=True)
    content = forms.CharField(label="投稿内容", min_length=5, required=True)
    password=forms.CharField(label="パスワード", required=True,widget=forms.PasswordInput())

    
    def clean_name(self):
        value = self.cleaned_data["name"]
        return value

    def clean_content(self):
        value = self.cleaned_data["content"]
        if len(value) < 5:
            raise forms.ValidationError("%(min_length)s文字で入力してください", params={"min_length": 5})
        return value

    def clean_password(self):
        value = self.cleaned_data["password"]
        return value

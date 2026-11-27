# Imagens do DoaAê

Coloque nesta pasta as imagens usadas nas páginas, por exemplo `logo.png`.

No template Django, carregue o recurso estático e referencie o caminho assim:

```django
{% load static %}
<img src="{% static 'images/logo.png' %}" alt="Logo do DoaAê">
```

O arquivo correspondente deve ficar em `static/images/logo.png`.

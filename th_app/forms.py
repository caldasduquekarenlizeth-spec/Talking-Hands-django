import os
import re
from django import forms
from .models import Perfil, Modulo, Leccion, Ejercicio, Senna, Logro


# ============================================== PERFILES =================================
class formsPerfiles(forms.ModelForm):
    class Meta:
        model = Perfil
        fields = ['nombre', 'email', 'puntos_xp', 'rol']
        widgets = {
            'nombre': forms.TextInput(attrs={
                'class': 'form-control',
                'minlength': '3',
                'maxlength': '25',
                'placeholder': 'Ej: Carlos Mendez'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'maxlength': '254',
                'placeholder': 'correo@ejemplo.com'
            }),
            'puntos_xp': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': '0',
                'max': '100000'
            }),
            'rol': forms.Select(attrs={'class': 'form-control'}),
        }

    def clean_nombre(self):
        nombre = (self.cleaned_data.get('nombre') or '').strip()

        if len(nombre) < 3 or len(nombre) > 25:
            raise forms.ValidationError("El nombre debe tener entre 3 y 25 caracteres.")

        if nombre.replace(' ', '').isdigit():
            raise forms.ValidationError("El nombre no puede estar compuesto únicamente por números.")

        return nombre

    def clean_puntos_xp(self):
        puntos_xp = self.cleaned_data.get('puntos_xp')

        if puntos_xp is None or puntos_xp < 0 or puntos_xp > 100000:
            raise forms.ValidationError("Los puntos XP deben estar entre 0 y 100000.")

        return puntos_xp


class formsEditarPerfilPropio(forms.ModelForm):
    class Meta:
        model = Perfil
        fields = ['nombre', 'foto']
        labels = {
            'nombre': 'Nombre de Usuario',
            'foto': 'Foto de Perfil',
        }
        widgets = {
            'nombre': forms.TextInput(attrs={
                'class': 'form-control',
                'minlength': '3',
                'maxlength': '25',
                'placeholder': 'Tu nombre de usuario'
            }),
            'foto': forms.ClearableFileInput(attrs={
                'class': 'form-control',
                'accept': '.jpg,.jpeg,.png,.webp'
            }),
        }

    def clean_nombre(self):
        nombre = (self.cleaned_data.get('nombre') or '').strip()

        if len(nombre) < 3 or len(nombre) > 25:
            raise forms.ValidationError("El nombre de usuario debe tener entre 3 y 25 caracteres.")

        if nombre.replace(' ', '').isdigit():
            raise forms.ValidationError("El nombre de usuario no puede estar compuesto únicamente por números.")

        return nombre

    def clean_foto(self):
        foto = self.cleaned_data.get('foto')

        if foto and hasattr(foto, 'content_type'):
            extensiones_validas = ['.jpg', '.jpeg', '.png', '.webp']
            ext = os.path.splitext(foto.name)[1].lower()
            if ext not in extensiones_validas:
                raise forms.ValidationError("Formato no permitido. Usa .jpg, .jpeg, .png o .webp.")

            if foto.size > 5 * 1024 * 1024:
                raise forms.ValidationError("La foto de perfil no puede superar los 5 MB.")

        return foto


# ============================================== MODULOS =================================
class formsModulos(forms.ModelForm):
    class Meta:
        model = Modulo
        fields = ['nombre', 'descripcion']
        widgets = {
            'nombre': forms.TextInput(attrs={
                'class': 'form-control',
                'minlength': '5',
                'maxlength': '35',
                'placeholder': 'Ej: Abecedario en LSC'
            }),
            'descripcion': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'minlength': '5',
                'maxlength': '255',
                'style': 'resize: none;',
                'placeholder': 'Describe el contenido del módulo...'
            }),
        }

    def clean_nombre(self):
        nombre = (self.cleaned_data.get('nombre') or '').strip()

        if len(nombre) < 5 or len(nombre) > 35:
            raise forms.ValidationError("El nombre debe tener entre 5 y 35 caracteres.")

        if not re.match(r'^[a-zA-ZáéíóúÁÉÍÓÚñÑüÜ0-9\s]+$', nombre):
            raise forms.ValidationError("El nombre no puede contener caracteres especiales.")

        if nombre.replace(' ', '').isdigit():
            raise forms.ValidationError("El nombre no puede estar compuesto únicamente por números.")

        return nombre

    def clean_descripcion(self):
        descripcion = (self.cleaned_data.get('descripcion') or '').strip()

        if not descripcion:
            raise forms.ValidationError("La descripción es obligatoria.")

        if len(descripcion) < 5 or len(descripcion) > 255:
            raise forms.ValidationError("La descripción debe tener entre 5 y 255 caracteres.")

        return descripcion


# ==================================================== LECCIONES ==============================
class formsLecciones(forms.ModelForm):
    class Meta:
        model = Leccion
        fields = ['nombre', 'descripcion', 'puntos_xp', 'id_modulo']
        widgets = {
            'nombre': forms.TextInput(attrs={
                'class': 'form-control',
                'minlength': '1',
                'maxlength': '50',
                'placeholder': 'Ej: Vocales en LSC'
            }),
            'descripcion': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'minlength': '5',
                'maxlength': '255',
                'style': 'resize: none;',
                'placeholder': 'Describe el objetivo de la lección...'
            }),
            'puntos_xp': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': '1',
                'max': '1000'
            }),
            'id_modulo': forms.Select(attrs={'class': 'form-control'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['id_modulo'].queryset = Modulo.objects.all()
        self.fields['id_modulo'].empty_label = "-- Selecciona un Módulo --"

    def clean_nombre(self):
        nombre = (self.cleaned_data.get('nombre') or '').strip()

        if len(nombre) < 1 or len(nombre) > 50:
            raise forms.ValidationError("El nombre es obligatorio y debe tener entre 1 y 50 caracteres.")

        if not re.match(r'^[a-zA-ZáéíóúÁÉÍÓÚñÑüÜ0-9\s]+$', nombre):
            raise forms.ValidationError("El nombre solo puede contener letras, espacios o números.")

        if nombre.replace(' ', '').isdigit():
            raise forms.ValidationError("El nombre no puede estar compuesto únicamente por números.")

        return nombre

    def clean_descripcion(self):
        descripcion = (self.cleaned_data.get('descripcion') or '').strip()

        if not descripcion:
            raise forms.ValidationError("La descripción es obligatoria.")

        if len(descripcion) < 5 or len(descripcion) > 255:
            raise forms.ValidationError("La descripción debe tener entre 5 y 255 caracteres.")

        if descripcion.replace(' ', '').isdigit():
            raise forms.ValidationError("La descripción no puede estar compuesta únicamente por números.")

        return descripcion

    def clean_puntos_xp(self):
        puntos_xp = self.cleaned_data.get('puntos_xp')

        if puntos_xp is None or puntos_xp <= 0 or puntos_xp > 1000:
            raise forms.ValidationError("Los puntos XP deben estar entre 1 y 1000.")

        return puntos_xp


# ===================================== EJERCICIOS =================================
class formsEjercicios(forms.ModelForm):
    class Meta:
        model = Ejercicio
        fields = ['leccion', 'pregunta', 'tipo', 'opciones', 'opcion_correcta']
        widgets = {
            'leccion': forms.Select(attrs={'class': 'form-control'}),
            'pregunta': forms.TextInput(attrs={
                'class': 'form-control',
                'minlength': '5',
                'maxlength': '255',
                'placeholder': 'Ej: ¿Qué seña corresponde a la letra A?'
            }),
            'tipo': forms.Select(attrs={'class': 'form-control'}),
            'opciones': forms.SelectMultiple(attrs={'class': 'form-control'}),
            'opcion_correcta': forms.Select(attrs={'class': 'form-control'}),
        }

    def __init__(self, *args, **kwargs):
        modulo = kwargs.pop('modulo', None)
        super().__init__(*args, **kwargs)
        self.fields['leccion'].empty_label = "-- Selecciona una Lección --"
        self.fields['opcion_correcta'].empty_label = "-- Selecciona la Seña Correcta --"

        if modulo is not None:
            self.fields['leccion'].queryset = Leccion.objects.filter(id_modulo=modulo).order_by('id')

    def clean_pregunta(self):
        pregunta = (self.cleaned_data.get('pregunta') or '').strip()

        if len(pregunta) < 5 or len(pregunta) > 255:
            raise forms.ValidationError("La pregunta debe tener entre 5 y 255 caracteres.")

        if pregunta.replace(' ', '').isdigit():
            raise forms.ValidationError("La pregunta no puede estar compuesta únicamente por números.")

        return pregunta

    def clean(self):
        cleaned_data = super().clean()
        opciones = cleaned_data.get('opciones')
        opcion_correcta = cleaned_data.get('opcion_correcta')

        if opciones and opcion_correcta:
            if opcion_correcta not in opciones:
                self.add_error(
                    'opcion_correcta',
                    'La opción correcta debe ser una de las señas seleccionadas en las opciones.'
                )

        return cleaned_data

# =================================================== SEÑAS ============================================
CATEGORIAS_SENNA = [
    ('', '-- Selecciona una categoría --'),
    ('Alfabeto', 'Alfabeto'),
    ('Saludos', 'Saludos'),
    ('Colores', 'Colores'),
    ('Familia', 'Familia'),
    ('Números', 'Números'),
    ('General', 'General'),
]

class formsSennas(forms.ModelForm):
    categoria = forms.ChoiceField(
        choices=CATEGORIAS_SENNA,
        required=True,
        label="Categoría",
        widget=forms.Select(attrs={'class': 'form-control'})
    )

    class Meta:
        model = Senna
        fields = ['nombre', 'descripcion', 'imagen', 'categoria', 'pista']
        labels = {
            'nombre': 'Nombre / Palabra de la Seña',
            'descripcion': 'Descripción o Instrucción',
            'imagen': 'Imagen de la Seña',
            'categoria': 'Categoría',
            'pista': 'Pista (opcional)',
        }
        widgets = {
            'pista': forms.TextInput(attrs={
                'class': 'form-control',
                'maxlength': '50',
                'placeholder': 'Ej. Puño cerrado con el pulgar al lado.'
            }),
            'nombre': forms.TextInput(attrs={
                'class': 'form-control',
                'minlength': '1',
                'maxlength': '50',
                'placeholder': 'Ej: Hola'
            }),
            'categoria': forms.Select(attrs={'class': 'form-control'}),
            'imagen': forms.ClearableFileInput(attrs={
                'class': 'form-control',
                'accept': '.jpg,.jpeg,.png,.webp,.gif'
            }),
            'descripcion': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'minlength': '5',
                'maxlength': '255',
                'style': 'resize: none;',
                'placeholder': 'Explica cómo realizar la seña...'
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['nombre'].required = True
        self.fields['categoria'].required = True
        self.fields['imagen'].required = True
        self.fields['descripcion'].required = True
        if hasattr(self.fields['categoria'], 'empty_label'):
            self.fields['categoria'].empty_label = "-- Selecciona una Categoría --"

    def clean_nombre(self):
        nombre = (self.cleaned_data.get('nombre') or '').strip()

        if len(nombre) < 1 or len(nombre) > 50:
            raise forms.ValidationError("El nombre es obligatorio y debe tener entre 1 y 50 caracteres.")

        if not re.match(r'^[a-zA-ZáéíóúÁÉÍÓÚñÑüÜ\s]+$', nombre):
            raise forms.ValidationError("El nombre solo puede contener letras y espacios.")

        return nombre

    def clean_categoria(self):
        categoria = self.cleaned_data.get('categoria')
        if not categoria:
            raise forms.ValidationError("Debes seleccionar una categoría.")
        return categoria

    def clean_imagen(self):
        imagen = self.cleaned_data.get('imagen')

        if not imagen:
            raise forms.ValidationError("La imagen de la seña es obligatoria.")

        if hasattr(imagen, 'content_type'):
            extensiones_validas = ['.jpg', '.jpeg', '.png', '.webp', '.gif']
            ext = os.path.splitext(imagen.name)[1].lower()
            if ext not in extensiones_validas:
                raise forms.ValidationError(
                    "Formato no permitido. Solo se aceptan imágenes en formato .jpg, .jpeg, .png, .webp o .gif."
                )

            max_size = 5 * 1024 * 1024
            if imagen.size > max_size:
                raise forms.ValidationError("La imagen no puede superar los 5 MB.")

        return imagen

    def clean_descripcion(self):
        descripcion = (self.cleaned_data.get('descripcion') or '').strip()

        if not descripcion:
            raise forms.ValidationError("La descripción es obligatoria.")

        if len(descripcion) < 5 or len(descripcion) > 255:
            raise forms.ValidationError("La descripción debe tener entre 5 y 255 caracteres.")

        return descripcion

    def clean_pista(self):
        pista = (self.cleaned_data.get('pista') or '').strip()

        if len(pista) > 50:
            raise forms.ValidationError("La pista no puede superar los 50 caracteres.")

        return pista


# ======================================== LOGROS ========================
class formsLogros(forms.ModelForm):
    class Meta:
        model = Logro
        fields = ['nombre', 'descripcion', 'puntos_xp', 'tipo']
        labels = {
            'nombre': 'Nombre del Logro',
            'descripcion': 'Descripción o Condición',
            'puntos_xp': 'Puntos XP Otorgados',
            'tipo': 'Tipo / Categoría del Logro',
        }
        widgets = {
            'nombre': forms.TextInput(attrs={
                'class': 'form-control',
                'minlength': '3',
                'maxlength': '30',
                'placeholder': 'Ej: Primer Paso en LSC'
            }),
            'descripcion': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'minlength': '5',
                'maxlength': '255',
                'style': 'resize: none;',
                'placeholder': 'Describe cómo desbloquear este logro...'
            }),
            'puntos_xp': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': '1',
                'max': '5000',
                'placeholder': 'Ej: 50'
            }),
            'tipo': forms.Select(attrs={'class': 'form-control'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['nombre'].required = True
        self.fields['descripcion'].required = True
        self.fields['puntos_xp'].required = True
        self.fields['tipo'].required = True

    def clean_nombre(self):
        nombre = (self.cleaned_data.get('nombre') or '').strip()

        if len(nombre) < 3 or len(nombre) > 30:
            raise forms.ValidationError("El nombre del logro debe tener entre 3 y 30 caracteres.")

        if nombre.replace(' ', '').isdigit():
            raise forms.ValidationError("El nombre del logro no puede contener solo números.")

        return nombre

    def clean_descripcion(self):
        descripcion = (self.cleaned_data.get('descripcion') or '').strip()

        if not descripcion:
            raise forms.ValidationError("La descripción del logro es obligatoria.")

        if len(descripcion) < 5 or len(descripcion) > 255:
            raise forms.ValidationError("La descripción debe tener entre 5 y 255 caracteres.")

        return descripcion

    def clean_puntos_xp(self):
        puntos_xp = self.cleaned_data.get('puntos_xp')

        if puntos_xp is None or puntos_xp <= 0 or puntos_xp > 5000:
            raise forms.ValidationError("Los puntos XP deben estar entre 1 y 5000.")

        return puntos_xp

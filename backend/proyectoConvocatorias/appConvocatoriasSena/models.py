from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager

# Manager para el usuario personalizado
class UsuarioManager(BaseUserManager):
    def create_user(self, usuIdentificacion, password=None, **extra_fields):
        if not usuIdentificacion:
            raise ValueError('El usuario debe tener una identificación')
        user = self.model(usuIdentificacion=usuIdentificacion, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, usuIdentificacion, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        return self.create_user(usuIdentificacion, password, **extra_fields)


class TipoConvocatoria(models.Model):
    tipNombre = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return str(self.tipNombre)


class Convocatoria(models.Model):
    conNombre = models.CharField(max_length=100, unique=True)
    conTipo = models.ForeignKey(TipoConvocatoria, on_delete=models.PROTECT)
    conCantidadBeneficiarios = models.IntegerField()
    conFechaInicio = models.DateField()
    conFechaFin = models.DateField()
    conFechaCreacion = models.DateTimeField(auto_now_add=True)
    conDocumento = models.FileField(upload_to='convocatorias/', null=True, blank=True)

    def __str__(self):
        return str(self.conNombre)
    
    roles = [('lider', 'Funcionario'), ('aprendiz', 'Aprendiz')]


class Usuario(AbstractBaseUser):
    usuIdentificacion = models.CharField(max_length=20, unique=True)
    usuRol = models.CharField(
        max_length=50, 
        choices= roles, 
    )
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)

    objects = UsuarioManager()

    USERNAME_FIELD = 'usuIdentificacion'
    REQUIRED_FIELDS = []

    def __str__(self):
        return str(self.usuIdentificacion)


class Funcionarios(models.Model):
    funUsuario = models.ForeignKey(Usuario, on_delete=models.PROTECT)
    funCargo = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.funUsuario.usuIdentificacion} - {self.funCargo}"


class Aprendiz(models.Model):
    aprUsuario = models.ForeignKey(Usuario, on_delete=models.PROTECT)
    aprFicha = models.CharField(max_length=10)
    aprPrograma = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.aprUsuario.usuIdentificacion} - {self.aprFicha} - {self.aprPrograma}"


class Postulacion(models.Model):
    postAprendiz = models.ForeignKey(Aprendiz, on_delete=models.PROTECT)
    postConvocatoria = models.ForeignKey(Convocatoria, on_delete=models.PROTECT)
    postFechaPostulacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.postAprendiz.aprUsuario} - {self.postConvocatoria.conNombre}"
    
resultadoPostulacion = [(   'aprobado', 'Aprobado'),
                         ('rechazado', 'Rechazado')]

class ResultadosPostulacion(models.Model):
    resPostulacion = models.ForeignKey(Postulacion, on_delete=models.PROTECT)
    resValoracion = models.BigIntegerField()
    resResultado = models.CharField(
        max_length=20,
        choices= resultadoPostulacion,
        null=True,
        default=None
    )
    resFechaActualizacion = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.resValoracion} - {self.resResultado}"

# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


class Adjunto(models.Model):
    ticket = models.ForeignKey('Ticket', models.DO_NOTHING)
    nombre_archivo = models.CharField(max_length=255)
    ruta_archivo = models.CharField(max_length=255)
    fecha_subida = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = True
        db_table = 'adjunto'


class Calificacion(models.Model):
    ticket = models.ForeignKey('Ticket', models.DO_NOTHING)
    usuario = models.ForeignKey('Usuario', models.DO_NOTHING)
    calificacion = models.CharField(max_length=1)
    comentario = models.TextField(blank=True, null=True)
    fecha = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = True
        db_table = 'calificacion'


class Categoria(models.Model):
    nombre = models.CharField(unique=True, max_length=50)
    descripcion = models.TextField(blank=True, null=True)

    class Meta:
        managed = True
        db_table = 'categoria'


class Historialticket(models.Model):
    ticket = models.ForeignKey('Ticket', models.DO_NOTHING)
    usuario = models.ForeignKey('Usuario', models.DO_NOTHING)
    accion = models.CharField(max_length=11)
    comentario = models.TextField(blank=True, null=True)
    fecha = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = True
        db_table = 'historialticket'


class Ticket(models.Model):
    titulo = models.CharField(max_length=100)
    descripcion = models.TextField()
    categoria = models.ForeignKey(Categoria, models.DO_NOTHING)
    prioridad = models.CharField(max_length=7, blank=True, null=True)
    estado = models.CharField(max_length=10, blank=True, null=True)
    solicitante = models.ForeignKey('Usuario', models.DO_NOTHING, related_name='tickets_creados')
    asignado = models.ForeignKey('Usuario', models.DO_NOTHING, related_name='ticket_asignado_set', blank=True, null=True)
    fecha_creacion = models.DateTimeField(blank=True, null=True)
    fecha_actualizacion = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = True
        db_table = 'ticket'


class Usuario(models.Model):
    nombre = models.CharField(max_length=50)
    correo = models.CharField(unique=True, max_length=50)
    password_hash = models.CharField(max_length=255)
    cargo = models.CharField(max_length=13, blank=True, null=True)
    activo = models.IntegerField(blank=True, null=True)
    fecha_creacion = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = True
        db_table = 'usuario'

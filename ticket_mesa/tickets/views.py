from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.hashers import check_password
from .models import Usuario
from .forms import LoginForm, UsuarioCreationForm
from .decorators import solo_administrador, login_requerido
from .models import Calificacion
from .forms import CalificacionForm


def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            correo = form.cleaned_data['correo']
            password = form.cleaned_data['password']
            try:
                usuario = Usuario.objects.get(correo=correo)
            except Usuario.DoesNotExist:
                usuario = None

            if usuario and check_password(password, usuario.password_hash):
                if not usuario.activo:
                    messages.error(request, 'Este usuario está desactivado.')
                else:
                    request.session['usuario_id'] = usuario.id
                    request.session['nombre'] = usuario.nombre
                    request.session['cargo'] = usuario.cargo
                    return redirect('panel')
            else:
                messages.error(request, 'Correo o contraseña incorrectos.')
    else:
        form = LoginForm()
    return render(request, 'tickets/login.html', {'form': form})


def logout_view(request):
    request.session.flush()
    return redirect('login')


@login_requerido
def panel_view(request):
    return render(request, 'tickets/panel.html', {
        'nombre': request.session.get('nombre'),
        'cargo': request.session.get('cargo'),
    })


@solo_administrador
def crear_usuario(request):
    if request.method == 'POST':
        form = UsuarioCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Usuario creado correctamente.')
            return redirect('crear_usuario')
    else:
        form = UsuarioCreationForm()
    return render(request, 'tickets/crear_usuario.html', {'form': form})

from .models import Ticket
from .forms import TicketCreationForm

@login_requerido
def crear_ticket(request):
    if request.method == 'POST':
        form = TicketCreationForm(request.POST)
        if form.is_valid():
            ticket = form.save(commit=False)
            ticket.solicitante_id = request.session['usuario_id']
            ticket.estado = 'abierto'
            ticket.save()
            messages.success(request, 'Ticket creado correctamente.')
            return redirect('panel')
    else:
        form = TicketCreationForm()
    return render(request, 'tickets/crear_ticket.html', {'form': form})

@login_requerido
def listar_tickets(request):
    cargo = request.session.get('cargo')
    usuario_id = request.session.get('usuario_id')

    if cargo == 'administrador':
        tickets = Ticket.objects.all()
    elif cargo == 'nivel2':
        tickets = Ticket.objects.filter(asignado_id=usuario_id)
    else:  # solicitante
        tickets = Ticket.objects.filter(solicitante_id=usuario_id)

    tickets = tickets.select_related('categoria').order_by('-fecha_creacion')

    return render(request, 'tickets/listar_tickets.html', {'tickets': tickets})

from django.shortcuts import get_object_or_404
from .models import Historialticket
from .forms import EscalarTicketForm

@solo_administrador
def escalar_ticket(request, ticket_id):
    ticket = get_object_or_404(Ticket, id=ticket_id)

    if request.method == 'POST':
        form = EscalarTicketForm(request.POST)
        if form.is_valid():
            soporte = form.cleaned_data['soporte']
            ticket.asignado_id = soporte.id
            ticket.estado = 'en_proceso'
            ticket.save()

            Historialticket.objects.create(
                ticket=ticket,
                usuario_id=request.session['usuario_id'],
                accion='actualizado',
                comentario=f'Ticket escalado a soporte N2: {soporte.nombre}',
            )

            messages.success(request, 'Ticket escalado correctamente.')
            return redirect('listar_tickets')
    else:
        form = EscalarTicketForm()

    return render(request, 'tickets/escalar_ticket.html', {'form': form, 'ticket': ticket})

from .forms import ComentarioForm

@login_requerido
def ver_ticket(request, ticket_id):
    ticket = get_object_or_404(Ticket, id=ticket_id)
    usuario_id = request.session.get('usuario_id')
    cargo = request.session.get('cargo')

    # Seguridad: solo ve el ticket quien lo creó, quien lo tiene asignado, o el admin
    if cargo != 'administrador' and ticket.solicitante_id != usuario_id and ticket.asignado_id != usuario_id:
        messages.error(request, 'No tienes permiso para ver este ticket.')
        return redirect('listar_tickets')

    historial = Historialticket.objects.filter(ticket=ticket).order_by('fecha')
    calificacion_existente = Calificacion.objects.filter(ticket=ticket).first()
    confirmacion_positiva = Historialticket.objects.filter(
        ticket=ticket, accion='actualizado',
        comentario='Solicitante confirmó que el caso fue resuelto.'
    ).exists()

    if request.method == 'POST':
        accion = request.POST.get('accion')

        if accion == 'comentar':
            if usuario_id not in (ticket.solicitante_id, ticket.asignado_id):
                messages.error(request, 'No tienes permiso para comentar en este ticket.')
                return redirect('ver_ticket', ticket_id=ticket.id)

            form = ComentarioForm(request.POST)
            if form.is_valid():
                Historialticket.objects.create(
                    ticket=ticket,
                    usuario_id=usuario_id,
                    accion='comentado',
                    comentario=form.cleaned_data['comentario'],
                )
                messages.success(request, 'Comentario agregado.')
                return redirect('ver_ticket', ticket_id=ticket.id)

        elif accion == 'cerrar':
            if cargo == 'nivel2' and ticket.asignado_id == usuario_id:
                ticket.estado = 'cerrado'
                ticket.save()
                Historialticket.objects.create(
                    ticket=ticket,
                    usuario_id=usuario_id,
                    accion='cerrado',
                    comentario='Ticket cerrado por soporte N2.',
                )
                messages.success(request, 'Ticket cerrado correctamente.')
                return redirect('listar_tickets')
            else:
                messages.error(request, 'No tienes permiso para cerrar este ticket.')

        elif accion == 'calificar':
            if cargo == 'solicitante' and ticket.solicitante_id == usuario_id and ticket.estado == 'cerrado' and not calificacion_existente:
                form_calif = CalificacionForm(request.POST)
                if form_calif.is_valid():
                    calif = form_calif.save(commit=False)
                    calif.ticket = ticket
                    calif.usuario_id = usuario_id
                    calif.save()

                    puntaje = int(calif.calificacion)
                    if puntaje >= 4:
                        mensaje_satisfaccion = '¡Gracias por tu calificación! Nos alegra haber resuelto tu caso.'
                    elif puntaje == 3:
                        mensaje_satisfaccion = 'Gracias por tu calificación. Trabajamos para mejorar tu próxima experiencia.'
                    else:
                        mensaje_satisfaccion = 'Lamentamos que la atención no cumpliera tus expectativas. Tu comentario nos ayuda a mejorar.'

                    messages.success(request, mensaje_satisfaccion)
                    return redirect('ver_ticket', ticket_id=ticket.id)

        elif accion == 'confirmar_resolucion':
            respuesta = request.POST.get('respuesta')
            if cargo == 'solicitante' and ticket.solicitante_id == usuario_id and ticket.estado == 'cerrado':
                if respuesta == 'si':
                    Historialticket.objects.create(
                        ticket=ticket,
                        usuario_id=usuario_id,
                        accion='actualizado',
                        comentario='Solicitante confirmó que el caso fue resuelto.',
                    )
                    messages.success(request, 'Gracias por confirmar. Ahora puedes calificar el caso.')
                else:
                    ticket.estado = 'en_proceso'
                    ticket.save()
                    Historialticket.objects.create(
                        ticket=ticket,
                        usuario_id=usuario_id,
                        accion='actualizado',
                        comentario='Solicitante indicó que el caso no fue resuelto. Ticket reabierto.',
                    )
                    messages.info(request, 'El ticket fue reabierto y soporte fue notificado.')
                return redirect('ver_ticket', ticket_id=ticket.id)

    form = ComentarioForm()
    form_calif = CalificacionForm()
    return render(request, 'tickets/ver_ticket.html', {
        'ticket': ticket,
        'historial': historial,
        'form': form,
        'calificacion_existente': calificacion_existente,
        'form_calif': form_calif,
        'confirmacion_positiva': confirmacion_positiva,
    })
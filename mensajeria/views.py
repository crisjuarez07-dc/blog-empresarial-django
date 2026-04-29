from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Mensaje
from .forms import MensajeForm


@login_required
def bandeja_entrada(request):
    """Muestra los mensajes recibidos del usuario logueado."""
    mensajes = Mensaje.objects.filter(destinatario=request.user)
    return render(request, 'mensajeria/bandeja.html', {'mensajes': mensajes})


@login_required
def ver_mensaje(request, pk):
    """Muestra el detalle de un mensaje y lo marca como leído."""
    mensaje = get_object_or_404(Mensaje, pk=pk, destinatario=request.user)
    mensaje.leido = True
    mensaje.save()
    return render(request, 'mensajeria/ver_mensaje.html', {'mensaje': mensaje})


@login_required
def enviar_mensaje(request):
    """Permite enviar un mensaje a otro usuario."""
    if request.method == 'POST':
        form = MensajeForm(request.POST)
        if form.is_valid():
            mensaje = form.save(commit=False)
            mensaje.remitente = request.user
            mensaje.save()
            return redirect('bandeja_entrada')
    else:
        form = MensajeForm()
    return render(request, 'mensajeria/enviar_mensaje.html', {'form': form})
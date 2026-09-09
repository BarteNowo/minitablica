from django.shortcuts import render, get_object_or_404, redirect
from django.utils import timezone
from .models import Announcement
from .forms import AnnouncementForm

# Create your views here.
def announcement_list(request):
    announcements = Announcement.objects.order_by('-created_at')
    return render(request, 'list.html', {
        'announcements': announcements
    })

def announcement_detail(request, pk):
    announcement = get_object_or_404(Announcement, pk=pk)

    return render(request, 'detail.html', {
        'announcement': announcement
    })

def announcement_create(request):
    if request.method == 'POST':
        form = AnnouncementForm(request.POST)
        if form.is_valid():
            announcement = form.save(commit=False)
            announcement.created_at = timezone.now()
            announcement.save()
            return redirect('announcement_list')
    else:
        form = AnnouncementForm()

    return render(request, 'board/form.html', {
        'form': form
    })

def announcement_delete(request, pk):
    announcement = get_object_or_404(Announcement, pk=pk)

    if request.method == 'POST':
        announcement.delete()
        return redirect('announcement_list')

    return render(request, 'board/confirm_delete.html', {
        'announcement': announcement
    })
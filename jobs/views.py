from django.shortcuts import render, get_object_or_404
from .models import Job
from django.db.models import Q
from django.core.paginator import Paginator

def job_list(request):
    jobs = Job.objects.all().order_by('-posted_date')

    query = request.GET.get('q')
    if query:
        jobs = jobs.filter(
            Q(title__icontains=query) |
            Q(company__icontains=query) |
            Q(location__icontains=query)
        )

    job_type = request.GET.get('job_type')
    qualification = request.GET.get('qualification')

    if job_type:
        jobs = jobs.filter(job_type=job_type)

    if qualification:
        jobs = jobs.filter(qualification=qualification)

    paginator = Paginator(jobs, 6)
    page_number = request.GET.get('page')
    jobs = paginator.get_page(page_number)

    context = {
        'jobs': jobs,
        'query': query,
        'selected_job_type': job_type,
        'selected_qualification': qualification,
    }

    return render(request, 'jobs/job_list.html', context)


def job_detail(request, id):
    job = get_object_or_404(Job, id=id)
    return render(request, 'jobs/job_detail.html', {'job': job})

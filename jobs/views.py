from django.shortcuts import render,get_object_or_404
from django.db.models import Q
from django.core.paginator import Paginator

from .models import Job


def job_list(request):

    jobs=Job.objects.all().order_by('-posted_date')


    # Search
    query=request.GET.get('q')
    if query:
        jobs=jobs.filter(
            Q(title__icontains=query) |
            Q(company__icontains=query) |
            Q(location__icontains=query)
        )


    # Multiple checkbox job types
    job_types=request.GET.getlist('job_type')
    if job_types:
        jobs=jobs.filter(job_type__in=job_types)


    # Qualification
    qualification=request.GET.get('qualification')
    if qualification:
        jobs=jobs.filter(
            qualification__iexact=qualification
        )


    # Experience filter
    experience=request.GET.get('experience')
    if experience:
        jobs=jobs.filter(
            experience_level__iexact=experience
        )


    # Salary filter
    salary=request.GET.get('salary')
    if salary:
        jobs=jobs.filter(
            salary__gte=salary
        )


    # Location filter
    location=request.GET.get('location')
    if location:
        jobs=jobs.filter(
            location__icontains=location
        )


    # Pagination
    paginator=Paginator(jobs,6)

    page_number=request.GET.get('page')

    jobs=paginator.get_page(page_number)


    context={
        'jobs':jobs,
        'query':query,
        'selected_job_type':job_types,
        'selected_qualification':qualification,
        'selected_experience':experience,
        'selected_salary':salary,
        'selected_location':location,
    }

    return render(
        request,
        'jobs/job_list.html',
        context
    )


def job_detail(request,id):

    job=get_object_or_404(
        Job,
        id=id
    )

    return render(
        request,
        'jobs/job_detail.html',
        {'job':job}
    )
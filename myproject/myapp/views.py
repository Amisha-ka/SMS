from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from .models import Student
from .forms import StudentForm
from django.contrib import messages
from django.db.models import Q

class StudentListView(ListView):
    model = Student
    template_name = 'student_list.html'
    context_object_name = 'students'
    paginate_by = 5

    def get_queryset(self):
        query = self.request.GET.get('q')
        qs = Student.objects.all()
        if query:
            qs = qs.filter(Q(name__icontains=query) | Q(course__icontains=query))
        return qs.order_by('id')  # Always order results for pagination




class StudentCreateView(CreateView):
    model = Student
    form_class = StudentForm
    template_name = 'add_student.html'
    success_url = reverse_lazy('student_list')
 
    def form_valid(self, form):
        response = super().form_valid(form)        # saves the student
        messages.success(self.request, f'Student "{self.object.name}" added successfully.')
        return response    


class StudentUpdateView(UpdateView):
    model = Student
    form_class = StudentForm
    template_name = 'edit_student.html'
    success_url = reverse_lazy('student_list')


class StudentDeleteView(DeleteView):
    model = Student
    template_name = 'confirm_delete.html'
    success_url = reverse_lazy('student_list')

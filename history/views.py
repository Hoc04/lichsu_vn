from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import TemplateView, ListView, DetailView
from django.http import JsonResponse
from django.db.models import Prefetch
from .models import Dynasty, Lesson, Question, Choice

class HomeView(TemplateView):
    template_name = 'history/home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['dynasties'] = Dynasty.objects.prefetch_related('lessons').all()
        return context

class LessonListView(ListView):
    model = Lesson
    template_name = 'history/lesson_list.html'
    context_object_name = 'lessons'
    ordering = ['dynasty__order']

class LessonDetailView(DetailView):
    model = Lesson
    template_name = 'history/lesson_detail.html'
    context_object_name = 'lesson'
    slug_field = 'dynasty__slug'
    slug_url_kwarg = 'dynasty_slug'

    def get_queryset(self):
        # Để lấy Lesson theo dynasty__slug, cần filter
        return Lesson.objects.select_related('dynasty').filter(dynasty__slug=self.kwargs['dynasty_slug'])

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        lesson = self.object
        # Lấy danh sách câu hỏi kèm lựa chọn
        questions = lesson.questions.prefetch_related(
            Prefetch('choices', queryset=Choice.objects.order_by('?'))
        ).all()
        context['questions'] = questions
        return context

def quiz_submit(request, lesson_id):
    """Xử lý AJAX hoặc form submit quiz"""
    if request.method == 'POST':
        lesson = get_object_or_404(Lesson, pk=lesson_id)
        questions = lesson.questions.all()
        score = 0
        total = questions.count()
        results = []
        for question in questions:
            selected_choice_id = request.POST.get(f'question_{question.id}')
            if selected_choice_id:
                try:
                    choice = question.choices.get(pk=selected_choice_id)
                    if choice.is_correct:
                        score += 1
                        results.append({'question': question.text, 'correct': True})
                    else:
                        results.append({'question': question.text, 'correct': False, 'correct_answer': question.choices.filter(is_correct=True).first().text})
                except Choice.DoesNotExist:
                    results.append({'question': question.text, 'correct': False, 'error': 'Invalid choice'})
            else:
                results.append({'question': question.text, 'correct': False, 'error': 'Chưa chọn đáp án'})
        # Có thể lưu kết quả vào session hoặc model Result nếu muốn
        request.session['quiz_result'] = {
            'score': score,
            'total': total,
            'results': results
        }
        return redirect('history:lesson_detail', dynasty_slug=lesson.dynasty.slug)
    return redirect('history:lesson_list')
